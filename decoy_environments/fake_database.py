
# Fake Database Environment
# All data is simulated. No real database is accessed.

FAKE_TABLES = {
    "employees": [
        {"id": 1, "name": "Demo User A", "department": "IT"},
        {"id": 2, "name": "Demo User B", "department": "Sales"}
    ],
    "servers": [
        {"id": 1, "name": "demo-web-01", "status": "running"},
        {"id": 2, "name": "demo-db-01", "status": "running"}
    ]
}


def simulate_database(command):
    command = command.strip().lower().rstrip(";")

    if command.startswith(("mysql ", "mysql\t")) or command == "mysql":
        return (
            "Welcome to the simulated MySQL server.\n"
            "Server version: 8.0. Demo Honeypot\n"
            "Type 'show databases;' to explore."
        )

    if command == "show databases":
        return "Available databases:\n- company_db"

    if command == "use company_db":
        return "Database changed to company_db"

    if command == "show tables":
        return "Tables:\n- employees\n- servers"

    if command == "select * from employees":
        return str(FAKE_TABLES["employees"])

    if command == "select * from servers":
        return str(FAKE_TABLES["servers"])

    if command in ("exit", "quit"):
        return "Database session closed."

    return "Simulated database: Unknown or unsupported command."


if __name__ == "__main__":
    print("=" * 45)
    print("SIMULATED DATABASE SERVER")
    print("=" * 45)
    print("This is a local honeypot demonstration.")
    print("Type 'exit' to quit.\n")

    while True:
        command = input("mysql> ")

        if command.strip().lower() in ("exit", "quit"):
            print("Database session closed.")
            break

        print(simulate_database(command))
