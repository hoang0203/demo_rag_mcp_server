-- Tra cứu theo tài liệu / phiên bản
CREATE INDEX IF NOT EXISTS idx_policy_chunks_doc_ver
    ON policy_chunks (doc_code, version);