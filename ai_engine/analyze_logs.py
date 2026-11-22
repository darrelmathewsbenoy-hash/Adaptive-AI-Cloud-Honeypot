
import json
from pathlib import Path

# Locate the Cowrie JSON log file
BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "honeypot" / "cowrie.json"

print("ADAPTIVE AI CLOUD HONEYPOT")
print("Attacker Activity Analysis")
print("-" * 40)

total_events = 0
commands = []
failed_logins = 0
successful_logins = 0

with open(LOG_FILE, "r", encoding="utf-8") as file:
    for line in file:
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue

        total_events += 1
        event_type = event.get("eventid", "")

        if event_type == "cowrie.command.input":
            commands.append(event.get("input", ""))

        elif event_type == "cowrie.login.failed":
            failed_logins += 1

        elif event_type == "cowrie.login.success":
            successful_logins += 1

print("Total Events:", total_events)
print("Failed Login Attempts:", failed_logins)
print("Successful Logins:", successful_logins)

print("\nCommands Entered:")
for command in commands:
    print("-", command)

print("\nTotal Commands:", len(commands))
