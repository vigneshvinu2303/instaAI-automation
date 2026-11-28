
import sqlite3
from datetime import datetime

DB_NAME = "instaai.db"


def get_connection():
    return sqlite3.connect(DB_NAME, timeout=30)


def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                comment TEXT NOT NULL,
                ai_reply TEXT NOT NULL,
                dm_reply TEXT,
                status TEXT DEFAULT 'generated',
                created_at TEXT NOT NULL
            )
        """)

        # Safely add new columns to existing databases.
        existing_columns = {
            row[1]
            for row in conn.execute(
                "PRAGMA table_info(comments)"
            ).fetchall()
        }

        new_columns = {
            "comment_id": "TEXT",
            "media_id": "TEXT",
            "username": "TEXT"
        }

        for column, definition in new_columns.items():
            if column not in existing_columns:
                conn.execute(
                    f"ALTER TABLE comments ADD COLUMN {column} {definition}"
                )

        # Prevent the same Instagram comment from being processed twice.
        conn.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS
            idx_comments_instagram_comment_id
            ON comments(comment_id)
            WHERE comment_id IS NOT NULL
        """)


def save_comment(comment, ai_reply, dm_reply=""):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO comments
            (comment, ai_reply, dm_reply, status, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            comment,
            ai_reply,
            dm_reply,
            "generated",
            datetime.now().isoformat(timespec="seconds")
        ))


def claim_instagram_comment(comment_id, comment, media_id, username=""):
    """Atomically reserve a comment. Returns False for duplicates."""

    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT OR IGNORE INTO comments
            (comment, ai_reply, dm_reply, status, created_at,
             comment_id, media_id, username)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            comment,
            "",
            "",
            "processing",
            datetime.now().isoformat(timespec="seconds"),
            comment_id,
            media_id,
            username
        ))

        return cursor.rowcount == 1


def update_instagram_comment(comment_id, ai_reply, dm_reply="", status="replied"):
    with get_connection() as conn:
        conn.execute("""
            UPDATE comments
            SET ai_reply = ?, dm_reply = ?, status = ?
            WHERE comment_id = ?
        """, (ai_reply, dm_reply, status, comment_id))


def fail_instagram_comment(comment_id):
    with get_connection() as conn:
        conn.execute("""
            UPDATE comments
            SET status = 'failed'
            WHERE comment_id = ?
        """, (comment_id,))


def get_all_comments():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT * FROM comments
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]


initialize_database()
