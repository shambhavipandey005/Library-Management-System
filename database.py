import sqlite3

def create_connection():
    conn = sqlite3.connect("books.db")
    return conn

def create_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            title TEXT,
            author TEXT,
            year INTEGER,
            isbn TEXT
        )
    """)
    conn.commit()
    conn.close()
