
import json
from pathlib import Path
from flask import Flask, request, jsonify

app = Flask(__name__)

STATE_FILE = Path(__file__).resolve().parent / "environment_state.json"

FAKE_SERVERS = [
    {"name": "demo-web-01", "status": "running"},
    {"name": "demo-api-01", "status": "running"}
]


def get_environment_state():
    try:
        state = json.loads(
            STATE_FILE.read_text(encoding="utf-8")
        )
        return {
            "environment": state.get("environment", "LINUX"),
            "risk": state.get("risk", "LOW")
        }
    except (FileNotFoundError, json.JSONDecodeError):
        return {"environment": "LINUX", "risk": "LOW"}


@app.route("/")
def home():
    state = get_environment_state()
    environment = state["environment"]

    if environment == "DATABASE":
        content = """
        <h2>Simulated Database Server</h2>
        <p>Database: company_db</p>
        <p>Available tables: employees, servers</p>
        """

    elif environment == "WEB SERVER":
        content = """
        <h2>Simulated Web Server</h2>
        <p>Server: demo-web-01</p>
        <p>Status: Running</p>
        <p>Service: HTTP</p>
        """

    else:
        content = """
        <h2>Simulated Linux Server</h2>
        <p>Hostname: svr04</p>
        <p>Operating System: Debian GNU/Linux</p>
        <p>Status: Running</p>
        """

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Cloud Infrastructure Simulator</title>
    </head>
    <body>
        <h1>Cloud Infrastructure Simulator</h1>
        {content}
        <hr>
        <p>Current Environment: {environment}</p>
    </body>
    </html>
    """


@app.route("/admin")
def admin():
    return """
    <h1>Simulated Server Administration</h1>
    <p>Authentication Required</p>
    """


@app.route("/api/servers")
def servers():
    return jsonify(FAKE_SERVERS)


@app.before_request
def record_activity():
    print(
        f"[WEB DECOY] "
        f"IP: {request.remote_addr} | "
        f"Method: {request.method} | "
        f"Path: {request.path}",
        flush=True
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=8080,
        debug=False
    )
