-- 1. Chuẩn hóa dữ liệu hiện có trên policy_documents
UPDATE policy_documents
SET
    status     = COALESCE(NULLIF(btrim(status), ''), 'active'),
    start_time = COALESCE(start_time, updated_at, NOW()),
    end_time   = CASE
        WHEN COALESCE(NULLIF(btrim(status), ''), 'active') = 'archived'
            THEN COALESCE(end_time, updated_at, NOW())
        ELSE NULL
    END;

-- 2. Đồng bộ lifecycle sang policy_chunks theo (doc_code, version)
UPDATE policy_chunks c
SET
    status     = COALESCE(d.status, 'active'),
    start_time = COALESCE(d.start_time, c.start_time, NOW()),
    end_time   = CASE
        WHEN COALESCE(d.status, 'active') = 'archived'
            THEN COALESCE(d.end_time, c.end_time, NOW())
        ELSE NULL
    END
FROM policy_documents d
WHERE c.doc_code = d.doc_code
  AND c.version  = d.version;

-- 3. Fallback nếu có chunk mồ côi không khớp row nào trong policy_documents
UPDATE policy_chunks c
SET
    status     = COALESCE(NULLIF(btrim(c.status), ''), 'active'),
    start_time = COALESCE(c.start_time, NOW()),
    end_time   = CASE
        WHEN COALESCE(NULLIF(btrim(c.status), ''), 'active') = 'archived'
            THEN COALESCE(c.end_time, NOW())
        ELSE NULL
    END
WHERE NOT EXISTS (
    SELECT 1
    FROM policy_documents d
    WHERE d.doc_code = c.doc_code
      AND d.version  = c.version
);
