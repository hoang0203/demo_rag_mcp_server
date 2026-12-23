import os


from pathlib import Path
from sentence_transformers import SentenceTransformer
from typing import Optional

from scripts.answer__config import HF_CACHE_DIR, MAX_MODEL_TOKENS, MODEL_ID, MODEL_PATH


_embed_model: Optional[SentenceTransformer] = None


def _has_local_model_files(path_str: str) -> bool:
    p = Path(path_str)
    if not p.exists() or not p.is_dir():
        return False
    return any(
        (p / marker).exists()
        for marker in ("config.json", "modules.json", "sentence_bert_config.json")
    )


def get_embedding_model() -> SentenceTransformer:
    global _embed_model
    if _embed_model is None:
        os.environ.setdefault("HF_HOME", HF_CACHE_DIR)
        source = MODEL_PATH if _has_local_model_files(MODEL_PATH) else MODEL_ID
        model = SentenceTransformer(
            source,
            cache_folder=HF_CACHE_DIR,
        )
        model.max_seq_length = MAX_MODEL_TOKENS
        _embed_model = model
    return _embed_model


def embed_query(text: str) -> str:
    """Chuyển query text thành chuỗi vector pgvector '[0.1,0.2,...]' (768 chiều)."""
    model = get_embedding_model()
    vec = model.encode(text, normalize_embeddings=True).tolist()
    return "[" + ",".join(f"{x:.6f}" for x in vec) + "]"
