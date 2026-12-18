-- Index HNSW cho tìm kiếm vector cosine (768 chiều)
CREATE INDEX IF NOT EXISTS idx_policy_chunks_embedding_hnsw
    ON policy_chunks USING hnsw (embedding vector_cosine_ops)
    WITH (m = 16, ef_construction = 64);