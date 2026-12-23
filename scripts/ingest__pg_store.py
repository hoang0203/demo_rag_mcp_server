from __future__ import annotations

from collections.abc import Generator
from contextlib import contextmanager
from datetime import datetime, timezone

import psycopg
from pgvector.psycopg import register_vector

from scripts.ingest__core import PolicyChunk

_SELECT_HASHES_SQL = """
SELECT content_hash
FROM policy_chunks
WHERE doc_code = %s AND version = %s
"""

_SELECT_REUSABLE_EMBEDDINGS_SQL = """
SELECT DISTINCT ON (content_hash)
    content_hash,
    embedding
FROM policy_chunks
WHERE content_hash = ANY(%s)
  AND embedding IS NOT NULL
ORDER BY content_hash, chunk_id DESC
"""

_UPSERT_NEW_VERSION_CHUNK_SQL = """
INSERT INTO policy_chunks (
    doc_code,
    doc_title,
    version,
    section_path,
    chunk_index,
    content,
    content_hash,
    status,
    start_time,
    end_time,
    embedding
)
VALUES (%s, %s, %s, %s, %s, %s, %s, 'scheduled', %s, NULL, %s)
"""

_UPSERT_IN_PLACE_CHUNK_SQL = """
INSERT INTO policy_chunks (
    doc_code,
    doc_title,
    version,
    section_path,
    chunk_index,
    content,
    content_hash,
    status,
    start_time,
    end_time,
    embedding
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, NULL, %s)
ON CONFLICT (doc_code, version, content_hash)
DO UPDATE SET
    doc_title    = EXCLUDED.doc_title,
    section_path = EXCLUDED.section_path,
    chunk_index  = EXCLUDED.chunk_index,
    content      = EXCLUDED.content,
    embedding    = EXCLUDED.embedding,
    status       = 'active',
    start_time   = NOW(),
    end_time     = NULL
"""

_ARCHIVE_STALE_WITH_HASHES_SQL = """
UPDATE policy_chunks
SET status   = 'archived',
    end_time = COALESCE(end_time, GREATEST(start_time, %s))
WHERE doc_code = %s
  AND version  = %s
  AND status  <> 'archived'
  AND NOT (content_hash = ANY(%s))
"""

_ARCHIVE_ALL_FOR_DOC_VER_SQL = """
UPDATE policy_chunks
SET status   = 'archived',
    end_time = COALESCE(end_time, GREATEST(start_time, %s))
WHERE doc_code = %s
  AND version  = %s
  AND status  <> 'archived'
"""


@contextmanager
def get_pg_connection(dsn: str) -> Generator[psycopg.Connection, None, None]:
    with psycopg.connect(dsn, autocommit=False) as conn:
        register_vector(conn)
        yield conn


def fetch_existing_hashes(
    conn: psycopg.Connection,
    doc_code: str,
    version: str,
) -> set[str]:
    with conn.cursor() as cur:
        cur.execute(_SELECT_HASHES_SQL, (doc_code, version), prepare=True)
        return {row[0] for row in cur.fetchall()}


def fetch_reusable_embeddings(
    conn: psycopg.Connection,
    content_hashes: list[str],
) -> dict[str, list[float]]:
    if not content_hashes:
        return {}
    unique_hashes = list(dict.fromkeys(content_hashes))
    with conn.cursor() as cur:
        cur.execute(
            _SELECT_REUSABLE_EMBEDDINGS_SQL,
            (unique_hashes,),
            prepare=True,
        )
        rows = cur.fetchall()
    return {
        content_hash: list(embedding.to_list())
        for content_hash, embedding in rows
        if embedding is not None
    }


def upsert_and_archive_chunks(
    conn: psycopg.Connection,
    chunks_to_upsert: list[PolicyChunk],
    active_doc_versions: dict[tuple[str, str], set[str]],
    new_versions: set[tuple[str, str]] | None = None,
    *,
    commit: bool = False,
) -> tuple[int, int]:
    upserted_count = 0
    archived_count = 0
    now_utc = datetime.now(timezone.utc)
    new_ver_set = new_versions or set()

    with conn.cursor() as cur:
        for chunk in chunks_to_upsert:
            if chunk.embedding is None:
                continue
            is_new = (chunk.doc_code, chunk.version) in new_ver_set
            start_time = chunk.start_time or now_utc
            if is_new:
                cur.execute(
                    _UPSERT_NEW_VERSION_CHUNK_SQL,
                    (
                        chunk.doc_code,
                        chunk.doc_title,
                        chunk.version,
                        chunk.section_path,
                        chunk.chunk_index,
                        chunk.content,
                        chunk.content_hash,
                        start_time,
                        chunk.embedding,
                    ),
                    prepare=True,
                )
            else:
                status = chunk.status if chunk.status in {"scheduled", "active"} else "active"
                cur.execute(
                    _UPSERT_IN_PLACE_CHUNK_SQL,
                    (
                        chunk.doc_code,
                        chunk.doc_title,
                        chunk.version,
                        chunk.section_path,
                        chunk.chunk_index,
                        chunk.content,
                        chunk.content_hash,
                        status,
                        start_time,
                        chunk.embedding,
                    ),
                    prepare=True,
                )
            upserted_count += 1

        for (doc_code, version), valid_hashes in active_doc_versions.items():
            if valid_hashes:
                cur.execute(
                    _ARCHIVE_STALE_WITH_HASHES_SQL,
                    (now_utc, doc_code, version, list(valid_hashes)),
                    prepare=True,
                )
            else:
                cur.execute(
                    _ARCHIVE_ALL_FOR_DOC_VER_SQL,
                    (now_utc, doc_code, version),
                    prepare=True,
                )
            archived_count += cur.rowcount

    if commit:
        conn.commit()
    return upserted_count, archived_count
