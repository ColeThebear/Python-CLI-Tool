# Stores users in SQLite. Passwords are only ever saved as salted hashes.

import sqlite3
from contextlib import closing

from werkzeug.security import check_password_hash, generate_password_hash

# Checked when a username doesn't exist, so that response time doesn't reveal it
_DUMMY_HASH = generate_password_hash("unused")


def init_db(path):
    with closing(sqlite3.connect(path)) as conn, conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password_hash TEXT NOT NULL)"
        )


def create_user(path, username, password):
    """Save a new user. Returns False if the username is taken."""
    try:
        with closing(sqlite3.connect(path)) as conn, conn:
            conn.execute(
                "INSERT INTO users VALUES (?, ?)", (username, generate_password_hash(password))
            )
    except sqlite3.IntegrityError:
        return False
    return True


def verify_user(path, username, password):
    """Return True if the username exists and the password matches."""
    with closing(sqlite3.connect(path)) as conn:
        row = conn.execute(
            "SELECT password_hash FROM users WHERE username = ?", (username,)
        ).fetchone()
    matches = check_password_hash(row[0] if row else _DUMMY_HASH, password)
    return row is not None and matches
