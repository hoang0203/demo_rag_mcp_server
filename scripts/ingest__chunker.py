from __future__ import annotations

import hashlib
import re
import yaml

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from langchain_core.embeddings import Embeddings
from langchain_experimental.text_splitter import SemanticChunker
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
from scripts.ingest__core import (
    DEFAULT_MIN_TAIL_TOKENS,
    DEFAULT_OVERLAP_CHARS,
    MAX_MODEL_TOKENS,
    PolicyChunk,
    PolicyDocumentMeta,
    normalize_version,
    parse_start_time,
    resolve_lifecycle_status,
)


class SentenceTransformerEmbeddingsAdapter(Embeddings):
    """Adapter bọc SentenceTransformer hiện tại cho SemanticChunker."""

    def __init__(self, model: SentenceTransformer, batch_size: int = 32) -> None:
        self.model = model
        self.batch_size = batch_size

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        vectors = self.model.encode(
            texts,
            batch_size=self.batch_size,
            normalize_embeddings=True,
            show_progress_bar=False,
        )
        return [vec.tolist() for vec in vectors]

    def embed_query(self, text: str) -> list[float]:
        vec = self.model.encode(
            [text],
            batch_size=1,
            normalize_embeddings=True,
            show_progress_bar=False,
        )[0]
        return vec.tolist()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def parse_markdown_metadata_full(
    md_path: Path,
    default_status: str = "scheduled",
    tz_name: str = "Asia/Ho_Chi_Minh",
) -> PolicyDocumentMeta:
    raw_text = md_path.read_text(encoding="utf-8")
    meta: dict[str, Any] = {}
    body = raw_text

    if raw_text.startswith("---"):
        parts = raw_text.split("---", 2)
        if len(parts) == 3:
            parsed = yaml.safe_load(parts[1])
            if isinstance(parsed, dict):
                meta = parsed
            body = parts[2].lstrip("\r\n")

    doc_code = str(
        meta.get("doc_code") or meta.get("doc_id") or md_path.stem
    ).strip()
    doc_title = str(
        meta.get("doc_title")
        or meta.get("title")
        or md_path.stem.replace("_", " ").title()
    ).strip()
    version = normalize_version(meta.get("version"))
    start_time = parse_start_time(
        meta.get("effective_date"),
        tz_name=tz_name,
    )
    status = resolve_lifecycle_status(
        meta.get("status"),
        start_time=start_time,
        default_status=default_status,
    )

    return PolicyDocumentMeta(
        doc_code=doc_code,
        doc_title=doc_title,
        version=version,
        status=status,
        start_time=start_time,
        body=body,
    )


def parse_markdown_metadata(md_path: Path) -> tuple[str, str, str, str]:
    """Tách metadata frontmatter và trả về (doc_code, doc_title, version, body)."""
    info = parse_markdown_metadata_full(md_path)
    return info.doc_code, info.doc_title, info.version, info.body


def count_tokens(text: str, tokenizer: Any) -> int:
    return len(tokenizer.encode(text, add_special_tokens=True))


def _expand_short_tail_chunk(
    source_text: str,
    chunks: list[str],
    tokenizer: Any,
    max_tokens: int = MAX_MODEL_TOKENS,
    min_tail_tokens: int = DEFAULT_MIN_TAIL_TOKENS,
) -> list[str]:
    if not chunks or not source_text:
        return chunks

    last_chunk = chunks[-1].strip()
    if count_tokens(last_chunk, tokenizer) >= min_tail_tokens:
        return chunks

    max_content_tokens = max(1, max_tokens - 2)
    source_token_ids = tokenizer.encode(source_text, add_special_tokens=False)
    tail_ids = source_token_ids[-max_content_tokens:]
    expanded_tail = tokenizer.decode(tail_ids, skip_special_tokens=True).strip()

    while expanded_tail and count_tokens(expanded_tail, tokenizer) > max_tokens:
        tail_ids = tail_ids[1:]
        expanded_tail = tokenizer.decode(tail_ids, skip_special_tokens=True).strip()

    if expanded_tail and count_tokens(expanded_tail, tokenizer) > count_tokens(last_chunk, tokenizer):
        chunks[-1] = expanded_tail
    return chunks


