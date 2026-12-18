from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from huggingface_hub import snapshot_download


def _resolve_path(project_root: Path, raw_value: str | None, default_rel: str) -> Path:
    value = (raw_value or "").strip() or default_rel
    path = Path(value)
    if not path.is_absolute():
        path = project_root / path
    return path.resolve()


def download_model_from_env(env_path: str = ".env") -> Path:
    project_root = Path(__file__).resolve().parent

    resolved_env = Path(env_path)
    if not resolved_env.is_absolute():
        resolved_env = project_root / resolved_env

    if resolved_env.exists():
        load_dotenv(dotenv_path=resolved_env, override=False)

    model_id = os.getenv("MODEL_ID", "").strip()
    if not model_id:
        raise ValueError("Missing MODEL_ID in .env or environment variables.")

    target_dir = _resolve_path(project_root, os.getenv("MODEL_PATH"), "./model")
    cache_dir = _resolve_path(project_root, os.getenv("HF_CACHE_DIR"), "./model/_hf_cache")

    target_dir.mkdir(parents=True, exist_ok=True)
    cache_dir.mkdir(parents=True, exist_ok=True)

    os.environ["HF_HOME"] = str(cache_dir)
    os.environ["HF_HUB_CACHE"] = str(cache_dir)

    print(f"MODEL_ID   : {model_id}")
    print(f"Target dir : {target_dir}")
    print(f"Cache dir  : {cache_dir}")

    local_path = snapshot_download(
        repo_id=model_id,
        local_dir=str(target_dir),
        cache_dir=str(cache_dir),
    )

    print(f"Done. Model saved at: {local_path}")
    return Path(local_path)


if __name__ == "__main__":
    download_model_from_env()
    