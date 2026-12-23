CREATE OR REPLACE FUNCTION fn_get_policy_context(
    p_doc_code    VARCHAR,
    p_version     VARCHAR,
    p_chunk_index INT,
    p_window      INT DEFAULT 1
)
RETURNS TABLE (
    chunk_id      BIGINT,
    doc_code      VARCHAR(64),
    doc_title     TEXT,
    version       VARCHAR(32),
    section_path  TEXT,
    chunk_index   INT,
    content       TEXT,
    is_center     BOOLEAN
)
LANGUAGE sql
STABLE
AS $$
SELECT
    chunk_id,
    doc_code,
    doc_title,
    version,
    section_path,
    chunk_index,
    content,
    (chunk_index = p_chunk_index) AS is_center
FROM vw_policy_chunks_enriched
WHERE doc_code = p_doc_code
  AND version  = p_version
  AND status IN ('active', 'scheduled')
  AND start_time <= NOW()
  AND chunk_index BETWEEN (p_chunk_index - GREATEST(p_window, 0))
                        AND (p_chunk_index + GREATEST(p_window, 0))
ORDER BY chunk_index ASC;
$$;
