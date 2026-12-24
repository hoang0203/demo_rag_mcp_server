-- Temporarily relax constraints to support assigning end_time = next.start_time on active versions
-- before running backfill/reconcile in V011 and enforcing them again in V012.
ALTER TABLE policy_documents
    DROP CONSTRAINT IF EXISTS chk_policy_docs_end_time_by_status,
    DROP CONSTRAINT IF EXISTS chk_policy_docs_lifecycle_times;

ALTER TABLE policy_chunks
    DROP CONSTRAINT IF EXISTS chk_policy_chunks_end_time_by_status,
    DROP CONSTRAINT IF EXISTS chk_policy_chunks_lifecycle_times;

ALTER TABLE policy_documents
    DROP CONSTRAINT IF EXISTS chk_policy_docs_status;

ALTER TABLE policy_documents
    ADD CONSTRAINT chk_policy_docs_status
        CHECK (status IN ('scheduled', 'active', 'archived')),
    ADD CONSTRAINT chk_policy_docs_end_time_order
        CHECK (end_time IS NULL OR end_time >= start_time);

ALTER TABLE policy_chunks
    DROP CONSTRAINT IF EXISTS chk_policy_chunks_status;

ALTER TABLE policy_chunks
    ADD CONSTRAINT chk_policy_chunks_status
        CHECK (status IN ('scheduled', 'active', 'archived')),
    ADD CONSTRAINT chk_policy_chunks_end_time_order
        CHECK (end_time IS NULL OR end_time >= start_time);
