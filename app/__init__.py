"""Meridian Booking API: a small Flask service for the coaching practice's appointments."""

from flask import Flask

from .db import init_db
from .routes import register_lookup_routes, register_routes


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = (test_config or {}).get("DATABASE", "bookings.db")
    init_db(app)
    register_routes(app)
    register_lookup_routes(app)
    return app
