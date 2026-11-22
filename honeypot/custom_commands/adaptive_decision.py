
import json
from pathlib import Path


SESSION_FILE = Path("/cowrie/session_environments.json")


def select_environment(command):
    command = command.strip().lower()

    if command in ("exit", "quit", "logout"):
        return None

    database_keywords = [
        "mysql", "mariadb", "postgres",
        "psql", "sqlite", "select ",
        "show databases", "show tables"
    ]

    web_keywords = [
        "curl", "wget", "http",
        "apache", "nginx", "www"
    ]

    if any(keyword in command for keyword in database_keywords):
        return "DATABASE"

    if any(keyword in command for keyword in web_keywords):
        return "WEB SERVER"

    return "LINUX"


def get_session_environment(session_id):
    if not session_id or not SESSION_FILE.is_file():
        return None

    try:
        with open(SESSION_FILE, "r", encoding="utf-8") as file:
            sessions = json.load(file)

        if not isinstance(sessions, dict):
            return None

        session = sessions.get(session_id, {})

        if not isinstance(session, dict):
            return None

        return session.get("environment")

    except (OSError, ValueError):
        return None

def get_session_deception_level(session_id):
    if not session_id or not SESSION_FILE.is_file():
        return "BASIC"

    try:
        with open(SESSION_FILE, "r", encoding="utf-8") as file:
            sessions = json.load(file)

        if not isinstance(sessions, dict):
            return "BASIC"

        session = sessions.get(session_id, {})

        if not isinstance(session, dict):
            return "BASIC"

        level = session.get("deception_level", "BASIC")

        if level in ("BASIC", "ENHANCED", "ADVANCED"):
            return level

    except (OSError, ValueError):
        pass

    return "BASIC"
