import os
from pathlib import Path
from dotenv import load_dotenv

from flask_wtf.csrf import CSRFProtect

import sys
import joblib

import subprocess

from datetime import datetime

import json
from pathlib import Path

from flask import Flask, render_template, request, redirect, url_for, session
from database import initialize_database, register_user, verify_user

app = Flask(__name__)

# Temporary development secret. We will move this to a secure configuration later.

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

app.config["SECRET_KEY"] = os.environ["FLASK_SECRET_KEY"]
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = False
csrf = CSRFProtect()
csrf.init_app(app)

initialize_database()

from private_cloud import cloud
app.register_blueprint(cloud)
from login_guard import guard, count_failures, record_failure, recent_alerts, activate, LIMIT
app.register_blueprint(guard)

BASE_DIR = Path(__file__).resolve().parent.parent
AI_DIR = BASE_DIR / "ai_engine"
sys.path.insert(0, str(AI_DIR))

from security_rules import apply_security_rules


def get_live_cowrie_events():
    log_path = "/cowrie/cowrie-git/var/log/cowrie/cowrie.json"

    script = (
        "from pathlib import Path; "
        f"print(Path({log_path!r}).read_text(encoding='utf-8'), end='')"
    )

    try:
        result = subprocess.run(
            [
                "docker",
                "exec",
                "adaptive-cowrie",
                "/cowrie/cowrie-env/bin/python3",
                "-c",
                script
            ],
            capture_output=True,
            text=True,
            timeout=5,
            check=False
        )

        if result.returncode != 0:
            print("Cowrie log read failed:", result.stderr.strip())
            return None

        events = []

        for line in result.stdout.splitlines():
            try:
                events.append(json.loads(line))
            except json.JSONDecodeError:
                continue

        return events

    except (OSError, subprocess.TimeoutExpired) as error:
        print("Live Cowrie log error:", error)
        return None



def get_environment_state():
    state_file = BASE_DIR / "decoy_environments" / "environment_state.json"

    try:
        with open(state_file, "r", encoding="utf-8") as file:
            state = json.load(file)

        return {
            "environment": state.get("environment", "UNKNOWN"),
            "risk": state.get("risk", "UNKNOWN"),
            "deception_level": state.get("deception_level", "UNKNOWN")
        }

    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return {
            "environment": "UNKNOWN",
            "risk": "UNKNOWN",
            "deception_level": "UNKNOWN"
        }



def get_total_commands(events):
    return sum(
        1
        for event in events
        if event.get("eventid") == "cowrie.command.input"
    )
def get_honeypot_status():
    try:
        result = subprocess.run(
            [
                "docker", "inspect",
                "--format", "{{.State.Running}}",
                "adaptive-cowrie"
            ],
            capture_output=True,
            text=True,
            timeout=5,
            check=False
        )

        if result.returncode != 0:
            return "UNKNOWN"

        if result.stdout.strip().lower() == "true":
            return "RUNNING"

        return "STOPPED"

    except (FileNotFoundError, subprocess.TimeoutExpired, OSError):
        return "UNKNOWN"

def get_recent_activity(events):
    model_file = BASE_DIR / "ai_engine" / "threat_model.joblib"

    try:
        from adaptive_engine import select_environment

        model = joblib.load(model_file)

        command_events = [
            event
            for event in events
            if event.get("eventid") == "cowrie.command.input"
            and isinstance(event.get("input"), str)
            and event.get("input").strip()
        ]

        recent_events = command_events[-10:][::-1]

        if not recent_events:
            return []

        recent_commands = [
            event["input"]
            for event in recent_events
        ]

        predictions = model.predict(recent_commands)

        activities = []

        for event, risk in zip(recent_events, predictions):
            command = event["input"]
            final_risk, _ = apply_security_rules(command, str(risk))
            session_id = event.get("session") or "Unknown"

            environment = select_environment(command)

            if environment is None:
                environment = "SESSION END"

            
            from adaptive_engine import select_deception_level

            activities.append({
                "session_id": session_id,
                "source_ip": event.get("src_ip") or "Unknown",
                "command": command,
                "risk": final_risk,
                "environment": environment,
                "deception_level": select_deception_level(final_risk)
            })


        return activities

    except (OSError, ValueError, ImportError) as error:
        print("Recent activity error:", error)
        return []
def get_attacker_sessions(events):
    sessions = {}

    for event in events:
        if event.get("eventid") != "cowrie.command.input":
            continue

        command = event.get("input")
        session_id = event.get("session")

        if not isinstance(command, str) or not command.strip():
            continue

        if not session_id:
            continue

        if session_id not in sessions:
            sessions[session_id] = {
                "session_id": session_id,
                "total_commands": 0,
                "commands": [],
                "last_command": None
            }

        sessions[session_id]["total_commands"] += 1
        sessions[session_id]["commands"].append(command)
        sessions[session_id]["last_command"] = command

    return list(sessions.values())

