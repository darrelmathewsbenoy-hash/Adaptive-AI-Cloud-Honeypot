
from cowrie.shell.command import HoneyPotCommand


class Command_mysql(HoneyPotCommand):

    def start(self):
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

        if command == "show databases":
            self.write("Available databases:\n- company_db\n")

        elif command == "use company_db":
            self.write("Database changed to company_db\n")

        elif command == "show tables":
            self.write("Tables:\n- employees\n- servers\n")

        elif command == "select * from employees":
            self.write(
                "1 | Demo User A | IT\n"
                "2 | Demo User B | Sales\n"
            )

        elif command == "select * from servers":
            self.write(
                "1 | demo-web-01 | running\n"
                "2 | demo-db-01 | running\n"
            )

        else:
            self.write("ERROR: Unsupported simulated SQL command.\n")

        self.write("\nmysql> ")


commands = {
    "mysql": Command_mysql,
    "/usr/bin/mysql": Command_mysql,
}
