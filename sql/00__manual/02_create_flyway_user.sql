DO $$
DECLARE
    v_owner_pass    TEXT := '<<FLYWAY_PASSWORD>>';
    v_current_owner TEXT;
BEGIN
    -- 1. Create or update role <<FLYWAY_USERNAME>>
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = '<<FLYWAY_USERNAME>>') THEN
        EXECUTE format(
            'CREATE ROLE <<FLYWAY_USERNAME>> LOGIN PASSWORD %L NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION',
            v_owner_pass
        );
    ELSE
        EXECUTE format('ALTER ROLE <<FLYWAY_USERNAME>> WITH LOGIN PASSWORD %L', v_owner_pass);
    END IF;

    -- 2. Change the owner of rag_db only if it is not currently <<FLYWAY_USERNAME>>
    SELECT r.rolname
    INTO v_current_owner
    FROM pg_database d
    JOIN pg_roles r ON r.oid = d.datdba
    WHERE d.datname = 'rag_db';

    IF v_current_owner IS NULL THEN
        RAISE EXCEPTION 'Database rag_db does not exist.';
    ELSIF v_current_owner <> '<<FLYWAY_USERNAME>>' THEN
        EXECUTE 'ALTER DATABASE rag_db OWNER TO <<FLYWAY_USERNAME>>';
    END IF;
END
$$;