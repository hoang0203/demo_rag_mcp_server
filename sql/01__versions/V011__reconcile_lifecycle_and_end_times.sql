-- 1. Normalize status & timestamps on policy_documents
UPDATE policy_documents
SET
    status     = CASE
        WHEN lower(btrim(COALESCE(status, ''))) IN ('scheduled', 'active', 'archived')
            THEN lower(btrim(status))
        ELSE 'active'
    END,
    start_time = COALESCE(start_time, updated_at, NOW()),
    end_time   = CASE
        WHEN lower(btrim(COALESCE(status, ''))) = 'scheduled'
            THEN NULL
        WHEN lower(btrim(COALESCE(status, ''))) = 'archived'
            THEN GREATEST(
                COALESCE(start_time, updated_at, NOW()),
                COALESCE(end_time, updated_at, NOW())
            )
        WHEN end_time IS NOT NULL
            THEN GREATEST(COALESCE(start_time, updated_at, NOW()), end_time)
        ELSE NULL
    END,
    updated_at = NOW();

-- 2. Synchronize lifecycle from policy_documents to policy_chunks by (doc_code, version)
UPDATE policy_chunks c
SET
    status     = d.status,
    start_time = COALESCE(d.start_time, c.start_time, NOW()),
    end_time   = CASE
        WHEN d.status = 'scheduled'
            THEN NULL
        WHEN d.status = 'archived'
            THEN GREATEST(
                COALESCE(d.start_time, c.start_time, NOW()),
                COALESCE(d.end_time, c.end_time, NOW())
            )
        WHEN d.end_time IS NOT NULL
            THEN GREATEST(COALESCE(d.start_time, c.start_time, NOW()), d.end_time)
        ELSE NULL
    END
FROM policy_documents d
WHERE c.doc_code = d.doc_code
  AND c.version  = d.version;

-- 3. Fallback for orphan chunks that do not match (doc_code, version)
UPDATE policy_chunks c
SET
    status     = CASE
        WHEN lower(btrim(COALESCE(c.status, ''))) IN ('scheduled', 'active', 'archived')
            THEN lower(btrim(c.status))
        ELSE 'active'
    END,
    start_time = COALESCE(c.start_time, NOW()),
    end_time   = CASE
        WHEN lower(btrim(COALESCE(c.status, ''))) = 'scheduled'
            THEN NULL
        WHEN lower(btrim(COALESCE(c.status, ''))) = 'archived'
            THEN GREATEST(COALESCE(c.start_time, NOW()), COALESCE(c.end_time, NOW()))
        WHEN c.end_time IS NOT NULL
            THEN GREATEST(COALESCE(c.start_time, NOW()), c.end_time)
        ELSE NULL
    END
WHERE NOT EXISTS (
    SELECT 1
    FROM policy_documents d
    WHERE d.doc_code = c.doc_code
      AND d.version  = c.version
);
