# Meridian Booking API

A small Flask service that stores the coaching practice's appointments in SQLite.

## Run the tests

```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest -v
```

## Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/healthz` | liveness check |
| GET | `/bookings` | list bookings |
| POST | `/bookings` | create a booking (`client_name`, `email`, `date`, `service`) |
| GET | `/bookings/<id>` | one booking |

Settings live in a YAML file; see `app/settings.example.yaml`.
