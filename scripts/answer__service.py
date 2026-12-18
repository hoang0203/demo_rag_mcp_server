from typing import Optional

from scripts.answer__db import get_policy_context_rows, search_policies_hybrid_rows
from scripts.answer__embedder import embed_query
from scripts.answer__formatter import CONTEXT_COLUMNS, SEARCH_COLUMNS, rows_to_csv


def run_search_policies(
    query: str,
    top_k: int = 5,
    doc_code: Optional[str] = None,
    version: Optional[str] = None,
) -> str:
    clean_query = (query or "").strip()
    if not clean_query:
        return "error\nQuery trống, vui lòng cung cấp nội dung cần tra cứu."

    safe_top_k = max(1, min(int(top_k), 20))
    clean_doc_code = doc_code.strip() if doc_code and doc_code.strip() else None
    clean_version = version.strip() if version and version.strip() else None

    query_vec_str = embed_query(clean_query)
    rows = search_policies_hybrid_rows(
        query_text=clean_query,
        query_embedding_str=query_vec_str,
        top_k=safe_top_k,
        doc_code=clean_doc_code,
        version=clean_version,
    )
    return rows_to_csv(SEARCH_COLUMNS, rows)


def run_get_policy_context(
    doc_code: str,
    version: str,
    chunk_index: int,
    window: int = 1,
) -> str:
    clean_doc_code = (doc_code or "").strip()
    clean_version = (version or "").strip()
    if not clean_doc_code or not clean_version:
        return "error\nThiếu doc_code hoặc version."

    safe_window = max(0, min(int(window), 5))
    rows = get_policy_context_rows(
        doc_code=clean_doc_code,
        version=clean_version,
        chunk_index=int(chunk_index),
        window=safe_window,
    )
    return rows_to_csv(CONTEXT_COLUMNS, rows)
