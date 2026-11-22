
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "honeypot" / "cowrie.json"

def detect_threat(command):
    command = command.strip().lower()
    parts = command.split()

    if not parts:
        return "LOW", "Empty command"

    program = parts[0].split("/")[-1]

    high_risk = ["wget", "curl", "nc", "netcat", "nmap"]
    medium_risk = ["cat", "chmod", "sudo", "su", "find"]

    if program in high_risk:
        return "HIGH", "Potential network or download activity"

    elif program in medium_risk:
        return "MEDIUM", "System exploration or permission-related activity"

    else:
        return "LOW", "Basic or unclassified command"


print("\nADAPTIVE AI CLOUD HONEYPOT")
print("Threat Detection Results")
print("-" * 50)

with open(LOG_FILE, "r", encoding="utf-8") as file:
    for line in file:
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue

        if event.get("eventid") == "cowrie.command.input":
            command = event.get("input", "")
            risk, reason = detect_threat(command)

            print(f"\nCommand: {command}")
            print(f"Risk Level: {risk}")
            print(f"Reason: {reason}")
