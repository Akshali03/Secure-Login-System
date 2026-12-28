
import sqlite3
from pathlib import Path
from contextlib import closing


# Database file location
BASE_DIR = Path(__file__).resolve().parent
INSTANCE_DIR = BASE_DIR / "instance"
DATABASE_PATH = INSTANCE_DIR / "users.db"


# Connect to database
def get_connection():

    INSTANCE_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    return connection


# Create users table
def create_table():

    with closing(get_connection()) as connection:

        with connection:

            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    full_name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    created_at TEXT NOT NULL
                        DEFAULT CURRENT_TIMESTAMP
                )
                """
            )


# Find user by email
def get_user_by_email(email):

    with closing(get_connection()) as connection:

        user = connection.execute(
            """
            SELECT * FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

        return user


# Insert new user
def create_user(full_name, email, password_hash):

    with closing(get_connection()) as connection:

        with connection:

            connection.execute(
                """
                INSERT INTO users (
                    full_name,
                    email,
                    password_hash
                )
                VALUES (?, ?, ?)
                """,
                (full_name, email, password_hash)
            )


if __name__ == "__main__":

    create_table()

    print("Database and users table created successfully!")