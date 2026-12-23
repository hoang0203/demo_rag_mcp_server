-- 1. Mở rộng policy_documents: đổi PK sang (doc_code, version)
ALTER TABLE policy_documents
    DROP CONSTRAINT IF EXISTS policy_documents_pkey;

ALTER TABLE policy_documents
    ADD COLUMN IF NOT EXISTS status     TEXT        NOT NULL DEFAULT 'active',
    ADD COLUMN IF NOT EXISTS start_time TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    ADD COLUMN IF NOT EXISTS end_time   TIMESTAMPTZ NULL;

ALTER TABLE policy_documents
    ADD CONSTRAINT pk_policy_documents PRIMARY KEY (doc_code, version);

-- 2. Mở rộng policy_chunks: đồng bộ lifecycle metadata
ALTER TABLE policy_chunks
    ADD COLUMN IF NOT EXISTS status     TEXT        NOT NULL DEFAULT 'active',
    ADD COLUMN IF NOT EXISTS start_time TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    ADD COLUMN IF NOT EXISTS end_time   TIMESTAMPTZ NULL;

-- 3. Ràng buộc trạng thái & quy tắc end_time
ALTER TABLE policy_documents
    ADD CONSTRAINT chk_policy_docs_status
        CHECK (status IN ('scheduled', 'active', 'archived')),
    ADD CONSTRAINT chk_policy_docs_end_time_by_status
        CHECK (
            (status IN ('scheduled', 'active') AND end_time IS NULL)
            OR
            (status = 'archived' AND end_time IS NOT NULL AND end_time >= start_time)
        );

ALTER TABLE policy_chunks
    ADD CONSTRAINT chk_policy_chunks_status
        CHECK (status IN ('scheduled', 'active', 'archived')),
    ADD CONSTRAINT chk_policy_chunks_end_time_by_status
        CHECK (
            (status IN ('scheduled', 'active') AND end_time IS NULL)
            OR
            (status = 'archived' AND end_time IS NOT NULL AND end_time >= start_time)
        );
