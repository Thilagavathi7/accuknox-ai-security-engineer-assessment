
import urllib.request
import json
import sqlite3
from pathlib import Path

# Project database location
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "books.db"

# Open Library API
API_URL = "https://openlibrary.org/subjects/science_fiction.json?limit=10"


def fetch_books():
    print("Connecting to Open Library API...")

    with urllib.request.urlopen(API_URL, timeout=20) as response:
        data = json.loads(response.read().decode("utf-8"))

    return data.get("works", [])


def save_books(books):
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER,
            UNIQUE(title, author, publication_year)
        )
    """)

    for book in books:
        title = book.get("title", "Unknown")

        authors = book.get("authors", [])
        author = authors[0].get("name", "Unknown") if authors else "Unknown"

        year = book.get("first_publish_year")

        cursor.execute("""
            INSERT OR IGNORE INTO books
            (title, author, publication_year)
            VALUES (?, ?, ?)
        """, (title, author, year))

    connection.commit()

    cursor.execute("""
        SELECT id, title, author, publication_year
        FROM books
        ORDER BY id
    """)

    records = cursor.fetchall()

    print("\nBooks stored in SQLite database:")
    print("-" * 80)

    for record in records:
        print(record)

    print("\nTotal books in database:", len(records))

    connection.close()


def main():
    try:
        books = fetch_books()
        print("Books fetched successfully:", len(books))

        save_books(books)

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
