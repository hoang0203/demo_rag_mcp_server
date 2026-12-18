import os


from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


def _require_env(key: str) -> str:
    value = os.environ[key].strip()
    if not value:
        raise ValueError(f"Environment variable '{key}' is empty")
    return value


def _resolve_path(raw_value: str) -> str:
    path = Path(raw_value)
    if not path.is_absolute():
        path = (BASE_DIR / path).resolve()
    return str(path)


PG_HOST = _require_env("PG_HOST")
PG_PORT = int(_require_env("PG_PORT"))
PG_DATABASE = _require_env("PG_DATABASE")

MCP_USERNAME = _require_env("MCP_USERNAME")
MCP_PASSWORD = _require_env("MCP_PASSWORD")

MODEL_ID = _require_env("MODEL_ID")
MODEL_PATH = _resolve_path(_require_env("MODEL_PATH"))
HF_CACHE_DIR = _resolve_path(_require_env("HF_CACHE_DIR"))
POLICIES_DIR = _resolve_path(_require_env("POLICIES_DIR"))

MAX_MODEL_TOKENS = int(_require_env("MAX_MODEL_TOKENS"))
DEFAULT_OVERLAP_CHARS = int(_require_env("DEFAULT_OVERLAP_CHARS"))

MCP_HOST = _require_env("MCP_HOST")
MCP_PORT = int(_require_env("MCP_PORT"))
MCP_STREAMABLE_HTTP_PATH = _require_env("MCP_STREAMABLE_HTTP_PATH")


def build_database_url() -> str:
    pg_host = _require_env("PG_HOST")
    pg_port = int(_require_env("PG_PORT"))
    pg_database = _require_env("PG_DATABASE")
    mcp_username = _require_env("MCP_USERNAME")
    mcp_password = _require_env("MCP_PASSWORD")

    return (
        f"postgresql://{mcp_username}:{mcp_password}"
        f"@{pg_host}:{pg_port}/{pg_database}"
    )
