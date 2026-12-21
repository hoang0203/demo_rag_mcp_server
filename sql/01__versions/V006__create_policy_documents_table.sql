CREATE TABLE IF NOT EXISTS policy_documents (
    doc_code TEXT PRIMARY KEY,
    version TEXT NOT NULL,
    file_name TEXT NOT NULL,
    file_sha256 TEXT NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
