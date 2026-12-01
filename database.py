import sqlite3

def get_connection():
    conn = sqlite3.connect("todo.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL
    )
    """)

    cursor.execute("PRAGMA table_info(tasks)")

    columns = [row["name"] for row in cursor.fetchall()]

    if "completed" not in columns:
        cursor.execute("""
            ALTER TABLE tasks
            ADD COLUMN completed INTEGER NOT NULL DEFAULT 0
        """)

    conn.commit()
    conn.close()