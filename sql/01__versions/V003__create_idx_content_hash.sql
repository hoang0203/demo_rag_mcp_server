-- Tra cứu nhanh theo content_hash khi kiểm tra chunk đã tồn tại
CREATE INDEX IF NOT EXISTS idx_policy_chunks_hash
    ON policy_chunks (content_hash);