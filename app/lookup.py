"""Look up bookings for a client by email address."""

import yaml

from . import db


def find_bookings_by_email(email):
    return db.get_db().execute("SELECT * FROM bookings WHERE email = ?", (email,)).fetchall()


def load_lookup_rules(path):
    with open(path, encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}
