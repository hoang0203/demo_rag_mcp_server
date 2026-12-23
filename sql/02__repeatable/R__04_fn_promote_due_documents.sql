CREATE OR REPLACE FUNCTION fn_promote_due_documents(
    p_as_of TIMESTAMPTZ DEFAULT NOW()
)
RETURNS TABLE (
    doc_code         TEXT,
    archived_version TEXT,
    promoted_version TEXT,
    cutover_at       TIMESTAMPTZ
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    WITH due AS (
        SELECT
            d.doc_code,
            d.version,
            d.start_time AS next_start_time
        FROM policy_documents d
        WHERE d.status = 'scheduled'
          AND d.start_time <= p_as_of
        ORDER BY d.doc_code, d.start_time DESC
        FOR UPDATE SKIP LOCKED
    ),
    due_pick AS (
        SELECT DISTINCT ON (due.doc_code)
            due.doc_code,
            due.version AS new_version,
            due.next_start_time
        FROM due
        ORDER BY due.doc_code, due.next_start_time DESC
    ),
    archived_docs AS (
        UPDATE policy_documents d
        SET status     = 'archived',
            end_time   = GREATEST(d.start_time, COALESCE(d.end_time, dp.next_start_time)),
            updated_at = NOW()
        FROM due_pick dp
        WHERE d.doc_code = dp.doc_code
          AND d.status   = 'active'
        RETURNING d.doc_code, d.version AS old_version, d.end_time
    ),
    archived_chunks AS (
        UPDATE policy_chunks c
        SET status   = 'archived',
            end_time = GREATEST(c.start_time, COALESCE(c.end_time, ad.end_time))
        FROM archived_docs ad
        WHERE c.doc_code = ad.doc_code
          AND c.version  = ad.old_version
          AND c.status   = 'active'
    ),
    promoted_docs AS (
        UPDATE policy_documents d
        SET status     = 'active',
            end_time   = NULL,
            updated_at = NOW()
        FROM due_pick dp
        WHERE d.doc_code = dp.doc_code
          AND d.version  = dp.new_version
        RETURNING d.doc_code, d.version AS new_version, d.start_time
    ),
    promoted_chunks AS (
        UPDATE policy_chunks c
        SET status     = 'active',
            start_time = pd.start_time,
            end_time   = NULL
        FROM promoted_docs pd
        WHERE c.doc_code = pd.doc_code
          AND c.version  = pd.new_version
    )
    SELECT
        pd.doc_code,
        ad.old_version AS archived_version,
        pd.new_version AS promoted_version,
        pd.start_time  AS cutover_at
    FROM promoted_docs pd
    LEFT JOIN archived_docs ad
      ON ad.doc_code = pd.doc_code;
END;
$$;
