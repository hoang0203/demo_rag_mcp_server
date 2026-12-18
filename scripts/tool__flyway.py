from __future__ import annotations

import hashlib
import os
import re
import time
from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path

import psycopg


class PgFlyway:
    def __init__(
        self,
        host: str | None = None,
        port: int | str | None = None,
        database: str | None = None,
        username: str | None = None,
        password: str | None = None,
        history_table: str = "pyflyway_schema_history",
    ) -> None:
        self.host = (host or os.getenv("PG_HOST") or "localhost").strip()
        self.port = int(port or os.getenv("PG_PORT") or "5432")
        self.database = (database or os.getenv("PG_DATABASE") or "rag_db").strip()
        self.username = (
            username
            or os.getenv("FLYWAY_USERNAME")
            or os.getenv("INGESTION_USERNAME")
            or ""
        ).strip()
        self.password = (
            password
            or os.getenv("FLYWAY_PASSWORD")
            or os.getenv("INGESTION_PASSWORD")
            or ""
        ).strip()

        if not self.username or not self.password:
            raise ValueError(
                "Missing database credentials: set username/password arguments or "
                "FLYWAY_USERNAME/FLYWAY_PASSWORD in environment variables."
            )

        self.history_table = history_table
        self.conn = psycopg.connect(
            host=self.host,
            port=self.port,
            dbname=self.database,
            user=self.username,
            password=self.password,
            autocommit=False,
        )
        self._ensure_history_table()

    def __enter__(self) -> PgFlyway:
        return self

    def __exit__(self, exc_type: object, exc_val: object, exc_tb: object) -> None:
        self.close()

    @contextmanager
    def _cursor(self) -> Generator[psycopg.Cursor, None, None]:
        with self.conn.cursor() as cur:
            yield cur

    def _ensure_history_table(self) -> None:
        """Create the schema history table if it does not already exist."""
        sql = f"""
        CREATE TABLE IF NOT EXISTS {self.history_table} (
            installed_rank    BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            version           VARCHAR(50),
            description       VARCHAR(200),
            script            VARCHAR(1000) NOT NULL UNIQUE,
            checksum          VARCHAR(32) NOT NULL,
            installed_on      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
            execution_time_ms INT NOT NULL,
            success           BOOLEAN NOT NULL
        );
        """
        with self._cursor() as cur:
            cur.execute(sql)
        self.conn.commit()

    def _calculate_checksum(self, file_path: Path) -> str:
        """Compute MD5 checksum of a SQL file to detect modifications."""
        return hashlib.md5(file_path.read_bytes()).hexdigest()

    def _get_applied_migrations(self) -> dict[str, str]:
        """Return a mapping of {script_name: checksum} for successful migrations."""
        with self._cursor() as cur:
            cur.execute(
                f"SELECT script, checksum FROM {self.history_table} WHERE success = TRUE"
            )
            return {row[0]: row[1] for row in cur.fetchall()}

    def _split_sql_batches(self, content: str) -> list[str]:
        """Split batches on standalone GO lines while keeping DO $$ ... $$ blocks intact."""
        raw_batches = re.split(
            r"^\s*GO\s*$", content, flags=re.MULTILINE | re.IGNORECASE
        )
        return [batch.strip() for batch in raw_batches if batch.strip()]

    def _execute_and_log(
        self,
        file_path: Path,
        file_name: str,
        checksum: str,
        version: str | None,
        description: str,
        action: str = "INSERT",
    ) -> None:
        if action == "INSERT":
            print(f"  -> Applying: {file_name}...")

        start_time = time.perf_counter()
        try:
            content = file_path.read_text(encoding="utf-8")
            batches = self._split_sql_batches(content)

            with self._cursor() as cur:
                for batch in batches:
                    cur.execute(batch)

                exec_time_ms = int((time.perf_counter() - start_time) * 1000)

                if action == "INSERT":
                    cur.execute(
                        f"""
                        INSERT INTO {self.history_table}
                            (version, description, script, checksum, execution_time_ms, success)
                        VALUES (%s, %s, %s, %s, %s, TRUE)
                        """,
                        (version, description, file_name, checksum, exec_time_ms),
                    )
                elif action == "UPDATE":
                    cur.execute(
                        f"""
                        UPDATE {self.history_table}
                        SET checksum = %s,
                            execution_time_ms = %s,
                            installed_on = NOW()
                        WHERE script = %s
                        """,
                        (checksum, exec_time_ms, file_name),
                    )

            self.conn.commit()
        except psycopg.Error as exc:
            self.conn.rollback()
            raise RuntimeError(f"SQL error in {file_name}:\n{exc}") from exc

    def migrate(self, folder_paths: list[str | Path]) -> None:
        """Execute Versioned ('V') and Repeatable ('R') SQL migration scripts."""
        applied_migrations = self._get_applied_migrations()
        versioned_scripts: list[tuple[tuple[int, ...], Path, str, str, str]] = []
        repeatable_scripts: list[tuple[Path, str, str]] = []

        for folder in folder_paths:
            folder_path = Path(folder)
            if not folder_path.exists() or not folder_path.is_dir():
                continue

            for entry in sorted(folder_path.iterdir(), key=lambda p: p.name):
                if not entry.is_file() or entry.suffix.lower() != ".sql":
                    continue

                file_name = entry.name
                v_match = re.match(r"^V([\d\.]+)__(.+)\.sql$", file_name)
                r_match = re.match(r"^R__(.+)\.sql$", file_name)

                if v_match:
                    version = v_match.group(1)
                    description = v_match.group(2).replace("_", " ")
                    version_tuple = tuple(int(part) for part in version.split("."))
                    versioned_scripts.append(
                        (version_tuple, entry, file_name, version, description)
                    )
                elif r_match:
                    description = r_match.group(1).replace("_", " ")
                    repeatable_scripts.append((entry, file_name, description))

        versioned_scripts.sort(key=lambda item: item[0])
        repeatable_scripts.sort(key=lambda item: item[1])

        # 1. Versioned migrations (V...)
        for _, file_path, file_name, version, description in versioned_scripts:
            current_checksum = self._calculate_checksum(file_path)

            if file_name in applied_migrations:
                if applied_migrations[file_name] != current_checksum:
                    raise RuntimeError(
                        f"CHECKSUM_ERROR: Versioned file '{file_name}' was modified after execution. "
                        "Create a new versioned script (V...) instead of editing an applied one."
                    )
                continue

            self._execute_and_log(
                file_path=file_path,
                file_name=file_name,
                checksum=current_checksum,
                version=version,
                description=description,
                action="INSERT",
            )

        # 2. Repeatable migrations (R...)
        for file_path, file_name, description in repeatable_scripts:
            current_checksum = self._calculate_checksum(file_path)

            if file_name in applied_migrations:
                if applied_migrations[file_name] == current_checksum:
                    continue
                print(f"  -> Repeatable script changed. Re-applying: {file_name}...")
                self._execute_and_log(
                    file_path=file_path,
                    file_name=file_name,
                    checksum=current_checksum,
                    version=None,
                    description=description,
                    action="UPDATE",
                )
            else:
                self._execute_and_log(
                    file_path=file_path,
                    file_name=file_name,
                    checksum=current_checksum,
                    version=None,
                    description=description,
                    action="INSERT",
                )

    def clean(self) -> None:
        """Drop user-created views, tables (except history), functions, and procedures in public."""
        print("  -> Cleaning database objects in schema 'public'...")
        clean_sql = """
        DO $$
        DECLARE
            obj RECORD;
        BEGIN
            FOR obj IN
                SELECT table_schema, table_name
                FROM information_schema.views
                WHERE table_schema = 'public'
            LOOP
                EXECUTE format('DROP VIEW IF EXISTS %I.%I CASCADE', obj.table_schema, obj.table_name);
            END LOOP;

            FOR obj IN
                SELECT tablename
                FROM pg_tables
                WHERE schemaname = 'public'
                  AND tablename <> %L
            LOOP
                EXECUTE format('DROP TABLE IF EXISTS public.%I CASCADE', obj.tablename);
            END LOOP;

            FOR obj IN
                SELECT
                    p.proname,
                    pg_get_function_identity_arguments(p.oid) AS args,
                    p.prokind
                FROM pg_proc p
                JOIN pg_namespace n ON n.oid = p.pronamespace
                WHERE n.nspname = 'public'
            LOOP
                IF obj.prokind = 'p' THEN
                    EXECUTE format('DROP PROCEDURE IF EXISTS public.%I(%s) CASCADE', obj.proname, obj.args);
                ELSE
                    EXECUTE format('DROP FUNCTION IF EXISTS public.%I(%s) CASCADE', obj.proname, obj.args);
                END IF;
            END LOOP;
        END
        $$;
        """
        try:
            with self._cursor() as cur:
                cur.execute(clean_sql, (self.history_table,))
            self.conn.commit()
            print("  -> Clean completed.")
        except psycopg.Error as exc:
            self.conn.rollback()
            raise RuntimeError(f"Error while cleaning DB:\n{exc}") from exc

    def close(self) -> None:
        if self.conn and not self.conn.closed:
            self.conn.close()
