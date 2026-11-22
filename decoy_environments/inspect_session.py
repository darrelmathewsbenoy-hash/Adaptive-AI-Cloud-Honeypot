import re
import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path(__file__).with_name("session_environments.json")



def load_sessions():
    if not DATA_FILE.exists():
        print("Error: Session data file not found.")
        return {}

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            sessions = json.load(file)

        return sessions

    except (json.JSONDecodeError, OSError) as error:
        print("Error reading session data:", error)
        return {}

def inspect_session(session_id):
    if not DATA_FILE.exists():
        print("Session data file not found.")
        return

    sessions = load_sessions()

    session = sessions.get(session_id)

    if session is None:
        print("Session not found.")
        return

    print("\n--- Attacker Session Details ---")
    print("Session ID:", session_id)
    print("Environment:", session.get("environment", "UNKNOWN"))
    print("Last Command Risk:", session.get("risk", "UNKNOWN"))
    print("Deception Level:", session.get("deception_level", "UNKNOWN"))
    print("Last Command:", session.get("last_command", "UNKNOWN"))
    print("--------------------------------")


def list_sessions():
    if not DATA_FILE.exists():
        print("Session data file not found.")
        return

    sessions = load_sessions()

    if not sessions:
        print("No sessions available.")
        return

    print("\n--- Saved Attacker Sessions ---")

    
    valid_sessions = [
        session_id
        for session_id in sessions
        if re.fullmatch(r"[0-9a-f]{12}", session_id)
    ]

    for session_id in valid_sessions:
        print(session_id)

    print("Total valid sessions:", len(valid_sessions))


def show_deception_summary():
    sessions = load_sessions()

    counts = {
        "BASIC": 0,
        "ENHANCED": 0,
        "ADVANCED": 0
    }

    for session_id, details in sessions.items():
        if not re.fullmatch(r"[0-9a-f]{12}", session_id):
            continue

        level = details.get("deception_level")

        if level in counts:
            counts[level] += 1

    print("\n--- Deception Level Summary ---")
    print("BASIC:", counts["BASIC"])
    print("ENHANCED:", counts["ENHANCED"])
    print("ADVANCED:", counts["ADVANCED"])
    print("-------------------------------")



def show_environment_summary():
    if not DATA_FILE.exists():
        print("Session data file not found.")
        return

    sessions = load_sessions()

    counts = {
        "LINUX": 0,
        "DATABASE": 0,
        "WEB SERVER": 0
    }

    for session_id, details in sessions.items():
        if not re.fullmatch(r"[0-9a-f]{12}", session_id):
            continue

        environment = details.get("environment")

        if environment in counts:
            counts[environment] += 1

    print("\n--- Environment Summary ---")
    print("LINUX:", counts["LINUX"])
    print("DATABASE:", counts["DATABASE"])
    print("WEB SERVER:", counts["WEB SERVER"])
    print("---------------------------")


def show_risk_summary():
    if not DATA_FILE.exists():
        print("Session data file not found.")
        return

    sessions = load_sessions()

    counts = {
        "LOW": 0,
        "MEDIUM": 0,
        "HIGH": 0
    }

    for session_id, details in sessions.items():
        if not re.fullmatch(r"[0-9a-f]{12}", session_id):
            continue

        risk = details.get("risk")

        if risk in counts:
            counts[risk] += 1

    print("\n--- Risk Level Summary ---")
    print("LOW:", counts["LOW"])
    print("MEDIUM:", counts["MEDIUM"])
    print("HIGH:", counts["HIGH"])
    print("--------------------------")



def show_complete_summary():
    with DATA_FILE.open("r", encoding="utf-8") as file:
        sessions = json.load(file)

    valid_sessions = [
        session_id
        for session_id in sessions
        if re.fullmatch(r"[0-9a-f]{12}", session_id)
    ]

    print("\n================================")
    print(" ADAPTIVE AI HONEYPOT SUMMARY")
    print("================================")
    print("Total Valid Sessions:", len(valid_sessions))

    show_deception_summary()
    show_environment_summary()
    show_risk_summary()




