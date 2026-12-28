import sqlite3
from pathlib import Path


DEFAULT_DB = Path(__file__).parent / "database" / "maintenance.db"


def create_table(db_path=DEFAULT_DB):
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS maintenance_complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )


def insert_complaint(result, db_path=DEFAULT_DB):
    create_table(db_path)
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO maintenance_complaints
                (complaint, category, priority, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                result.complaint,
                result.category,
                result.priority,
                result.created_at,
            ),
        )
        return cursor.lastrowid


def list_complaints(db_path=DEFAULT_DB):
    create_table(db_path)
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM maintenance_complaints ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]
