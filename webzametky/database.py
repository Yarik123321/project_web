import sqlite3

conn = sqlite3.connect("notes.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT
)
""")
conn.commit()


def add_note(text):
    cursor.execute("INSERT INTO notes (text) VALUES (?)", (text,))
    conn.commit()


def get_notes():
    cursor.execute("SELECT * FROM notes")
    return cursor.fetchall()
