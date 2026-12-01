import subprocess

from app import reminders
from app.config import load_settings


def test_healthz(client):
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_create_booking_returns_201(client, booking_payload):
    response = client.post("/bookings", json=booking_payload)
    assert response.status_code == 201
    body = response.get_json()
    assert body["id"] == 1
    assert body["service"] == "interview-strategy"


def test_create_booking_normalizes_the_email(client, booking_payload):
    booking_payload["email"] = "Dana@Example.COM"
    response = client.post("/bookings", json=booking_payload)
    assert response.get_json()["email"] == "dana@example.com"


def test_missing_client_name_is_rejected(client, booking_payload):
    booking_payload.pop("client_name")
    response = client.post("/bookings", json=booking_payload)
    assert response.status_code == 400
    assert "client_name" in response.get_json()["errors"]


def test_invalid_email_is_rejected(client, booking_payload):
    booking_payload["email"] = "dana@nowhere"
    response = client.post("/bookings", json=booking_payload)
    assert response.status_code == 400
    assert "email" in response.get_json()["errors"]


def test_invalid_date_is_rejected(client, booking_payload):
    booking_payload["date"] = "tomorrow"
    response = client.post("/bookings", json=booking_payload)
    assert response.status_code == 400
    assert "date" in response.get_json()["errors"]


def test_unknown_service_is_rejected(client, booking_payload):
    booking_payload["service"] = "resume-teardown"
    response = client.post("/bookings", json=booking_payload)
    assert response.status_code == 400
    assert "service" in response.get_json()["errors"]


def test_second_booking_for_the_same_client_and_day_conflicts(client, booking_payload):
    assert client.post("/bookings", json=booking_payload).status_code == 201
    response = client.post("/bookings", json=booking_payload)
    assert response.status_code == 409


def test_list_bookings_returns_created_bookings(client, booking_payload):
    client.post("/bookings", json=booking_payload)
    response = client.get("/bookings")
    assert response.status_code == 200
    assert len(response.get_json()) == 1
    assert response.get_json()[0]["client_name"] == "Dana Price"


def test_unknown_booking_is_404(client):
    assert client.get("/bookings/999").status_code == 404


def test_load_settings_merges_file_over_defaults(tmp_path):
    settings_file = tmp_path / "settings.yaml"
    settings_file.write_text("reminder_hour: 8\n", encoding="utf-8")
    settings = load_settings(settings_file)
    assert settings["reminder_hour"] == 8
    assert settings["timezone"] == "America/Chicago"


def test_reminder_command_is_passed_as_an_argument_list(monkeypatch, booking_payload):
    captured = {}

    def fake_run(command, **kwargs):
        captured["command"] = command
        return subprocess.CompletedProcess(command, 0, stdout="", stderr="")

    monkeypatch.setattr(reminders.subprocess, "run", fake_run)
    settings = load_settings("app/settings.example.yaml")
    assert reminders.send_reminder(booking_payload, settings)
    command = captured["command"]
    assert isinstance(command, list)
    assert command[:2] == ["meridian-mail", "send"]
    assert "--to" in command and "dana@example.com" in command


def test_reminder_message_mentions_the_date_and_service(booking_payload):
    settings = load_settings("app/settings.example.yaml")
    message = reminders.render_reminder(booking_payload, settings)
    assert "2026-12-14" in message
    assert "interview-strategy" in message
    assert "at 9:00" in message
