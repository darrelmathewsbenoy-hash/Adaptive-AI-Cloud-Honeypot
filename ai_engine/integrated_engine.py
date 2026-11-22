
import json
from pathlib import Path
import joblib

from adaptive_engine import select_environment

BASE_DIR = Path(__file__).resolve().parent.parent
AI_DIR = BASE_DIR / "ai_engine"

MODEL_FILE = AI_DIR / "threat_model.joblib"
LOG_FILE = BASE_DIR / "honeypot" / "cowrie.json"

# Load the trained AI model
model = joblib.load(MODEL_FILE)

print("\nADAPTIVE AI-POWERED CLOUD HONEYPOT")
print("Integrated AI and Deception Engine")
print("=" * 55)

total_commands = 0

with open(LOG_FILE, "r", encoding="utf-8") as file:
    for line in file:
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue

        if event.get("eventid") != "cowrie.command.input":
            continue

        command = event.get("input", "").strip()

        if not command:
            continue

        # AI predicts the risk level
        risk = model.predict([command])[0]

        # Adaptive engine selects the fake environment
        environment = select_environment(command)

        total_commands += 1

        print(f"\nCommand: {command}")
        print(f"AI Predicted Risk: {risk}")
        print(f"Selected Environment: {environment}")
        print("-" * 45)

print(f"\nTotal Commands Analysed: {total_commands}")
print("Integrated Analysis Completed!")
