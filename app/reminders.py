"""Build and send appointment reminders. Sending calls the practice's mail tool."""

import subprocess

REMINDER_TEMPLATE = "Hi {client_name}, this is a reminder for your {service} session on {date} at {hour}:00."


def render_reminder(booking, settings):
    return REMINDER_TEMPLATE.format(
        client_name=booking["client_name"],
        service=booking["service"],
        date=booking["date"],
        hour=settings["reminder_hour"],
    )


def send_reminder(booking, settings):
    message = render_reminder(booking, settings)
    command = [
        "meridian-mail",
        "send",
        "--to",
        booking["email"],
        "--from",
        settings["reminder_from"],
        "--body",
        message,
    ]
    result = subprocess.run(command, check=False, capture_output=True, text=True)
    return result.returncode == 0
