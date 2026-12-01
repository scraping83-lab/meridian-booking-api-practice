"""Load service settings from a YAML file."""

from pathlib import Path

import yaml

DEFAULTS = {
    "reminder_from": "hello@meridiancoaching.example",
    "reminder_hour": 9,
    "timezone": "America/Chicago",
}


def load_settings(path):
    stream = Path(path).read_text(encoding="utf-8")
    data = yaml.safe_load(stream) or {}
    settings = dict(DEFAULTS)
    settings.update(data)
    return settings
