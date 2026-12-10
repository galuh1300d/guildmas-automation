"""Sample target repo code for the nightly sweep (planted markers so the automation has something to find)."""
import os


def start_server():
    # TODO: replace the hardcoded port with an env var before deploy
    port = 8080
    print(f"listening on {port}")


def load_config():
    # FIXME: crashes when the config file is empty, guard the json parse
    return {}


def send_email(to):
    # TODO(@done): wire up the SMTP template for welcome mails
    # XXX: provider rate limit is 5 req/s, add backoff before bulk sends
    _ = to, os.environ.get("SMTP_HOST")
