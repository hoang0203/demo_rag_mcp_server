-- Fast lookup by content_hash when checking whether a chunk already exists
CREATE INDEX IF NOT EXISTS idx_policy_chunks_hash
    ON policy_chunks (content_hash);