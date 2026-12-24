-- Each doc_code can have at most one active version
CREATE UNIQUE INDEX IF NOT EXISTS uq_policy_documents_one_active
    ON policy_documents (doc_code)
    WHERE status = 'active';

-- Look up cutover candidates by time
CREATE INDEX IF NOT EXISTS idx_policy_documents_scheduled_due
    ON policy_documents (doc_code, start_time DESC)
    WHERE status = 'scheduled';

-- Partial hot-region index for policy_chunks
CREATE INDEX IF NOT EXISTS idx_policy_chunks_hot_doc_ver
    ON policy_chunks (doc_code, version)
    WHERE status IN ('active', 'scheduled');

-- Partial vector HNSW index for data currently served / awaiting cutover
DROP INDEX IF EXISTS idx_policy_chunks_embedding_hnsw;

CREATE INDEX IF NOT EXISTS idx_policy_chunks_embedding_hnsw_hot
    ON policy_chunks USING hnsw (embedding vector_cosine_ops)
    WITH (m = 16, ef_construction = 64)
    WHERE status IN ('active', 'scheduled');