def split_oversized_chunk(
    text: str,
    tokenizer: Any,
    max_tokens: int = MAX_MODEL_TOKENS,
    chunk_overlap: int = DEFAULT_OVERLAP_CHARS,
    min_tail_tokens: int = DEFAULT_MIN_TAIL_TOKENS,
) -> list[str]:
    if count_tokens(text, tokenizer) <= max_tokens:
        return [text]

    total_tok = count_tokens(text, tokenizer)
    ratio = max(1.2, len(text) / max(1, total_tok))
    target_chars = max(150, int(max_tokens * ratio * 0.85))

    result_chunks: list[str] | None = None

    for _ in range(8):
        safe_overlap = min(chunk_overlap, max(0, target_chars // 3))
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=target_chars,
            chunk_overlap=safe_overlap,
            separators=["\n\n", "\n", ". ", "; ", ", ", " ", ""],
        )
        candidates = [c.strip() for c in splitter.split_text(text) if c.strip()]
        if candidates and all(count_tokens(c, tokenizer) <= max_tokens for c in candidates):
            result_chunks = candidates
            break
        target_chars = max(100, int(target_chars * 0.8))

    if result_chunks is None:
        token_ids = tokenizer.encode(text, add_special_tokens=False)
        step = max(20, max_tokens - 4)
        fallback_chunks: list[str] = []
        for i in range(0, len(token_ids), step):
            sub_text = tokenizer.decode(token_ids[i : i + step], skip_special_tokens=True).strip()
            if sub_text and count_tokens(sub_text, tokenizer) <= max_tokens:
                fallback_chunks.append(sub_text)
        result_chunks = fallback_chunks

    return _expand_short_tail_chunk(
        source_text=text,
        chunks=result_chunks,
        tokenizer=tokenizer,
        max_tokens=max_tokens,
        min_tail_tokens=min_tail_tokens,
    )


def _infer_section_path(chunk_text: str) -> str:
    headings = re.findall(r"^#{1,6}\s+(.+)$", chunk_text, flags=re.MULTILINE)
    if not headings:
        return ""
    return " > ".join(h.strip() for h in headings)


def split_body_to_chunks(
    body: str,
    doc_code: str,
    doc_title: str,
    version: str,
    embedding_model: SentenceTransformer,
    breakpoint_threshold_type: str = "percentile",
    breakpoint_threshold_amount: float = 85.0,
    max_tokens: int = MAX_MODEL_TOKENS,
    chunk_overlap: int = DEFAULT_OVERLAP_CHARS,
    min_tail_tokens: int = DEFAULT_MIN_TAIL_TOKENS,
    batch_size: int = 32,
    status: str = "scheduled",
    start_time: datetime | None = None,
) -> list[PolicyChunk]:
    clean_body = re.sub(r"\s+", " ", body).strip()
    if not clean_body:
        return []

    tokenizer = embedding_model.tokenizer
    adapter = SentenceTransformerEmbeddingsAdapter(
        model=embedding_model,
        batch_size=batch_size,
    )

    semantic_splitter = SemanticChunker(
        embeddings=adapter,
        breakpoint_threshold_type=breakpoint_threshold_type,
        breakpoint_threshold_amount=breakpoint_threshold_amount,
        sentence_split_regex=r"(?<=[.?!])\s+",
    )

    semantic_chunks = [
        c.strip() for c in semantic_splitter.split_text(clean_body) if c.strip()
    ]

    final_texts: list[str] = []
    for s_chunk in semantic_chunks:
        sub_chunks = split_oversized_chunk(
            text=s_chunk,
            tokenizer=tokenizer,
            max_tokens=max_tokens,
            chunk_overlap=chunk_overlap,
            min_tail_tokens=min_tail_tokens,
        )
        final_texts.extend(sub_chunks)

    effective_start = start_time or datetime.now(timezone.utc)
    chunks: list[PolicyChunk] = []
    for idx, chunk_text in enumerate(final_texts):
        section_path = _infer_section_path(chunk_text)
        chunks.append(
            PolicyChunk(
                doc_code=doc_code,
                doc_title=doc_title,
                version=version,
                section_path=section_path,
                chunk_index=idx,
                content=chunk_text,
                content_hash=sha256_text(chunk_text),
                status=status,
                start_time=effective_start,
                end_time=None,
            )
        )
    return chunks


def build_chunks_from_directory(
    policies_dir: Path,
    embedding_model: SentenceTransformer,
    breakpoint_threshold_type: str = "percentile",
    breakpoint_threshold_amount: float = 85.0,
    max_tokens: int = MAX_MODEL_TOKENS,
    chunk_overlap: int = DEFAULT_OVERLAP_CHARS,
    min_tail_tokens: int = DEFAULT_MIN_TAIL_TOKENS,
    batch_size: int = 32,
) -> dict[tuple[str, str], list[PolicyChunk]]:
    if not policies_dir.exists():
        raise FileNotFoundError(f"Không tìm thấy thư mục POLICIES_DIR: {policies_dir}")

    md_files = sorted(policies_dir.rglob("*.md"))
    if not md_files:
        raise FileNotFoundError(f"Không có file .md nào trong: {policies_dir}")

    grouped: dict[tuple[str, str], list[PolicyChunk]] = {}

    for md_path in md_files:
        doc_code, doc_title, version, body = parse_markdown_metadata(md_path)
        key = (doc_code, version)
        file_chunks = split_body_to_chunks(
            body=body,
            doc_code=doc_code,
            doc_title=doc_title,
            version=version,
            embedding_model=embedding_model,
            breakpoint_threshold_type=breakpoint_threshold_type,
            breakpoint_threshold_amount=breakpoint_threshold_amount,
            max_tokens=max_tokens,
            chunk_overlap=chunk_overlap,
            min_tail_tokens=min_tail_tokens,
            batch_size=batch_size,
        )
        grouped.setdefault(key, []).extend(file_chunks)

    for _, items in grouped.items():
        for idx, item in enumerate(items):
            item.chunk_index = idx

    return grouped
