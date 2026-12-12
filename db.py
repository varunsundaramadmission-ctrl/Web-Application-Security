import sqlite3
from flask import current_app, g
from werkzeug.security import generate_password_hash


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def init_db(app):
    with app.app_context():
        db = get_db()
        db.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user'
        )""")
        existing = db.execute("SELECT id FROM users WHERE username = ?", ("student",)).fetchone()
        if not existing:
            db.execute(
                "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
                ("student", generate_password_hash("LearnSecure123!"), "user"),
            )
        db.commit()


def close_db(_error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()
