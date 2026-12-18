CREATE TABLE IF NOT EXISTS policy_chunks (
    chunk_id      BIGSERIAL    PRIMARY KEY,
    doc_code      VARCHAR(64)  NOT NULL,
    doc_title     TEXT         NOT NULL,
    version       VARCHAR(32)  NOT NULL DEFAULT 'v1.0',
    section_path  TEXT         NOT NULL DEFAULT '',
    chunk_index   INT          NOT NULL DEFAULT 0,
    content       TEXT         NOT NULL,
    content_hash  CHAR(64)     NOT NULL,
    embedding     vector(768)  NOT NULL,

    content_tsv   tsvector GENERATED ALWAYS AS (
        setweight(to_tsvector('simple', COALESCE(section_path, '')), 'A') ||
        setweight(to_tsvector('simple', COALESCE(content, '')), 'B')
    ) STORED,

    CONSTRAINT uq_demo_chunk_doc_ver_hash UNIQUE (doc_code, version, content_hash)
);