import os


from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any
from zoneinfo import ZoneInfo


MAX_MODEL_TOKENS = int(os.environ.get("MAX_MODEL_TOKENS", 256))
DEFAULT_OVERLAP_CHARS = int(os.environ.get("DEFAULT_OVERLAP_CHARS", 100))
DEFAULT_MIN_TAIL_TOKENS = MAX_MODEL_TOKENS - DEFAULT_OVERLAP_CHARS - 10


@dataclass
class PolicyDocumentMeta:
    doc_code: str
    doc_title: str
    version: str
    status: str
    start_time: datetime
    body: str


@dataclass
class PolicyChunk:
    doc_code: str
    doc_title: str
    version: str
    section_path: str
    chunk_index: int
    content: str
    content_hash: str
    status: str = "scheduled"
    start_time: datetime | None = None
    end_time: datetime | None = None
    embedding: list[float] | None = None


def normalize_version(raw_version: Any) -> str:
    if raw_version is None:
        return "v1.0"
    ver = str(raw_version).strip()
    if not ver:
        return "v1.0"
    return ver if ver.startswith("v") else f"v{ver}"


def parse_start_time(
    raw_value: Any,
    tz_name: str = "Asia/Ho_Chi_Minh",
) -> datetime:
    tz = ZoneInfo(tz_name)
    now_utc = datetime.now(timezone.utc)

    if raw_value is None:
        return now_utc

    if isinstance(raw_value, datetime):
        dt = raw_value
    else:
        text = str(raw_value).strip()
        if not text:
            return now_utc
        if text.endswith("Z"):
            text = text[:-1] + "+00:00"
        dt = datetime.fromisoformat(text)

    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=tz)

    return dt.astimezone(tz)


def resolve_lifecycle_status(
    raw_status: Any,
    start_time: datetime,
    default_status: str = "scheduled",
) -> str:
    if raw_status is not None and str(raw_status).strip():
        status = str(raw_status).strip().lower()
        if status not in {"scheduled", "active", "archived"}:
            raise ValueError(f"Unsupported frontmatter status: {status}")
        if status == "archived":
            return "scheduled"
        return status
    return default_status
