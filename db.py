"""All database operations of the application."""
import sqlite3
from pathlib import Path

from flask import g

DATABASE = Path(__file__).resolve().parent / "database.db"


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_app(app):
    app.teardown_appcontext(close_db)


def create_user(username, password_hash):
    """Insert a new user. Return False if the username is already taken."""
    db = get_db()
    try:
        with db:
            db.execute(
                "INSERT INTO User (username, password) VALUES (?, ?)",
                (username, password_hash),
            )
    except sqlite3.IntegrityError:
        return False
    return True


def get_user_by_username(username):
    """Return the user's row, or None if there is no such user."""
    return get_db().execute(
        "SELECT id, username, password FROM User WHERE username = ?",
        (username,),
    ).fetchone()


def get_user_by_id(user_id):
    """Return the user's row, or None if there is no such user."""
    return get_db().execute(
        "SELECT id, username FROM User WHERE id = ?",
        (user_id,),
    ).fetchone()


def count_messages(user_id):
    return get_db().execute(
        "SELECT COUNT(*) FROM Message WHERE user_id = ?",
        (user_id,),
    ).fetchone()[0]


def create_message(text, user_id):
    db = get_db()
    with db:
        db.execute(
          # Fix for vulnerability 3 (injection)
          # "INSERT INTO Message (text, user_id) VALUES (?, ?)",
          # (text, user_id),
            f"INSERT INTO Message (text, user_id) VALUES ('{text}', {user_id})"
        )


def get_messages():
    """Return all messages with their poster's username, newest first."""
    # Message has no id column; SQLite's built-in rowid follows posting order.
    return get_db().execute(
        "SELECT User.username, Message.text FROM Message "
        "JOIN User ON User.id = Message.user_id "
        "ORDER BY Message.rowid DESC"
    ).fetchall()
