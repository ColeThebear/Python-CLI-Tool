# Stores users in SQLite. Passwords are only ever saved as salted hashes.

import hashlib
import secrets
import sqlite3
import time
from contextlib import closing

from werkzeug.security import check_password_hash, generate_password_hash

# Checked when a username doesn't exist, so that response time doesn't reveal it
_DUMMY_HASH = generate_password_hash("unused")


SESSION_SECONDS = 12 * 60 * 60


def init_db(path):
    with closing(sqlite3.connect(path)) as conn, conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password_hash TEXT NOT NULL)"
        )
        conn.execute(
            "CREATE TABLE IF NOT EXISTS sessions"
            " (token_hash TEXT PRIMARY KEY, username TEXT NOT NULL, expires REAL NOT NULL)"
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


# Logins are recorded here so that logging out also cancels any copy of the cookie.
# Only a hash is stored, so a leaked database doesn't contain usable tokens.
def _hash_token(token):
    return hashlib.sha256(token.encode()).hexdigest()


def create_session(path, username):
    """Record a login and return its secret token."""
    token = secrets.token_urlsafe(32)
    now = time.time()
    with closing(sqlite3.connect(path)) as conn, conn:
        conn.execute("DELETE FROM sessions WHERE expires <= ?", (now,))
        conn.execute(
            "INSERT INTO sessions VALUES (?, ?, ?)",
            (_hash_token(token), username, now + SESSION_SECONDS),
        )
    return token


def get_session_user(path, token):
    """Return the username for a token, or None if it is unknown or expired."""
    with closing(sqlite3.connect(path)) as conn:
        row = conn.execute(
            "SELECT username FROM sessions WHERE token_hash = ? AND expires > ?",
            (_hash_token(token), time.time()),
        ).fetchone()
    return row[0] if row else None


def delete_session(path, token):
    with closing(sqlite3.connect(path)) as conn, conn:
        conn.execute("DELETE FROM sessions WHERE token_hash = ?", (_hash_token(token),))
