from __future__ import annotations

from pathlib import Path

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

from scripts.ingest__chunker import (
    DEFAULT_OVERLAP_CHARS,
    MAX_MODEL_TOKENS,
    PolicyChunk,
    build_chunks_from_directory,
    # count_tokens,
)
from scripts.ingest__config import load_config
from scripts.ingest__embedder import embed_chunks, load_model
from scripts.ingest__pg_store import (
    fetch_existing_hashes,
    get_pg_connection,
    upsert_and_prune_chunks,
)

PROJECT_ROOT = Path(__file__).resolve().parent


def main() -> None:
    load_dotenv(dotenv_path=PROJECT_ROOT / ".env", override=False)

    cfg = load_config()
    print(
        f"[Config] DB={cfg.pg_host}:{cfg.pg_port}/{cfg.pg_database} "
        f"| Policies={cfg.policies_dir}"
    )

    print(f"[Embedder] Đang nạp model '{cfg.model_id}'...")
    model: SentenceTransformer = load_model(
        model_id=cfg.model_id,
        model_path=cfg.model_path,
        hf_cache_dir=cfg.hf_cache_dir,
        expected_dim=cfg.embedding_dim,
        max_seq_length=MAX_MODEL_TOKENS,
    )

    print("[Chunker] Đang tách câu, gom semantic chunk và chia nhỏ chunk > 256 tokens...")
    grouped_chunks = build_chunks_from_directory(
        policies_dir=cfg.policies_dir,
        # policies_dir=Path(r"D:\Project\Learning\mcp_rag\policies\hr"),
        embedding_model=model,
        max_tokens=MAX_MODEL_TOKENS,
        chunk_overlap=DEFAULT_OVERLAP_CHARS,
        batch_size=cfg.batch_size,
    )
    print(f"[Chunker] Đã đọc {len(grouped_chunks)} nhóm (doc_code, version).")

    # for key, chunks in grouped_chunks.items():
    #     doc_code, version = key
    #     for chunk in chunks:
    #         print(
    #             f"  - {doc_code} ({version}): {count_tokens(chunk.content, model.tokenizer)} tokens | "
    #             f"{chunk.content}"
    #         )
    chunks_to_embed: list[PolicyChunk] = []
    active_doc_versions: dict[tuple[str, str], set[str]] = {}

    with get_pg_connection(cfg.pg_dsn) as conn:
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

        upserted, deleted = upsert_and_prune_chunks(
            conn=conn,
            chunks_to_upsert=chunks_to_embed,
            active_doc_versions=active_doc_versions,
        )

    print(f"[Done] Upserted: {upserted} chunks | Deleted stale: {deleted} chunks.")


if __name__ == "__main__":
    main()
