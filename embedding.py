from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(dotenv_path=PROJECT_ROOT / ".env", override=False)

from scripts.ingest__chunker import (  # noqa: E402
    DEFAULT_OVERLAP_CHARS,
    MAX_MODEL_TOKENS,
    PolicyChunk,
    parse_markdown_metadata,
    split_body_to_chunks,
)
from scripts.ingest__config import load_config  # noqa: E402
from scripts.ingest__doc_gate import (  # noqa: E402
    compute_file_sha256,
    fetch_document_hashes,
    iter_policy_files,
    parse_doc_key,
    prune_removed_documents,
    upsert_policy_document,
)
from scripts.ingest__embedder import embed_chunks, load_model  # noqa: E402
from scripts.ingest__pg_store import (  # noqa: E402
    fetch_existing_hashes,
    get_pg_connection,
    upsert_and_prune_chunks,
)

if TYPE_CHECKING:
    from sentence_transformers import SentenceTransformer


def main() -> None:
    cfg = load_config()
    print(
        f"[Config] DB={cfg.pg_host}:{cfg.pg_port}/{cfg.pg_database} "
        f"| Policies={cfg.policies_dir}"
    )

    policy_files = iter_policy_files(cfg.policies_dir)
    file_records: list[tuple[Path, str, str, str]] = []
    active_doc_codes: set[str] = set()

    for file_path in policy_files:
        doc_code, version = parse_doc_key(file_path)
        file_sha256 = compute_file_sha256(file_path)
        file_records.append((file_path, doc_code, version, file_sha256))
        active_doc_codes.add(doc_code)

    changed_files: list[tuple[Path, str, str, str]] = []
    skipped_count = 0
    pruned_docs = 0

    with get_pg_connection(cfg.pg_dsn) as conn:
        stored_docs = fetch_document_hashes(conn)

        for file_path, doc_code, version, file_sha256 in file_records:
            stored = stored_docs.get(doc_code)
            if stored is not None and stored[1] == file_sha256:
                skipped_count += 1
                print(f"  - [SKIP] {doc_code} ({version}): file_sha256 không đổi.")
                continue
            changed_files.append((file_path, doc_code, version, file_sha256))

        if not changed_files:
            try:
                pruned_docs = prune_removed_documents(conn, active_doc_codes)
                conn.commit()
            except Exception:
                conn.rollback()
                raise
            print(
                f"[Done] Skipped: {skipped_count} files | "
                f"Changed: 0 | Pruned docs: {pruned_docs}"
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
        for file_path, _, _, _ in changed_files:
            doc_code, doc_title, version, body = parse_markdown_metadata(file_path)
            key = (doc_code, version)
            file_chunks = split_body_to_chunks(
                body=body,
                doc_code=doc_code,
                doc_title=doc_title,
                version=version,
                embedding_model=model,
                max_tokens=MAX_MODEL_TOKENS,
                chunk_overlap=DEFAULT_OVERLAP_CHARS,
                batch_size=cfg.batch_size,
            )
            grouped_chunks.setdefault(key, []).extend(file_chunks)

        for _, items in grouped_chunks.items():
            for idx, item in enumerate(items):
                item.chunk_index = idx

        chunks_to_embed: list[PolicyChunk] = []
        active_doc_versions: dict[tuple[str, str], set[str]] = {}
        for key, chunks in grouped_chunks.items():
            doc_code, version = key
            existing_hashes = fetch_existing_hashes(conn, doc_code, version)
            current_hashes = {c.content_hash for c in chunks}
            active_doc_versions[key] = current_hashes

            changed_or_new = [
                c for c in chunks if c.content_hash not in existing_hashes
            ]
            print(
                f"  - {doc_code} ({version}): {len(chunks)} chunks | "
                f"mới/đổi: {len(changed_or_new)} | "
                f"bỏ qua: {len(chunks) - len(changed_or_new)}"
            )
            chunks_to_embed.extend(changed_or_new)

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
                "[Embedder] Không có chunk mới hoặc thay đổi, "
                "bỏ qua bước embedding."
            )

        try:
            upserted, deleted = upsert_and_prune_chunks(
                conn=conn,
                chunks_to_upsert=chunks_to_embed,
                active_doc_versions=active_doc_versions,
            )

            for file_path, doc_code, version, file_sha256 in changed_files:
                upsert_policy_document(
                    conn=conn,
                    doc_code=doc_code,
                    version=version,
                    file_name=file_path.name,
                    file_sha256=file_sha256,
                )

            pruned_docs = prune_removed_documents(conn, active_doc_codes)
            conn.commit()
        except Exception:
            conn.rollback()
            raise

    print(
        f"[Done] Skipped: {skipped_count} files | "
        f"Upserted: {upserted} chunks | Deleted stale: {deleted} chunks | "
        f"Pruned docs: {pruned_docs}"
    )


if __name__ == "__main__":
    main()
