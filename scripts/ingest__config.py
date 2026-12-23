from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import quote_plus
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def _require_env(key: str) -> str:
    value = os.getenv(key)
    if value is None or not value.strip():
        raise ValueError(f"Missing required environment variable: {key}")
    return value.strip()


def _resolve_required_path(key: str) -> Path:
    raw_value = _require_env(key)
    path = Path(raw_value)
    if not path.is_absolute():
        path = (PROJECT_ROOT / path).resolve()
    return path


def _parse_bool_env(key: str, default: bool = False) -> bool:
    raw = os.getenv(key)
    if raw is None or not raw.strip():
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _parse_default_status() -> str:
    raw = os.getenv("DEFAULT_DOC_STATUS", "scheduled").strip().lower()
    if raw not in {"scheduled", "active"}:
        raise ValueError(
            f"Invalid DEFAULT_DOC_STATUS: {raw} (must be 'scheduled' or 'active')"
        )
    return raw


def _parse_timezone() -> str:
    tz_name = os.getenv("POLICY_TIMEZONE", "Asia/Ho_Chi_Minh").strip()
    try:
        ZoneInfo(tz_name)
    except ZoneInfoNotFoundError as exc:
        raise ValueError(f"Invalid POLICY_TIMEZONE: {tz_name}") from exc
    return tz_name


@dataclass(frozen=True)
class IngestionConfig:
    pg_host: str
    pg_port: int
    pg_database: str
    ingestion_username: str
    ingestion_password: str
    model_id: str
    model_path: Path
    hf_cache_dir: Path
    policies_dir: Path
    embedding_dim: int = 768
    batch_size: int = 32
    default_doc_status: str = "scheduled"
    policy_timezone: str = "Asia/Ho_Chi_Minh"
    prune_removed_docs: bool = False

    @property
    def pg_dsn(self) -> str:
        user = quote_plus(self.ingestion_username)
        password = quote_plus(self.ingestion_password)
        return (
            f"postgresql://{user}:{password}"
            f"@{self.pg_host}:{self.pg_port}/{self.pg_database}"
        )


def load_config() -> IngestionConfig:
    pg_host = _require_env("PG_HOST")
    raw_port = _require_env("PG_PORT")
    try:
        pg_port = int(raw_port)
    except ValueError as exc:
        raise ValueError(f"Invalid PG_PORT value (must be an integer): {raw_port}") from exc

    pg_database = _require_env("PG_DATABASE")
    ingestion_username = _require_env("INGESTION_USERNAME")
    ingestion_password = _require_env("INGESTION_PASSWORD")
    model_id = _require_env("MODEL_ID")

    model_path = _resolve_required_path("MODEL_PATH")
    hf_cache_dir = _resolve_required_path("HF_CACHE_DIR")
    policies_dir = _resolve_required_path("POLICIES_DIR")

    return IngestionConfig(
        pg_host=pg_host,
        pg_port=pg_port,
        pg_database=pg_database,
        ingestion_username=ingestion_username,
        ingestion_password=ingestion_password,
        model_id=model_id,
        model_path=model_path,
        hf_cache_dir=hf_cache_dir,
        policies_dir=policies_dir,
        default_doc_status=_parse_default_status(),
        policy_timezone=_parse_timezone(),
        prune_removed_docs=_parse_bool_env("PRUNE_REMOVED_DOCS", default=False),
    )
