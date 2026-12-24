from __future__ import annotations

import hashlib
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import TYPE_CHECKING, Any

import yaml

from scripts.ingest__core import (
    normalize_version,
    parse_start_time,
    resolve_lifecycle_status,
)

if TYPE_CHECKING:
    import psycopg

DOC_VERSION_PATTERN = re.compile(r"^(?P<doc_code>.+?)__v(?P<version>[^.]+)$")


def compute_file_sha256(file_path: Path) -> str:
    digest = hashlib.sha256()
    with file_path.open("rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def parse_doc_key(md_path: Path) -> tuple[str, str]:
    raw_text = md_path.read_text(encoding="utf-8")
    meta: dict[str, Any] = {}

    if raw_text.startswith("---"):
        parts = raw_text.split("---", 2)
        if len(parts) == 3:
            parsed = yaml.safe_load(parts[1])
            if isinstance(parsed, dict):
                meta = parsed

    if "doc_code" in meta or "doc_id" in meta or "version" in meta:
        doc_code = str(
            meta.get("doc_code") or meta.get("doc_id") or md_path.stem
        ).strip()
        version = normalize_version(meta.get("version"))
        return doc_code, version

    match = DOC_VERSION_PATTERN.match(md_path.stem)
    if match:
        return match.group("doc_code").strip(), normalize_version(
            match.group("version")
        )
    return md_path.stem.strip(), "v1.0"


def parse_doc_lifecycle(
    md_path: Path,
    default_status: str = "scheduled",
    tz_name: str = "Asia/Ho_Chi_Minh",
) -> tuple[str, str, str, datetime]:
    raw_text = md_path.read_text(encoding="utf-8")
    meta: dict[str, Any] = {}
    if raw_text.startswith("---"):
        parts = raw_text.split("---", 2)
        if len(parts) == 3:
            parsed = yaml.safe_load(parts[1])
            if isinstance(parsed, dict):
                meta = parsed

    doc_code, version = parse_doc_key(md_path)
    start_time = parse_start_time(
        meta.get("effective_date"),
        tz_name=tz_name,
    )
    status = resolve_lifecycle_status(
        meta.get("status"),
        start_time=start_time,
        default_status=default_status,
    )
    return doc_code, version, status, start_time


def iter_policy_files(policies_dir: Path) -> list[Path]:
    if not policies_dir.exists():
        return []
    return sorted(policies_dir.rglob("*.md"))


def fetch_document_hashes(
    conn: psycopg.Connection,
) -> dict[tuple[str, str], tuple[str, str]]:
    """Trả về {(doc_code, version): (file_sha256, status)}."""
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT doc_code, version, file_sha256, status
            FROM policy_documents
            """
        )
        rows = cur.fetchall()
    return {
        (doc_code, version): (file_sha256, status)
        for doc_code, version, file_sha256, status in rows
    }


def upsert_policy_document(
    conn: psycopg.Connection,
    doc_code: str,
    version: str,
    file_name: str,
    file_sha256: str,
    status: str = "scheduled",
    start_time: datetime | None = None,
    *,
    is_new_version: bool = True,
) -> None:
    effective_start = start_time or datetime.now(timezone.utc)
    normalized_status = "scheduled" if is_new_version else status

    with conn.cursor() as cur:
        if is_new_version:
            cur.execute(
                """
                INSERT INTO policy_documents (
                    doc_code,
                    version,
                    file_name,
                    file_sha256,
                    status,
                    start_time,
                    end_time,
                    updated_at
                )
                VALUES (%s, %s, %s, %s, %s, %s, NULL, NOW())
                ON CONFLICT (doc_code, version) DO UPDATE SET
                    file_name   = EXCLUDED.file_name,
                    file_sha256 = EXCLUDED.file_sha256,
                    updated_at  = NOW()
                """,
                (
                    doc_code,
                    version,
                    file_name,
                    file_sha256,
                    normalized_status,
                    effective_start,
                ),
            )
        else:
            # In-place update branch: only update hash/file metadata; do not touch lifecycle
            cur.execute(
                """
                UPDATE policy_documents
                SET file_name   = %s,
                    file_sha256 = %s,
                    updated_at  = NOW()
                WHERE doc_code = %s
                  AND version  = %s
                """,
                (file_name, file_sha256, doc_code, version),
            )


def set_superseded_end_time(
    conn: psycopg.Connection,
    doc_code: str,
    exclude_version: str,
    next_start_time: datetime,
) -> int:
    """Gán end_time = next_start_time cho các bản cũ chưa archived khi nạp version mới."""
    with conn.cursor() as cur:
        cur.execute(
            """
            UPDATE policy_documents
            SET end_time   = GREATEST(start_time, %s),
                updated_at = NOW()
            WHERE doc_code = %s
              AND version <> %s
              AND status IN ('active', 'scheduled')
              AND end_time IS NULL
            """,
            (next_start_time, doc_code, exclude_version),
        )
        updated = cur.rowcount

        cur.execute(
            """
            UPDATE policy_chunks
            SET end_time = GREATEST(start_time, %s)
            WHERE doc_code = %s
              AND version <> %s
              AND status IN ('active', 'scheduled')
              AND end_time IS NULL
            """,
            (next_start_time, doc_code, exclude_version),
        )
    return updated


def archive_document_by_key(
    conn: psycopg.Connection,
    doc_code: str,
    version: str,
    end_time: datetime | None = None,
) -> None:
    """Archive trực tiếp 1 (doc_code, version) không có bản thay thế."""
    effective_end = (end_time or datetime.now(timezone.utc)).astimezone(timezone.utc)
    with conn.cursor() as cur:
        cur.execute(
            """
            UPDATE policy_chunks
            SET status   = 'archived',
                end_time = GREATEST(start_time, %s)
            WHERE doc_code = %s
              AND version  = %s
              AND status  <> 'archived'
            """,
            (effective_end, doc_code, version),
        )
        cur.execute(
            """
            UPDATE policy_documents
            SET status     = 'archived',
                end_time   = GREATEST(start_time, %s),
                updated_at = NOW()
            WHERE doc_code = %s
              AND version  = %s
              AND status  <> 'archived'
            """,
            (effective_end, doc_code, version),
        )
