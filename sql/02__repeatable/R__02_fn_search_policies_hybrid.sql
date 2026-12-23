CREATE OR REPLACE FUNCTION fn_search_policies_hybrid(
    p_query_text      TEXT,
    p_query_embedding vector(768),
    p_top_k           INT     DEFAULT 5,
    p_doc_code        VARCHAR DEFAULT NULL,
    p_version         VARCHAR DEFAULT NULL,
    p_rrf_k           INT     DEFAULT 60,
    p_candidate_k     INT     DEFAULT 20
)
RETURNS TABLE (
    chunk_id      BIGINT,
    doc_code      VARCHAR(64),
    doc_title     TEXT,
    version       VARCHAR(32),
    section_path  TEXT,
    chunk_index   INT,
    content       TEXT,
    vec_rank      INT,
    fts_rank      INT,
    vec_distance  DOUBLE PRECISION,
    fts_score     REAL,
    rrf_score     DOUBLE PRECISION
)
LANGUAGE sql
STABLE
AS $$
WITH eligible_docs AS (
    SELECT DISTINCT ON (d.doc_code)
        d.doc_code,
        d.version
    FROM policy_documents d
    WHERE d.status IN ('active', 'scheduled')
      AND d.start_time <= NOW()
      AND (p_doc_code IS NULL OR btrim(p_doc_code) = '' OR d.doc_code = p_doc_code)
      AND (p_version  IS NULL OR btrim(p_version)  = '' OR d.version  = p_version)
    ORDER BY
        d.doc_code,
        d.start_time DESC,
        CASE WHEN d.status = 'active' THEN 0 ELSE 1 END
),
filtered_chunks AS (
    SELECT
        v.chunk_id,
        v.doc_code,
        v.doc_title,
        v.version,
        v.section_path,
        v.chunk_index,
        v.content,
        v.embedding,
        v.content_tsv
    FROM vw_policy_chunks_enriched v
    JOIN eligible_docs ed
      ON ed.doc_code = v.doc_code
     AND ed.version  = v.version
    WHERE v.status IN ('active', 'scheduled')
      AND v.start_time <= NOW()
),
vec_ranked AS (
    SELECT
        chunk_id,
        (embedding <=> p_query_embedding) AS vec_distance,
        ROW_NUMBER() OVER (ORDER BY embedding <=> p_query_embedding ASC, chunk_id ASC)::INT AS vec_rank
    FROM filtered_chunks
    WHERE p_query_embedding IS NOT NULL
    ORDER BY embedding <=> p_query_embedding ASC, chunk_id ASC
    LIMIT GREATEST(p_candidate_k, p_top_k)
),
fts_query AS (
    SELECT plainto_tsquery('simple', COALESCE(p_query_text, '')) AS ts_q
),
fts_ranked AS (
    SELECT
        f.chunk_id,
        ts_rank_cd(f.content_tsv, q.ts_q) AS fts_score,
        ROW_NUMBER() OVER (ORDER BY ts_rank_cd(f.content_tsv, q.ts_q) DESC, f.chunk_id ASC)::INT AS fts_rank
    FROM filtered_chunks f
    CROSS JOIN fts_query q
    WHERE q.ts_q <> ''::tsquery
      AND f.content_tsv @@ q.ts_q
    ORDER BY ts_rank_cd(f.content_tsv, q.ts_q) DESC, f.chunk_id ASC
    LIMIT GREATEST(p_candidate_k, p_top_k)
),
fused AS (
    SELECT
        COALESCE(vr.chunk_id, fr.chunk_id) AS chunk_id,
        vr.vec_rank,
        fr.fts_rank,
        vr.vec_distance,
        fr.fts_score,
        (
            COALESCE(1.0 / (p_rrf_k + vr.vec_rank)::DOUBLE PRECISION, 0.0) +
            COALESCE(1.0 / (p_rrf_k + fr.fts_rank)::DOUBLE PRECISION, 0.0)
        ) AS rrf_score
    FROM vec_ranked vr
    FULL OUTER JOIN fts_ranked fr
        ON vr.chunk_id = fr.chunk_id
)
SELECT
    fu.chunk_id,
    fc.doc_code,
    fc.doc_title,
    fc.version,
    fc.section_path,
    fc.chunk_index,
    fc.content,
    fu.vec_rank,
    fu.fts_rank,
    fu.vec_distance,
    fu.fts_score,
    fu.rrf_score
FROM fused fu
JOIN filtered_chunks fc
    ON fc.chunk_id = fu.chunk_id
ORDER BY fu.rrf_score DESC, fc.doc_code ASC, fc.version ASC, fc.chunk_index ASC
LIMIT GREATEST(p_top_k, 1);
$$;
