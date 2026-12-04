
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "social_buzz.db"


def create_user(full_name, email, hashed_password, account_type):
    connection = sqlite3.connect(DB_PATH)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO users
            (full_name, email, password, account_type)
            VALUES (?, ?, ?, ?)
        """, (full_name, email, hashed_password, account_type))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


def initialize_database():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            account_type TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()
