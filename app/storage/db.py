import sqlite3

conn = sqlite3.connect("bookmarks.db")
cursor = conn.cursor()

def init_db():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookmarks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            summary TEXT,
            description TEXT
        )
    """)
    conn.commit()

def save_bookmark(lib):
    cursor.execute("""
        INSERT OR IGNORE INTO bookmarks (name, summary, description)
        VALUES (?, ?, ?)
    """, (lib["name"], lib["summary"], lib["description"]))
    conn.commit()

def get_bookmarks():
    cursor.execute("SELECT name, summary FROM bookmarks")
    return cursor.fetchall()
