
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "honeypot" / "cowrie.json"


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
