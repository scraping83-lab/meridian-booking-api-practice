from sqlite3 import IntegrityError

from flask import jsonify, request

from . import db

SERVICES = {"career-transition", "interview-strategy", "leadership", "executive-presence"}


def validate(data):
    errors = {}
    if not str(data.get("client_name", "")).strip():
        errors["client_name"] = "Client name is required."
    email = str(data.get("email", "")).strip()
    if "@" not in email or "." not in email.split("@")[-1]:
        errors["email"] = "A valid email is required."
    date = str(data.get("date", ""))
    if len(date) != 10 or date.count("-") != 2:
        errors["date"] = "Date must be YYYY-MM-DD."
    if data.get("service") not in SERVICES:
        errors["service"] = "Service must be one of: " + ", ".join(sorted(SERVICES))
    return errors


def register_routes(app):
    @app.get("/healthz")
    def healthz():
        return jsonify(status="ok")

    @app.get("/bookings")
    def list_all():
        return jsonify([dict(row) for row in db.list_bookings()])

    @app.post("/bookings")
    def create():
        data = request.get_json(silent=True) or {}
        errors = validate(data)
        if errors:
            return jsonify(errors=errors), 400
        try:
            booking = db.create_booking(
                data["client_name"].strip(),
                data["email"].strip().lower(),
                data["date"],
                data["service"],
            )
        except IntegrityError:
            return jsonify(errors={"email": "A booking already exists for this client on that date."}), 409
        return jsonify(dict(booking)), 201

    @app.get("/bookings/<int:booking_id>")
    def detail(booking_id):
        booking = db.get_booking(booking_id)
        if booking is None:
            return jsonify(error="not found"), 404
        return jsonify(dict(booking))


def register_lookup_routes(app):
    from .lookup import find_bookings_by_email

    @app.get("/bookings/lookup")
    def lookup():
        email = request.args.get("email", "")
        return jsonify([dict(row) for row in find_bookings_by_email(email)])
