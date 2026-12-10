import json
import subprocess
import sys
import time
from pathlib import Path
from security_rules import apply_security_rules
from desktop_alerts import notify_security
from datetime import datetime, timezone

import joblib

BASE_DIR = Path(__file__).resolve().parent.parent

if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from adaptive_engine import select_environment, select_deception_level
from decoy_environments.session_manager import update_session, get_session

MODEL_FILE = BASE_DIR / "ai_engine" / "threat_model.joblib"

CONTAINER = "adaptive-cowrie"
LOG_PATH = "/cowrie/cowrie-git/var/log/cowrie/cowrie.json"

model = joblib.load(MODEL_FILE)

# Remember events already processed during this run
processed_events = set()


def get_cowrie_events():
    # Read Cowrie's log directly from Docker
    script = (
        "from pathlib import Path; "
        f"print(Path('{LOG_PATH}').read_text(encoding='utf-8'))"
    )

    result = subprocess.run(
        [
            "docker", "exec", CONTAINER,
            "/cowrie/cowrie-env/bin/python3",
            "-c", script
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=True
    )

    events = []

    for line in result.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue

    return events


print("\nADAPTIVE AI-POWERED CLOUD HONEYPOT")
print("Live Cowrie Activity Monitor")
print("=" * 50)
print("Checking for new commands every 3 seconds.")
print("Press Ctrl + C to stop.\n")

try:
    while True:
        try:
            events = get_cowrie_events()

            for event in events:
                if event.get("eventid") != "cowrie.command.input":
                    continue

                command = event.get("input", "").strip()

                if not command:
                    continue

                # Identify an event using its session and timestamp
                event_id = (
                    event.get("session"),
                    event.get("timestamp"),
                    command
                )

                if event_id in processed_events:
                    continue

                processed_events.add(event_id)

                # Original machine learning prediction
                ai_risk = model.predict([command])[0]

                # Apply hybrid AI + security rules
                risk, rule_reason = apply_security_rules(command, ai_risk)

                # Select environment and deception level
                environment = select_environment(command)
                deception_level = select_deception_level(risk)
                if environment is None:
                    print(f"Session-ending command ignored: {command}")
                    continue

                # Get the attacker's Cowrie session ID
                session_id = event.get("session")

                # Save a separate environment for this session
                
                if session_id:
                    update_session(
                        session_id=session_id,
                        environment=environment,
                        risk=risk,
                        command=command,
                        deception_level=deception_level
                    )
                session_deception_level = deception_level

                if session_id:
                    saved_session = get_session(session_id)

                    if saved_session:
                        session_deception_level = saved_session.get(
                            "deception_level", deception_level
                        )       
                
                # Save the latest selected environment
                state_file = BASE_DIR / "decoy_environments" / "environment_state.json"

                state = {
                    "environment": environment,
                    "risk": str(risk),
                    "deception_level": deception_level,
                    "last_command": command
                }

                state_file.write_text(
                    json.dumps(state, indent=2),
                    encoding="utf-8"
                )

                print(f"\nSession ID: {session_id or 'Unknown'}")
                if str(risk).upper() == "HIGH":
                    try:
                        age = (datetime.now(timezone.utc) - datetime.fromisoformat(
                            event["timestamp"].replace("Z", "+00:00")
                        )).total_seconds()
                        if 0 <= age <= 60:
                            notify_security("HIGH-risk SSH activity detected. Check the security dashboard.")
                    except (KeyError, ValueError, TypeError):
                        pass
                print(f"Command: {command}")
                print(f"AI Predicted Risk: {ai_risk}")
                print(f"Hybrid Final Risk: {risk}")
                print(f"Security Rule: {rule_reason}")
                print(f"Selected Environment: {environment}")
                print(f"Command Deception Level: {deception_level}")
                print(f"Session Deception Level: {session_deception_level}")
                print("-" * 45, flush=True)

        except (subprocess.CalledProcessError, OSError) as error:
            print(f"Unable to read Cowrie logs: {error}", flush=True)

        time.sleep(3)

except KeyboardInterrupt:
    print("\nLive monitor stopped.")
