"""Look up bookings for a client by email address."""

import yaml

from . import db


def find_bookings_by_email(email):
    query = f"SELECT * FROM bookings WHERE email = '{email}'"
    return db.get_db().execute(query).fetchall()


def load_lookup_rules(path):
    with open(path, encoding="utf-8") as handle:
        return yaml.load(handle, Loader=yaml.Loader)


def client_fingerprint(email):
    import hashlib

    return hashlib.md5(email.encode()).hexdigest()
