DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1
        FROM pg_extension
        WHERE extname = 'vector'
    ) THEN
        CREATE SCHEMA IF NOT EXISTS public;
        CREATE EXTENSION vector SCHEMA public;
    END IF;
END
$$;