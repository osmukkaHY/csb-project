"""Create the tables and insert the initial data.

Usage (from the project root): uv run python sql/migrate.py
"""
import sqlite3
import sys
from pathlib import Path

SQL_DIR = Path(__file__).resolve().parent
DATABASE = SQL_DIR.parent / "database.db"


def migrate():
    schema = (SQL_DIR / "schema.sql").read_text(encoding="utf-8")
    seed = (SQL_DIR / "seed.sql").read_text(encoding="utf-8")

    connection = sqlite3.connect(DATABASE)
    try:
        connection.execute("PRAGMA foreign_keys = ON")
        # One transaction: either everything is applied or nothing is.
        connection.executescript(f"BEGIN;\n{schema}\n{seed}\nCOMMIT;")
    except sqlite3.Error as error:
        connection.rollback()
        sys.exit(f"Migration failed: {error}")
    finally:
        connection.close()

    print(f"Database initialized: {DATABASE}")


if __name__ == "__main__":
    migrate()
