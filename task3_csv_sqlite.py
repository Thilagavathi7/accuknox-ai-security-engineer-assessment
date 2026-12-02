
import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

CSV_FILE = BASE_DIR / "data" / "users.csv"
DB_FILE = BASE_DIR / "database" / "users.db"


def import_users():

    DB_FILE.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            name = row["name"].strip()
            email = row["email"].strip()

            cursor.execute("""
                INSERT OR IGNORE INTO users (name, email)
                VALUES (?, ?)
            """, (name, email))

    connection.commit()

    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    print("Users imported successfully!")
    print("\nRecords in SQLite database:")

    for user in users:
        print(user)

    print("\nTotal users:", len(users))

    connection.close()


if __name__ == "__main__":
    import_users()
