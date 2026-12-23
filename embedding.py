from __future__ import annotations

import os
import sys

from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(dotenv_path=PROJECT_ROOT / ".env", override=False)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.ingest__chunker import (
    parse_markdown_metadata_full,
    split_body_to_chunks,
)
from scripts.ingest__config import load_config
from scripts.ingest__core import (
    DEFAULT_OVERLAP_CHARS,
    MAX_MODEL_TOKENS,
    PolicyChunk,
)
from scripts.ingest__doc_gate import (
    archive_document_by_key,
    compute_file_sha256,
    fetch_document_hashes,
    iter_policy_files,
    parse_doc_lifecycle,
    set_superseded_end_time,
    upsert_policy_document,
)
from scripts.ingest__embedder import embed_chunks, load_model
from scripts.ingest__pg_store import (
    fetch_reusable_embeddings,
    get_pg_connection,
    upsert_and_archive_chunks,
)


if TYPE_CHECKING:
    from sentence_transformers import SentenceTransformer


def main(
    archive_targets: list[tuple[str, str, datetime | None]] | None = None,
) -> None:
    cfg = load_config()
    print(
        f"[Config] DB={cfg.pg_host}:{cfg.pg_port}/{cfg.pg_database} "
        f"| Policies={cfg.policies_dir} | TZ={cfg.policy_timezone}"
    )

    policy_files = iter_policy_files(cfg.policies_dir)
    file_records: list[tuple[Path, str, str, str, datetime]] = []

    for file_path in policy_files:
        doc_code, version, _, start_time = parse_doc_lifecycle(
            file_path,
            default_status="scheduled",
            tz_name=cfg.policy_timezone,
        )
        file_sha256 = compute_file_sha256(file_path)
        file_records.append((file_path, doc_code, version, file_sha256, start_time))

    changed_files: list[tuple[Path, str, str, str, datetime, bool, str]] = []
    skipped_count = 0
    archived_docs = 0

    with get_pg_connection(cfg.pg_dsn) as conn:
        stored_docs = fetch_document_hashes(conn)

        for file_path, doc_code, version, file_sha256, start_time in file_records:
            stored = stored_docs.get((doc_code, version))
            if stored is not None and stored[0] == file_sha256:
                skipped_count += 1
                print(
                    f"  - [SKIP] {doc_code} ({version}, {stored[1]}): "
                    f"file_sha256 không đổi."
                )
                continue
            is_new_version = stored is None
            existing_status = stored[1] if stored is not None else "scheduled"
            changed_files.append(
                (
                    file_path,
                    doc_code,
                    version,
                    file_sha256,
                    start_time,
                    is_new_version,
                    existing_status,
                )
            )

        if not changed_files:
            try:
                for doc_code, version, end_time in archive_targets or []:
                    archive_document_by_key(conn, doc_code, version, end_time=end_time)
                    archived_docs += 1
                conn.commit()
            except Exception:
                conn.rollback()
                raise
            print(
                f"[Done] Skipped: {skipped_count} files | "
                f"Changed: 0 | Archived docs: {archived_docs}"
            )
            return

        print(f"[Embedder] Đang nạp model '{cfg.model_id}'...")
        model: SentenceTransformer = load_model(
            model_id=cfg.model_id,
            model_path=cfg.model_path,
            hf_cache_dir=cfg.hf_cache_dir,
            expected_dim=cfg.embedding_dim,
            max_seq_length=MAX_MODEL_TOKENS,
        )

        grouped_chunks: dict[tuple[str, str], list[PolicyChunk]] = {}
        doc_meta_map: dict[tuple[str, str], tuple[str, str, str, datetime, bool]] = {}
        new_versions: set[tuple[str, str]] = set()

        for file_path, _, _, file_sha256, _, is_new_version, existing_status in changed_files:
            meta = parse_markdown_metadata_full(
                file_path,
                default_status="scheduled",
                tz_name=cfg.policy_timezone,
            )
            key = (meta.doc_code, meta.version)
            chunk_status = "scheduled" if is_new_version else existing_status
            if is_new_version:
                new_versions.add(key)

            doc_meta_map[key] = (
                file_path.name,
                file_sha256,
                chunk_status,
                meta.start_time,
                is_new_version,
            )

            file_chunks = split_body_to_chunks(
                body=meta.body,
                doc_code=meta.doc_code,
                doc_title=meta.doc_title,
                version=meta.version,
                embedding_model=model,
                max_tokens=MAX_MODEL_TOKENS,
                chunk_overlap=DEFAULT_OVERLAP_CHARS,
                batch_size=cfg.batch_size,
                status=chunk_status,
                start_time=meta.start_time,
            )
            grouped_chunks.setdefault(key, []).extend(file_chunks)

        for _, items in grouped_chunks.items():
            for idx, item in enumerate(items):
                item.chunk_index = idx

        chunks_to_upsert: list[PolicyChunk] = []
        chunks_to_embed: list[PolicyChunk] = []
        active_doc_versions: dict[tuple[str, str], set[str]] = {}

        for key, chunks in grouped_chunks.items():
            doc_code, version = key
            current_hashes = [c.content_hash for c in chunks]
            active_doc_versions[key] = set(current_hashes)

            reusable = fetch_reusable_embeddings(conn, current_hashes)
            reused_count = 0
            for chunk in chunks:
                if chunk.content_hash in reusable:
                    chunk.embedding = reusable[chunk.content_hash]
                    reused_count += 1
                else:
                    chunks_to_embed.append(chunk)
                chunks_to_upsert.append(chunk)

            print(
                f"  - {doc_code} ({version}, {doc_meta_map[key][2]}): "
                f"{len(chunks)} chunks | reuse: {reused_count} | "
                f"embed mới: {len(chunks) - reused_count}"
            )

        if chunks_to_embed:
            print(f"[Embedder] Đang embed {len(chunks_to_embed)} chunks...")
            embed_chunks(
                model=model,
                chunks=chunks_to_embed,
                batch_size=cfg.batch_size,
                max_tokens=MAX_MODEL_TOKENS,
            )
        else:
            print(
                "[Embedder] Toàn bộ chunk đã tái sử dụng embedding, "
                "bỏ qua bước embedding."
            )

        try:
            for (doc_code, version), (
                file_name,
                file_sha256,
                chunk_status,
                start_time,
                is_new_version,
            ) in doc_meta_map.items():
                upsert_policy_document(
                    conn=conn,
                    doc_code=doc_code,
                    version=version,
                    file_name=file_name,
                    file_sha256=file_sha256,
                    status=chunk_status,
                    start_time=start_time,
                    is_new_version=is_new_version,
                )
                if is_new_version:
                    set_superseded_end_time(
                        conn=conn,
                        doc_code=doc_code,
                        exclude_version=version,
                        next_start_time=start_time,
                    )

            upserted, archived_chunks = upsert_and_archive_chunks(
                conn=conn,
                chunks_to_upsert=chunks_to_upsert,
                active_doc_versions=active_doc_versions,
                new_versions=new_versions,
                commit=False,
            )

            for doc_code, version, end_time in archive_targets or []:
                archive_document_by_key(conn, doc_code, version, end_time=end_time)
                archived_docs += 1

            conn.commit()
        except Exception:
            conn.rollback()
            raise

    print(
        f"[Done] Skipped: {skipped_count} files | "
        f"Upserted: {upserted} chunks | Archived chunks: {archived_chunks} | "
        f"Archived docs: {archived_docs}"
    )


if __name__ == "__main__":
    main()
