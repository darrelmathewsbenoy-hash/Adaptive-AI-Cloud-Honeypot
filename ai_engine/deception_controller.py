
from pathlib import Path
import sys
import joblib

# Allow imports from our project folders
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "decoy_environments"))

from adaptive_engine import select_environment
from fake_database import simulate_database

MODEL_FILE = BASE_DIR / "ai_engine" / "threat_model.joblib"
model = joblib.load(MODEL_FILE)


def simulate_response(command, environment):
    if environment == "DATABASE":
        return simulate_database(command)

    if environment == "WEB SERVER":
        return (
            "Simulated web server selected.\n"
            "Available demonstration routes:\n"
            "/\n/admin\n/api/servers"
        )

    return (
        "Simulated Linux environment selected.\n"
        "Cowrie provides the separate SSH honeypot."
    )


print("\nADAPTIVE AI-POWERED CLOUD HONEYPOT")
print("Interactive Deception Controller")
print("=" * 50)
print("Enter test commands to observe environment selection.")
print("Type 'quit' to close the controller.\n")

while True:
    command = input("Test command> ").strip()

    if command.lower() == "quit":
        print("Controller closed.")
        break

    if not command:
        continue

    risk = model.predict([command])[0]
    environment = select_environment(command)
    response = simulate_response(command, environment)

    print(f"\nAI Predicted Risk: {risk}")
    print(f"Selected Environment: {environment}")
    print(f"Simulated Response:\n{response}")
    print("-" * 50)
