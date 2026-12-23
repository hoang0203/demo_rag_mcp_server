CREATE OR REPLACE VIEW vw_policy_chunks_enriched AS
SELECT
    chunk_id,
    doc_code,
    doc_title,
    version,
    section_path,
    chunk_index,
    content,
    content_hash,
    embedding,
    content_tsv,
    status,
    start_time,
    end_time
FROM policy_chunks;