def search_sessions(prefix):
    prefix = prefix.strip().lower()

    if not prefix:
        print("Please enter a session ID prefix.")
        return
    if len(prefix) > 12:
        print("Invalid prefix. Session IDs contain only 12 characters.")
        return
    if not re.fullmatch(r"[0-9a-f]+", prefix):
        print("Invalid prefix. Use only hexadecimal characters (0-9, a-f).")
        return

    sessions = load_sessions()

    matches = [
        session_id
        for session_id in sessions
        if re.fullmatch(r"[0-9a-f]{12}", session_id)
        and session_id.startswith(prefix)
    ]

    print("\n--- Session Search Results ---")

    if matches:
        for session_id in matches:
            print(session_id)
    else:
        print("No matching sessions found.")

    print("Total matches:", len(matches))
    print("------------------------------")



def search_sessions_by_risk(risk_level):
    risk_level = risk_level.strip().upper()

    if risk_level not in ("LOW", "MEDIUM", "HIGH"):
        print("Invalid risk level. Choose LOW, MEDIUM, or HIGH.")
        return

    sessions = load_sessions()

    matches = [
        session_id
        for session_id, details in sessions.items()
        if re.fullmatch(r"[0-9a-f]{12}", session_id)
        and isinstance(details, dict)
        and details.get("risk") == risk_level
    ]

    print("\n--- Sessions by Risk Level ---")
    print("Risk Level:", risk_level)

    for session_id in matches:
        details = sessions[session_id]
        environment = details.get("environment", "UNKNOWN")
        deception = details.get("deception_level", "UNKNOWN")

        print(
            f"Session: {session_id} | "
            f"Environment: {environment} | "
            f"Deception: {deception}"
        )

    print("Total matches:", len(matches))
    print("------------------------------")



def search_sessions_by_environment(environment):
    environment = environment.strip().upper()

    if environment not in ("LINUX", "DATABASE", "WEB SERVER"):
        print("Invalid environment. Choose LINUX, DATABASE, or WEB SERVER.")
        return

    sessions = load_sessions()

    matches = [
        session_id
        for session_id, details in sessions.items()
        if re.fullmatch(r"[0-9a-f]{12}", session_id)
        and isinstance(details, dict)
        and details.get("environment") == environment
    ]

    print("\n--- Sessions by Environment ---")
    print("Environment:", environment)

    for session_id in matches:
        details = sessions[session_id]
        risk = details.get("risk", "UNKNOWN")
        deception = details.get("deception_level", "UNKNOWN")

        print(
            f"Session: {session_id} | "
            f"Risk: {risk} | "
            f"Deception: {deception}"
        )

    print("Total matches:", len(matches))
    print("------------------------------")


def search_sessions_by_risk_and_environment(risk_level, environment):
    risk_level = risk_level.strip().upper()
    environment = environment.strip().upper()

    if risk_level not in ("LOW", "MEDIUM", "HIGH"):
        print("Invalid risk level.")
        return

    if environment not in ("LINUX", "DATABASE", "WEB SERVER"):
        print("Invalid environment.")
        return

    sessions = load_sessions()

    matches = [
        session_id
        for session_id, details in sessions.items()
        if re.fullmatch(r"[0-9a-f]{12}", session_id)
        and isinstance(details, dict)
        and details.get("risk") == risk_level
        and details.get("environment") == environment
    ]

    print("\n--- Combined Session Search ---")
    print("Risk Level:", risk_level)
    print("Environment:", environment)

    for session_id in matches:
        details = sessions[session_id]
        print(
            f"Session: {session_id} | "
            f"Deception: {details.get('deception_level', 'UNKNOWN')}"
        )

    print("Total matches:", len(matches))
    print("------------------------------")


