import sqlite3

from flask import current_app, g

SCHEMA = """
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    client_name TEXT NOT NULL,
    email TEXT NOT NULL,
    date TEXT NOT NULL,
    service TEXT NOT NULL,
    UNIQUE (email, date)
);
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(_exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(app):
    app.teardown_appcontext(close_db)
    with app.app_context():
        db = get_db()
        db.executescript(SCHEMA)
        db.commit()


def list_bookings():
    return get_db().execute("SELECT * FROM bookings ORDER BY date").fetchall()


def get_booking(booking_id):
    return get_db().execute("SELECT * FROM bookings WHERE id = ?", (booking_id,)).fetchone()


def create_booking(client_name, email, date, service):
    db = get_db()
    cursor = db.execute(
        "INSERT INTO bookings (client_name, email, date, service) VALUES (?, ?, ?, ?)",
        (client_name, email, date, service),
    )
    db.commit()
    return get_booking(cursor.lastrowid)