def get_session_deception_details():
    session_file = (
        BASE_DIR
        / "decoy_environments"
        / "session_environments.json"
    )

    try:
        with open(session_file, "r", encoding="utf-8") as file:
            sessions = json.load(file)

        if not isinstance(sessions, dict):
            return []

        details = []

        for session_id, data in sessions.items():
            if not isinstance(data, dict):
                continue

            details.append({
                "session_id": session_id,
                "environment": data.get("environment", "UNKNOWN"),
                "risk": data.get("risk", "UNKNOWN"),
                "deception_level": data.get(
                    "deception_level", "UNKNOWN"
                ),
                "last_command": data.get("last_command", "N/A")
            })

        return details

    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return []

def get_deception_statistics(session_details):
    statistics = {
        "BASIC": 0,
        "ENHANCED": 0,
        "ADVANCED": 0
    }

    for attacker in session_details:
        level = attacker.get("deception_level", "UNKNOWN")

        if level in statistics:
            statistics[level] += 1

    return statistics

def get_threat_statistics(events):
    statistics = {
        "LOW": 0,
        "MEDIUM": 0,
        "HIGH": 0
    }

    model_file = BASE_DIR / "ai_engine" / "threat_model.joblib"

    commands = [
        event["input"]
        for event in events
        if event.get("eventid") == "cowrie.command.input"
        and isinstance(event.get("input"), str)
        and event["input"].strip()
    ]

    if not commands:
        return statistics

    try:
        model = joblib.load(model_file)
        predictions = model.predict(commands)

        for command, prediction in zip(commands, predictions):
            risk, _ = apply_security_rules(command, str(prediction).upper())

            if risk in statistics:
                statistics[risk] += 1

    except (OSError, ValueError, ImportError) as error:
        print("Threat statistics error:", error)

    return statistics

def get_high_risk_commands(events):

    model_file = BASE_DIR / "ai_engine" / "threat_model.joblib"

    try:
        model = joblib.load(model_file)

        commands = [
            event.get("input", "")
            for event in events
            if event.get("eventid") == "cowrie.command.input"
            and isinstance(event.get("input"), str)
            and event["input"].strip()
        ]

        if not commands:
            return 0

        predictions = model.predict(commands)

        high_count = 0

        for command, prediction in zip(commands, predictions):
            final_risk, _ = apply_security_rules(command, str(prediction))

            if final_risk == "HIGH":
                high_count += 1

        return high_count

    except (OSError, ValueError, ImportError) as error:
        print("AI risk counting error:", error)
        return None
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]

        if not username or not password:
            return "Username and password are required."

        if len(password) < 8:
            return "Password must contain at least 8 characters."

        if register_user(username, password):
            return redirect(url_for("login"))

        return "Username already exists. Please choose another."

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        ip = request.remote_addr or "unknown"
        if count_failures(ip) >= LIMIT:
            return activate()
        username = request.form["username"].strip()
        password = request.form["password"]

        user = verify_user(username, password)

        if user:
            session.clear()

            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]

            if user["role"] == "admin":
                return redirect(url_for("dashboard"))

            return redirect(url_for("cloud.index"))

        if record_failure(ip) >= LIMIT:
            return activate()
        return "Invalid username or password.", 401

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session.get("role") != "admin":
        return "Access Denied: Administrators Only", 403

    state = get_environment_state()
    live_events = get_live_cowrie_events()

    if live_events is None:
        total_commands = None
        high_risk_commands = None
        recent_activity = []
        total_sessions = None
        threat_statistics = None
    else:
        total_commands = get_total_commands(live_events)
        high_risk_commands = get_high_risk_commands(live_events)
        recent_activity = get_recent_activity(live_events)
        threat_statistics = get_threat_statistics(live_events)

        attacker_sessions = get_attacker_sessions(live_events)
        total_sessions = len(attacker_sessions)
    
    honeypot_status = get_honeypot_status()
    session_details = get_session_deception_details()
    deception_statistics = get_deception_statistics(session_details)

    return render_template(
        "dashboard.html",
        username=session["username"],
        environment=state["environment"],
        deception_level=state["deception_level"],
        total_commands=total_commands,
        high_risk_commands=high_risk_commands,
        recent_activity=recent_activity,
        honeypot_status=honeypot_status,
        total_sessions=total_sessions,
        session_details=session_details,
        deception_statistics=deception_statistics,
        threat_statistics=threat_statistics,
        web_login_alerts=recent_alerts(),
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(host="192.168.56.1", port=5000, debug=False)

