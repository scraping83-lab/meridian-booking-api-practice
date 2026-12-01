import pytest

from app import create_app


@pytest.fixture()
def app(tmp_path):
    app = create_app({"DATABASE": str(tmp_path / "test.db")})
    app.config["TESTING"] = True
    return app


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def booking_payload():
    return {
        "client_name": "Dana Price",
        "email": "dana@example.com",
        "date": "2026-12-14",
        "service": "interview-strategy",
    }
