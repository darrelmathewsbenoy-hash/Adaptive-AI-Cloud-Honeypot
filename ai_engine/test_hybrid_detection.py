
# ADAPTIVE AI CLOUD HONEYPOT
# Test Hybrid AI + Security Rules

from pathlib import Path
import joblib

from security_rules import apply_security_rules
from realistic_test_data import realistic_test_data
from sklearn.metrics import accuracy_score, classification_report

# Locate the saved AI model
AI_DIR = Path(__file__).resolve().parent
model = joblib.load(AI_DIR / "threat_model.joblib")

commands = [item[0] for item in realistic_test_data]
expected_labels = [item[1] for item in realistic_test_data]

# Original AI predictions
ai_predictions = model.predict(commands)

# Hybrid AI + security rules predictions
hybrid_predictions = []

print("\nHYBRID THREAT DETECTION RESULTS")
print("-" * 55)

for command, expected, ai_risk in zip(
    commands, expected_labels, ai_predictions
):
    final_risk, reason = apply_security_rules(command, ai_risk)
    hybrid_predictions.append(final_risk)

    status = "CORRECT" if final_risk == expected else "INCORRECT"

    print("Command:", command)
    print("Expected:", expected)
    print("AI Prediction:", ai_risk)
    print("Hybrid Prediction:", final_risk)
    print("Reason:", reason)
    print("Result:", status)
    print("-" * 55)

# Compare accuracy
ai_accuracy = accuracy_score(expected_labels, ai_predictions)
hybrid_accuracy = accuracy_score(expected_labels, hybrid_predictions)

print("\nFINAL ACCURACY COMPARISON")
print("-" * 55)

print(f"Original AI Accuracy: {ai_accuracy * 100:.2f}%")
print(f"Hybrid AI Accuracy: {hybrid_accuracy * 100:.2f}%")

print("\nHYBRID CLASSIFICATION REPORT")
print("-" * 55)

print(classification_report(
    expected_labels,
    hybrid_predictions,
    zero_division=0
))
