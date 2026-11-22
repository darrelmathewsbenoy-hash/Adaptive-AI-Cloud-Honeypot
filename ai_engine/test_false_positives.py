
# ADAPTIVE AI CLOUD HONEYPOT
# Test Hybrid Detection for False Positives

from pathlib import Path
import joblib

from security_rules import apply_security_rules

AI_DIR = Path(__file__).resolve().parent
model = joblib.load(AI_DIR / "threat_model.joblib")

# Commands that should not trigger our new security rules
test_commands = [
    "echo ls -la /root",
    "echo nc -lvnp 7777",
    "cat /tmp/netcat_notes.txt",
    "ls /home",
    "ls /root_backup",
    "ls /etc/ssh_backup",
    "echo 'nc -l 4444'",
    "pwd",
    "whoami",
    "date"
]

print("\nFALSE POSITIVE TEST RESULTS")
print("-" * 55)

false_positive_count = 0

for command in test_commands:
    ai_risk = model.predict([command])[0]

    hybrid_risk, reason = apply_security_rules(
        command,
        ai_risk
    )

    # Check whether the rules incorrectly increased the risk
    risk_order = {
        "LOW": 0,
        "MEDIUM": 1,
        "HIGH": 2
    }

    rule_increased_risk = (
        risk_order[hybrid_risk] > risk_order[ai_risk]
    )

    if rule_increased_risk:
        false_positive_count += 1

    print("Command:", command)
    print("AI Prediction:", ai_risk)
    print("Hybrid Prediction:", hybrid_risk)
    print("Reason:", reason)
    print(
        "Unexpected Rule Escalation:",
        "YES" if rule_increased_risk else "NO"
    )
    print("-" * 55)

print("\nFINAL FALSE POSITIVE CHECK")
print("-" * 55)
print("Commands tested:", len(test_commands))
print("Unexpected rule escalations:", false_positive_count)
