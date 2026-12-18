-- Index GIN cho Full-Text Search
CREATE INDEX IF NOT EXISTS idx_policy_chunks_tsv_gin
    ON policy_chunks USING GIN (content_tsv);