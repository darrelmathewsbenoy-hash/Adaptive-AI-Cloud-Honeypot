
import json
from pathlib import Path
import joblib

# Locate project files
AI_DIR = Path(__file__).resolve().parent
BASE_DIR = AI_DIR.parent

MODEL_FILE = AI_DIR / "threat_model.joblib"
LOG_FILE = BASE_DIR / "honeypot" / "cowrie.json"

# Load the trained machine learning model
model = joblib.load(MODEL_FILE)

print("\nADAPTIVE AI-POWERED CLOUD HONEYPOT")
print("AI Threat Detection Results")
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

            # Predict risk using machine learning
            prediction = model.predict([command])[0]

            total_commands += 1

            print(f"\nCommand: {command}")
            print(f"AI Predicted Risk: {prediction}")
            print("-" * 40)

print(f"\nTotal Commands Analysed: {total_commands}")
print("\nAI Analysis Completed!")
