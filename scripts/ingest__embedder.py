from __future__ import annotations

import os
from pathlib import Path

from sentence_transformers import SentenceTransformer

from scripts.ingest__chunker import MAX_MODEL_TOKENS, PolicyChunk, count_tokens

DEFAULT_MAX_SEQ_LENGTH = MAX_MODEL_TOKENS


def _resolve_model_source(model_id: str, model_path: Path) -> str:
    if model_path.exists() and model_path.is_dir():
        if (model_path / "config.json").exists() or (model_path / "modules.json").exists():
            return str(model_path)

        safe_folder = model_id.replace("/", "_")
        candidate = model_path / safe_folder
        if candidate.exists():
            return str(candidate)

    return model_id


def load_model(
    model_id: str,
    model_path: Path,
    hf_cache_dir: Path,
    expected_dim: int = 768,
    max_seq_length: int = DEFAULT_MAX_SEQ_LENGTH,
) -> SentenceTransformer:
    hf_cache_dir.mkdir(parents=True, exist_ok=True)
    model_path.mkdir(parents=True, exist_ok=True)

    os.environ["HF_HOME"] = str(hf_cache_dir)
    os.environ["SENTENCE_TRANSFORMERS_HOME"] = str(hf_cache_dir)

    source = _resolve_model_source(model_id, model_path)
    model = SentenceTransformer(source, cache_folder=str(hf_cache_dir))

    actual_dim = model.get_embedding_dimension()
    if actual_dim != expected_dim:
        raise ValueError(
            f"Embedding dimension không khớp: kỳ vọng {expected_dim}, thực tế {actual_dim}"
        )

    current_max = getattr(model, "max_seq_length", max_seq_length)
    model.max_seq_length = min(current_max, max_seq_length)

    return model


def embed_chunks(
    model: SentenceTransformer,
    chunks: list[PolicyChunk],
    batch_size: int = 32,
    max_tokens: int = DEFAULT_MAX_SEQ_LENGTH,
) -> list[PolicyChunk]:
    if not chunks:
        return []

    # tokenizer = model.tokenizer
    # oversized_count = 0

    # for chunk in chunks:
    #     token_count = count_tokens(chunk.content, tokenizer)
    #     if token_count > max_tokens:
    #         oversized_count += 1
    #         preview = chunk.content[:120].replace("\n", " ")
    #         print(
    #             f"[Warning] Chunk vượt quá {max_tokens} tokens ({token_count} tokens): "
    #             f"doc={chunk.doc_code} ({chunk.version}) | chunk_index={chunk.chunk_index} "
    #             f"| preview='{preview}...'"
    #         )

    # if oversized_count:
    #     raise ValueError(
    #         f"[Embedder] Dừng chương trình: có {oversized_count}/{len(chunks)} chunks "
    #         f"vượt quá {max_tokens} tokens."
    #     )

    texts = [c.content for c in chunks]
    vectors = model.encode(
        texts,
        batch_size=batch_size,
        normalize_embeddings=True,
        show_progress_bar=False,
    )

    for chunk, vec in zip(chunks, vectors):
        chunk.embedding = vec.tolist()

    return chunks
