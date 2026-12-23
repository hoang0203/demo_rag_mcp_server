import psycopg


from psycopg.rows import dict_row
from typing import Optional

from scripts.answer__config import build_database_url


def _query_db(sql: str, params: tuple) -> list[dict]:
    conn_info = build_database_url()
    with psycopg.connect(conn_info, row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            return [dict(row) for row in cur.fetchall()]


def search_policies_hybrid_rows(
    query_text: str,
    query_embedding_str: str,
    top_k: int = 5,
    doc_code: Optional[str] = None,
    version: Optional[str] = None,
) -> list[dict]:
    sql = """
        SELECT
            chunk_id,
            doc_code,
            doc_title,
            version,
            section_path,
            chunk_index,
            ROUND(rrf_score::numeric, 6) AS rrf_score,
            content
        FROM fn_search_policies_hybrid(
            %s::text,
            %s::vector(768),
            %s::int,
            %s::varchar,
            %s::varchar
        );
    """
    return _query_db(
        sql,
        (query_text, query_embedding_str, top_k, doc_code, version),
    )


def get_policy_context_rows(
    doc_code: str,
    version: str,
    chunk_index: int,
    window: int = 1,
) -> list[dict]:
    sql = """
        SELECT
            chunk_id,
            doc_code,
            doc_title,
            version,
            section_path,
            chunk_index,
            is_center,
            content
        FROM fn_get_policy_context(
            %s::varchar,
            %s::varchar,
            %s::int,
            %s::int
        );
    """
    return _query_db(
        sql,
        (doc_code, version, chunk_index, window),
    )
