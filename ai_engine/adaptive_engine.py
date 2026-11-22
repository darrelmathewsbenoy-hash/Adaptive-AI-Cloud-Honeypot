
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "honeypot" / "cowrie.json"



def select_environment(command):
    command = command.strip().lower()

    if not command:
        return "LINUX"

    # Identify the actual command being executed
    parts = command.split()
    first_word = parts[0]

    # Session-ending commands
    if first_word in ("exit", "quit", "logout"):
        return None

    # SQL statements
    sql_commands = {
        "select", "insert", "update", "delete",
        "create", "drop", "alter", "use",
        "describe", "desc", "truncate"
    }

    if first_word in sql_commands:
        return "DATABASE"

    # Database client commands
    database_clients = {
        "mysql", "mariadb", "psql",
        "sqlite3", "sqlite"
    }

    if first_word in database_clients:
        return "DATABASE"

    # SQL SHOW statements
    if command.startswith(("show databases", "show tables")):
        return "DATABASE"

    # Web-related commands
    web_commands = {
        "curl", "wget", "apache2",
        "apachectl", "nginx"
    }

    if first_word in web_commands:
        return "WEB SERVER"

    # Everything else remains in the Linux environment
    return "LINUX"

def select_deception_level(risk):
    risk = str(risk).strip().upper()

    if risk == "HIGH":
        return "ADVANCED"

    if risk == "MEDIUM":
        return "ENHANCED"

    return "BASIC"
def main():
    print("\nADAPTIVE AI-POWERED CLOUD HONEYPOT")
    print("Adaptive Deception Engine")
    print("=" * 50)

    total_commands = 0

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        for line in file:
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue

            if event.get("eventid") == "cowrie.command.input":
                command = event.get("input", "").strip()

                if not command:
                    continue

                environment = select_environment(command)
                total_commands += 1

                print(f"\nCommand: {command}")
                print(f"Selected Fake Environment: {environment}")
                print("-" * 40)

    print(f"\nTotal Commands Analysed: {total_commands}")
    print("Adaptive Environment Selection Completed!")


if __name__ == "__main__":
    main()
