
from cowrie.shell.command import HoneyPotCommand
from cowrie.commands.adaptive_decision import (
    select_environment,
    get_session_environment,
    get_session_deception_level,
)


class Command_mysql(HoneyPotCommand):

    def start(self):
        transport = self.protocol.getProtoTransport()
        session_id = transport.transportId

        previous_environment = get_session_environment(session_id)
        environment = select_environment("mysql")

        self.session_id = session_id
        self.current_database = "company_db"

        if previous_environment == "WEB SERVER":
            self.write("Connecting to the company portal database...\n")
        elif previous_environment == "DATABASE":
            self.write("Reconnecting to the database service...\n")
        else:
            self.write("Connecting to the database service...\n")

        if environment != "DATABASE":
            self.write("mysql: simulated database service unavailable\n")
            self.exit()
            return

        self.write(
            "Welcome to the simulated MySQL server.\n"
            "Server version: 8.0 Demo Honeypot\n\n"
        )
        self.write("mysql> ")

    def lineReceived(self, line):
        # Record SQL commands in Cowrie's logs
        self.protocol.events.dispatch(
            "cowrie.command.input",
            "INPUT (%(realm)s): %(input)s",
            realm="mysql",
            input=line,
        )

        command = line.strip().lower().rstrip(";")

        if command in ("exit", "quit", "\\q"):
            self.write("Bye\n")
            self.exit()
            return

        # Read the latest AI-selected deception level
        deception_level = get_session_deception_level(self.session_id)

        databases = ["company_db"]

        if deception_level in ("ENHANCED", "ADVANCED"):
            databases.append("employee_db")

        if deception_level == "ADVANCED":
            databases.append("infrastructure_db")

        if command == "show databases":
            self.write("Available databases:\n")
            for database in databases:
                self.write(f"- {database}\n")

        elif command.startswith("use "):
            database = command[4:].strip()

            if database in databases:
                self.current_database = database
                self.write(f"Database changed to {database}\n")
            else:
                self.write(f"ERROR 1049: Unknown database '{database}'\n")

        elif command == "show tables":
            if self.current_database == "company_db":
                self.write(
                    "Tables:\n"
                    "- employees\n"
                    "- servers\n"
                )

            elif self.current_database == "employee_db":
                self.write(
                    "Tables:\n"
                    "- departments\n"
                    "- staff_directory\n"
                )

            elif self.current_database == "infrastructure_db":
                self.write(
                    "Tables:\n"
                    "- cloud_servers\n"
                    "- backup_status\n"
                )

        elif command == "select * from employees":
            if self.current_database == "company_db":
                self.write(
                    "1 | Demo User A | IT\n"
                    "2 | Demo User B | Sales\n"
                )
            else:
                self.write("ERROR 1146: Table does not exist\n")

        elif command == "select * from servers":
            if self.current_database == "company_db":
                self.write(
                    "1 | demo-web-01 | running\n"
                    "2 | demo-db-01 | running\n"
                )
            else:
                self.write("ERROR 1146: Table does not exist\n")

        elif command == "select * from departments":
            if self.current_database == "employee_db":
                self.write(
                    "1 | IT Operations\n"
                    "2 | Human Resources\n"
                    "3 | Finance\n"
                )
            else:
                self.write("ERROR 1146: Table does not exist\n")

        elif command == "select * from staff_directory":
            if self.current_database == "employee_db":
                self.write(
                    "1 | Demo Employee A | Administrator\n"
                    "2 | Demo Employee B | Analyst\n"
                )
            else:
                self.write("ERROR 1146: Table does not exist\n")

        elif command == "select * from cloud_servers":
            if self.current_database == "infrastructure_db":
                self.write(
                    "1 | demo-web-01 | running\n"
                    "2 | demo-db-01 | running\n"
                    "3 | demo-backup-01 | standby\n"
                )
            else:
                self.write("ERROR 1146: Table does not exist\n")

        elif command == "select * from backup_status":
            if self.current_database == "infrastructure_db":
                self.write(
                    "1 | demo-backup-01 | completed\n"
                    "2 | demo-db-01 | scheduled\n"
                )
            else:
                self.write("ERROR 1146: Table does not exist\n")

        else:
            self.write("ERROR: Unsupported simulated SQL command.\n")

        self.write("\nmysql> ")


commands = {
    "mysql": Command_mysql,
    "/usr/bin/mysql": Command_mysql,
}
