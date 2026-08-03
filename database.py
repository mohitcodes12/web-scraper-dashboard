"""
database.py
------------
This file is our "filing cabinet." It knows how to:
1. Create a small database file on your computer (books.db)
2. Save new books into it (without saving the same book twice)
3. Read all the books back out when the dashboard needs them
"""

import sqlite3
import pandas as pd

DB_NAME = "books.db"


def init_db():
    """Create the database and the 'books' table if they don't exist yet."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            price REAL,
            rating INTEGER,
            category TEXT,
            availability TEXT,
            scraped_at TEXT,
            UNIQUE(title, category)
        )
    """)
    conn.commit()
    conn.close()


def save_books(books_list):
    """
    Save a list of book dictionaries into the database.
    If a book with the same title+category already exists, skip it
    (this is what "avoiding duplicates" means).
    """
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    new_count = 0
    for book in books_list:
        try:
            cursor.execute("""
                INSERT INTO books (title, price, rating, category, availability, scraped_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                book["title"],
                book["price"],
                book["rating"],
                book["category"],
                book["availability"],
                book["scraped_at"],
            ))
            new_count += 1
        except sqlite3.IntegrityError:
            # This book already exists (duplicate) - just skip it quietly
            pass

    conn.commit()
    conn.close()
    return new_count


def load_books_as_dataframe():
    """Read every row from the database and hand it back as a Pandas table."""
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM books", conn)
    conn.close()
    return df
