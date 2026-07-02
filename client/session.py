import json
from pathlib import Path

SESSION_DIR = Path.home() / ".shanter"
SESSION_FILE = SESSION_DIR / "session.json"


def save_session(username: str):
    SESSION_DIR.mkdir(exist_ok=True)

    with open(SESSION_FILE, "w") as f:
        json.dump(
            {
                "last_username": username,
            },
            f,
            indent=4,
        )


def load_session():
    if not SESSION_FILE.exists():
        return {}

    with open(SESSION_FILE, "r") as f:
        return json.load(f)


def clear_session():
    if SESSION_FILE.exists():
        SESSION_FILE.unlink()