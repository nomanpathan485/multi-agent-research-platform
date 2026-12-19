
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("research.db")


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS research (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                report TEXT NOT NULL,
                critic_report TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                is_saved INTEGER DEFAULT 0
            )
        """)


def save_research(topic, report, critic_report):
    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO research (topic, report, critic_report)
            VALUES (?, ?, ?)
        """, (topic, report, critic_report))
        return cursor.lastrowid


def get_all_research():
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT * FROM research ORDER BY created_at DESC
        """).fetchall()
        return [dict(row) for row in rows]


def get_saved_research():
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT * FROM research
            WHERE is_saved = 1
            ORDER BY created_at DESC
        """).fetchall()
        return [dict(row) for row in rows]


def toggle_saved(research_id):
    with get_connection() as connection:
        connection.execute("""
            UPDATE research
            SET is_saved = CASE WHEN is_saved = 1 THEN 0 ELSE 1 END
            WHERE id = ?
        """, (research_id,))
