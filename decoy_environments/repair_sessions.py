
import json
import re
from pathlib import Path

DATA_FILE = Path(__file__).with_name("session_environments.json")

risk_to_deception = {
    "LOW": "BASIC",
    "MEDIUM": "ENHANCED",
    "HIGH": "ADVANCED"
}

with DATA_FILE.open("r", encoding="utf-8") as file:
    sessions = json.load(file)

updated = 0

for session_id, details in sessions.items():
    if not re.fullmatch(r"[0-9a-f]{12}", session_id):
        continue

    if "deception_level" not in details:
        risk = details.get("risk")
        level = risk_to_deception.get(risk)

        if level:
            details["deception_level"] = level
            updated += 1
            print(f"Updated {session_id}: {level}")

with DATA_FILE.open("w", encoding="utf-8") as file:
    json.dump(sessions, file, indent=4)

print("Total sessions updated:", updated)
