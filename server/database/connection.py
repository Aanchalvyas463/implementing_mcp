
import sqlite3
from pathlib import Path

# Location of our SQLite database
DB_PATH = Path(__file__).resolve().parent / "spa.db"

def get_connection():
    """Create and return a database connection."""

    conn = sqlite3.connect(DB_PATH)

    # Return database rows as dictionary-like objects
    conn.row_factory = sqlite3.Row

    return conn


def initialize_database():
    """Create customer table and insert initial data."""

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)

        conn.execute("""
            INSERT OR IGNORE INTO customers (id, name, email)
            VALUES 
                (1, 'Rahul Sharma', 'rahul@example.com'),
                (2, 'Priya Verma', 'priya@example.com')
            """)