def search_sessions_by_deception(deception_level):
    deception_level = deception_level.strip().upper()

    if deception_level not in ("BASIC", "ENHANCED", "ADVANCED"):
        print("Invalid deception level. Choose BASIC, ENHANCED, or ADVANCED.")
        return

    sessions = load_sessions()

    matches = [
        session_id
        for session_id, details in sessions.items()
        if re.fullmatch(r"[0-9a-f]{12}", session_id)
        and isinstance(details, dict)
        and details.get("deception_level") == deception_level
    ]

    print("\n--- Sessions by Deception Level ---")
    print("Deception Level:", deception_level)

    for session_id in matches:
        details = sessions[session_id]
        print(
            f"Session: {session_id} | "
            f"Risk: {details.get('risk', 'UNKNOWN')} | "
            f"Environment: {details.get('environment', 'UNKNOWN')}"
        )

    print("Total matches:", len(matches))
    print("------------------------------")

def generate_session_report(session_id):
    session_id = session_id.strip().lower()

    if not re.fullmatch(r"[0-9a-f]{12}", session_id):
        print("Invalid session ID.")
        return

    sessions = load_sessions()

    if session_id not in sessions:
        print("Session not found.")
        return

    details = sessions[session_id]

    if not isinstance(details, dict):
        print("Invalid session data.")
        return

    reports_folder = Path(__file__).resolve().parent.parent / "reports"
    reports_folder.mkdir(parents=True, exist_ok=True)

    report_file = reports_folder / f"session_{session_id}.txt"
    generated_at = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z%z")
    report = (
    
        "ADAPTIVE AI CLOUD HONEYPOT\n"
        "ATTACKER SESSION INVESTIGATION REPORT\n"
        "=====================================\n\n"
        f"Report Generated: {generated_at}\n\n"
        f"Session ID: {session_id}\n"
        f"Environment: {details.get('environment', 'UNKNOWN')}\n"
        f"Last Command Risk: {details.get('risk', 'UNKNOWN')}\n"
        f"Deception Level: {details.get('deception_level', 'UNKNOWN')}\n"
        f"Last Command: {details.get('last_command', 'UNKNOWN')}\n"
    )

    try:
        report_file.write_text(report, encoding="utf-8")
    except OSError as error:
        print("Error saving report:", error)
        return

    print("Session report saved successfully.")
    print("Report location:", report_file)



if __name__ == "__main__":
    list_sessions()
    show_complete_summary()

    while True:
        print("\n--- Session Inspection Menu ---")
        print("1. Inspect a session")
        print("2. Search sessions")
        print("3. Search sessions by risk")
        print("4. Search sessions by environment")
        print("5. Combined risk and environment search")
        print("6. Search sessions by deception level")
        print("7. Generate session investigation report")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            session_id = input("Enter attacker session ID: ").strip()
            inspect_session(session_id)

        elif choice == "2":
            prefix = input("Enter session ID prefix: ").strip()
            search_sessions(prefix)

        elif choice == "3":
            risk = input("Enter risk level (LOW/MEDIUM/HIGH): ").strip()
            search_sessions_by_risk(risk)

        elif choice == "4":
            environment = input(
                "Enter environment (LINUX/DATABASE/WEB SERVER): "
            ).strip()
            search_sessions_by_environment(environment)

        elif choice == "5":
            risk = input("Enter risk level (LOW/MEDIUM/HIGH): ").strip()
            environment = input(
                "Enter environment (LINUX/DATABASE/WEB SERVER): "
            ).strip()
            search_sessions_by_risk_and_environment(risk, environment)

        elif choice == "6":
            deception = input(
                "Enter deception level (BASIC/ENHANCED/ADVANCED): "
            ).strip()
            search_sessions_by_deception(deception)

        elif choice == "7":
            session_id = input("Enter attacker session ID: ").strip()
            generate_session_report(session_id)

        elif choice == "8":
            print("Session inspection finished.")
            break

        else:
            print("Invalid choice.")
