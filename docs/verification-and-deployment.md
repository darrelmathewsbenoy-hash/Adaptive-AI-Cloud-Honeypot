# Project verification and deployment notes

## Current scope

This is a **local demonstration** of an adaptive SSH honeypot, not a production security boundary. Cowrie runs in Docker behind a localhost-bound HAProxy gateway. A Python monitor classifies commands using a trained model plus explicit rules and writes per-session deception state. Flask provides a separate authenticated dashboard.

## Running locally (Windows PowerShell)

From the repository root:

1. Install dependencies: `python -m pip install -r requirements.txt`.
2. Create a local `.env` containing a strong random `FLASK_SECRET_KEY` (do not commit it).
3. Ensure `decoy_environments/session_environments.json` exists and initially contains `{}` before starting Docker; it is mounted into Cowrie read-only.
4. Start Docker Desktop and run `docker compose -f honeypot/docker-compose.yml up -d`.
5. In a terminal run `python ai_engine/live_monitor.py`.
6. In another terminal run `python app/app.py`; visit `http://127.0.0.1:5000/login`.
7. For an isolated local demo, connect to the decoy with `ssh -p 2222 root@127.0.0.1`.

Run offline core checks with `python -m unittest discover -s tests -v`.

## Security considerations

- The SSH gateway is bound to **127.0.0.1**. Do not expose it publicly until AWS network controls and logging have been reviewed.
- The Flask app is a development server, uses a local SQLite database and is **not** configured for HTTPS or public deployment.
- Do not publish `.env`, credentials, captured attacker logs, session JSON, or investigation reports.
- A previously tracked session backup was removed from the latest branch; it remains in historical Git commits. If it contained real secrets or sensitive data, rotate them and consider history cleanup before sharing the repository.
- The AI model is trained on a small synthetic command dataset; measured evaluation results do not establish production-grade accuracy.
- The monitor rereads the Cowrie JSON log and deduplicates events only in memory. Restarting the monitor can replay older events; persistent offsets and log rotation handling remain future improvements.
- The live monitor and dashboard are separate processes; verify their state and log visibility together before demonstrating.
- For AWS, check free-tier eligibility, billing alerts, IAM permissions, security groups, instance hardening and applicable costs before deployment. Do not assume AWS is free.

## Minimum end-to-end acceptance test

1. Confirm the Cowrie and gateway containers are running.
2. Log in to the genuine Flask app as an administrator and confirm the dashboard loads.
3. In a local SSH decoy session run `whoami`, then `nc -lvnp 7777`, then `uname -a`, then `mysql`.
4. Confirm the monitor records the same Cowrie session ID, the netcat listening command is HIGH risk, the session retains ADVANCED deception, and MySQL displays the simulated prompt.
5. Confirm dashboard counts and recent activity reflect the hybrid risk classification.
6. Confirm the genuine application is not accessible from the isolated Cowrie network.

The GitHub Actions checks only test pure Python rule/selection logic. They do **not** run the Docker/Flask/AWS acceptance test.
