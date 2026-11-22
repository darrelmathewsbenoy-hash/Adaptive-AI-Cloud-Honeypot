
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SESSION_FILE = BASE_DIR / "session_environments.json"


def load_sessions():
    if not SESSION_FILE.exists():
        return {}

    try:
        with open(SESSION_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, dict):
            return data

    except (OSError, json.JSONDecodeError):
        pass

    return {}


def save_sessions(sessions):
    with open(SESSION_FILE, "w", encoding="utf-8") as file:
        json.dump(sessions, file, indent=4)


def update_session(
    session_id,
    environment,
    risk,
    command,
    deception_level="BASIC"
):
    if not session_id:
        return

    sessions = load_sessions()

    level_priority = {
        "BASIC": 1,
        "ENHANCED": 2,
        "ADVANCED": 3
    }

    previous_session = sessions.get(session_id, {})
    previous_level = previous_session.get(
        "deception_level", "BASIC"
    )

    if level_priority.get(previous_level, 1) > level_priority.get(
        deception_level, 1
    ):
        deception_level = previous_level

    sessions[session_id] = {
        "environment": environment,
        "risk": str(risk),
        "deception_level": deception_level,
        "last_command": command
    }

    save_sessions(sessions)


def get_session(session_id):
    sessions = load_sessions()
    return sessions.get(session_id)
