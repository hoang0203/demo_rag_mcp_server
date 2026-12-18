from __future__ import annotations

from collections.abc import Generator
from contextlib import contextmanager

import psycopg
from pgvector.psycopg import register_vector

from scripts.ingest__chunker import PolicyChunk

_SELECT_HASHES_SQL = """
SELECT content_hash
FROM policy_chunks
WHERE doc_code = %s AND version = %s
"""

_UPSERT_CHUNK_SQL = """
INSERT INTO policy_chunks (
    doc_code,
    doc_title,
    version,
    section_path,
    chunk_index,
    content,
    content_hash,
    embedding
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (doc_code, version, content_hash)
DO UPDATE SET
    doc_title    = EXCLUDED.doc_title,
    section_path = EXCLUDED.section_path,
    chunk_index  = EXCLUDED.chunk_index,
    content      = EXCLUDED.content,
    embedding    = EXCLUDED.embedding
"""

_DELETE_STALE_WITH_HASHES_SQL = """
DELETE FROM policy_chunks
WHERE doc_code = %s
  AND version = %s
  AND NOT (content_hash = ANY(%s))
"""

_DELETE_ALL_FOR_DOC_VER_SQL = """
DELETE FROM policy_chunks
WHERE doc_code = %s AND version = %s
"""


@contextmanager
def get_pg_connection(dsn: str) -> Generator[psycopg.Connection, None, None]:
    with psycopg.connect(dsn) as conn:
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


def upsert_and_prune_chunks(
    conn: psycopg.Connection,
    chunks_to_upsert: list[PolicyChunk],
    active_doc_versions: dict[tuple[str, str], set[str]],
) -> tuple[int, int]:
    upserted_count = 0
    deleted_count = 0

    with conn.cursor() as cur:
        for chunk in chunks_to_upsert:
            if chunk.embedding is None:
                continue
            cur.execute(
                _UPSERT_CHUNK_SQL,
                (
                    chunk.doc_code,
                    chunk.doc_title,
                    chunk.version,
                    chunk.section_path,
                    chunk.chunk_index,
                    chunk.content,
                    chunk.content_hash,
                    chunk.embedding,
                ),
                prepare=True,
            )
            upserted_count += 1

        for (doc_code, version), valid_hashes in active_doc_versions.items():
            if valid_hashes:
                cur.execute(
                    _DELETE_STALE_WITH_HASHES_SQL,
                    (doc_code, version, list(valid_hashes)),
                    prepare=True,
                )
            else:
                cur.execute(
                    _DELETE_ALL_FOR_DOC_VER_SQL,
                    (doc_code, version),
                    prepare=True,
                )
            deleted_count += cur.rowcount

    conn.commit()
    return upserted_count, deleted_count
