from __future__ import annotations
from pathlib import Path

from dotenv import load_dotenv

from scripts.tool__flyway import PgFlyway

PROJECT_ROOT = Path(__file__).resolve().parent


def main() -> None:
    load_dotenv(dotenv_path=PROJECT_ROOT / ".env", override=False)

    migration_dirs = [
        PROJECT_ROOT / "sql/01__versions",
        PROJECT_ROOT / "sql/02__repeatable",
    ]

    with PgFlyway() as flyway:
        flyway.migrate(migration_dirs)


if __name__ == "__main__":
    main()
