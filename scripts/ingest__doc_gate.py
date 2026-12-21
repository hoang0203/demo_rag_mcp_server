from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import TYPE_CHECKING, Any

import yaml

if TYPE_CHECKING:
    import psycopg

DOC_VERSION_PATTERN = re.compile(r"^(?P<doc_code>.+?)__v(?P<version>[^.]+)$")


def compute_file_sha256(file_path: Path) -> str:
    digest = hashlib.sha256()
    with file_path.open("rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def _normalize_version(raw_version: Any) -> str:
    if raw_version is None:
        return "v1.0"
    ver = str(raw_version).strip()
    if not ver:
        return "v1.0"
    return ver if ver.startswith("v") else f"v{ver}"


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
        version = _normalize_version(meta.get("version"))
        return doc_code, version

    match = DOC_VERSION_PATTERN.match(md_path.stem)
    if match:
        return match.group("doc_code").strip(), _normalize_version(
            match.group("version")
        )
    return md_path.stem.strip(), "v1.0"


def iter_policy_files(policies_dir: Path) -> list[Path]:
    if not policies_dir.exists():
        return []
    return sorted(
        policies_dir.rglob("*.md")
    )


def fetch_document_hashes(conn: psycopg.Connection) -> dict[str, tuple[str, str]]:
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT doc_code, version, file_sha256
            FROM policy_documents
            """
        )
        rows = cur.fetchall()
    return {
        doc_code: (version, file_sha256)
        for doc_code, version, file_sha256 in rows
    }


def upsert_policy_document(
    conn: psycopg.Connection,
    doc_code: str,
    version: str,
    file_name: str,
    file_sha256: str,
) -> None:
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO policy_documents (doc_code, version, file_name, file_sha256, updated_at)
            VALUES (%s, %s, %s, %s, NOW())
            ON CONFLICT (doc_code) DO UPDATE SET
                version = EXCLUDED.version,
                file_name = EXCLUDED.file_name,
                file_sha256 = EXCLUDED.file_sha256,
                updated_at = NOW()
            """,
            (doc_code, version, file_name, file_sha256),
        )


def prune_removed_documents(
    conn: psycopg.Connection,
    active_doc_codes: set[str],
) -> int:
    with conn.cursor() as cur:
        cur.execute("SELECT doc_code FROM policy_documents")
        rows = cur.fetchall()
        stale_codes = [
            doc_code for (doc_code,) in rows if doc_code not in active_doc_codes
        ]
        for doc_code in stale_codes:
            cur.execute("DELETE FROM policy_chunks WHERE doc_code = %s", (doc_code,))
            cur.execute("DELETE FROM policy_documents WHERE doc_code = %s", (doc_code,))
    return len(stale_codes)
