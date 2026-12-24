-- 1. Re-enforce the status vs end_time invariant according to the new concept
ALTER TABLE policy_documents
    DROP CONSTRAINT IF EXISTS chk_policy_docs_end_time_order;

ALTER TABLE policy_chunks
    DROP CONSTRAINT IF EXISTS chk_policy_chunks_end_time_order;

ALTER TABLE policy_documents
    ADD CONSTRAINT chk_policy_docs_lifecycle_times
        CHECK (
            (status = 'scheduled' AND end_time IS NULL)
            OR
            (status = 'active' AND (end_time IS NULL OR end_time >= start_time))
            OR
            (status = 'archived' AND end_time IS NOT NULL AND end_time >= start_time)
        );

ALTER TABLE policy_chunks
    ADD CONSTRAINT chk_policy_chunks_lifecycle_times
        CHECK (
            (status = 'scheduled' AND end_time IS NULL)
            OR
            (status = 'active' AND (end_time IS NULL OR end_time >= start_time))
            OR
            (status = 'archived' AND end_time IS NOT NULL AND end_time >= start_time)
        );

-- 2. Ensure at most one active version per doc_code
CREATE UNIQUE INDEX IF NOT EXISTS uq_policy_documents_one_active
    ON policy_documents (doc_code)
    WHERE status = 'active';

-- 3. Indexes supporting the promote job & hot region
CREATE INDEX IF NOT EXISTS idx_policy_documents_scheduled_due
    ON policy_documents (doc_code, start_time DESC)
    WHERE status = 'scheduled';

CREATE INDEX IF NOT EXISTS idx_policy_chunks_hot_doc_ver
    ON policy_chunks (doc_code, version)
    WHERE status IN ('active', 'scheduled');

DROP INDEX IF EXISTS idx_policy_chunks_embedding_hnsw;

CREATE INDEX IF NOT EXISTS idx_policy_chunks_embedding_hnsw_hot
    ON policy_chunks USING hnsw (embedding vector_cosine_ops)
    WITH (m = 16, ef_construction = 64)
    WHERE status IN ('active', 'scheduled');
