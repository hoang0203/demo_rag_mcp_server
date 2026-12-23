-- Mỗi doc_code chỉ được có tối đa 1 bản active
CREATE UNIQUE INDEX IF NOT EXISTS uq_policy_documents_one_active
    ON policy_documents (doc_code)
    WHERE status = 'active';

-- Tra cứu ứng viên cutover theo thời gian
CREATE INDEX IF NOT EXISTS idx_policy_documents_scheduled_due
    ON policy_documents (doc_code, start_time DESC)
    WHERE status = 'scheduled';

-- Partial index vùng nóng cho policy_chunks
CREATE INDEX IF NOT EXISTS idx_policy_chunks_hot_doc_ver
    ON policy_chunks (doc_code, version)
    WHERE status IN ('active', 'scheduled');

-- Vector HNSW partial index cho vùng dữ liệu đang phục vụ / chờ cutover
DROP INDEX IF EXISTS idx_policy_chunks_embedding_hnsw;

CREATE INDEX IF NOT EXISTS idx_policy_chunks_embedding_hnsw_hot
    ON policy_chunks USING hnsw (embedding vector_cosine_ops)
    WITH (m = 16, ef_construction = 64)
    WHERE status IN ('active', 'scheduled');
