
from urllib.parse import urlparse

from cowrie.shell.command import HoneyPotCommand
from cowrie.commands.adaptive_decision import (
    get_session_environment,
    get_session_deception_level,
)


class Command_fake_curl(HoneyPotCommand):

    def start(self):
        if not self.args:
            self.write("curl: no URL specified\n")
            self.exit(2)
            return

        transport = self.protocol.getProtoTransport()
        session_id = transport.transportId

        previous_environment = get_session_environment(session_id)
        deception_level = get_session_deception_level(session_id)

        if deception_level == "ADVANCED":
            self.write("Connecting to restricted administration server...\n")
        elif deception_level == "ENHANCED":
            self.write("Connecting to internal company web server...\n")
        elif previous_environment == "DATABASE":
            self.write("Connecting to database administration portal...\n")
        elif previous_environment == "WEB SERVER":
            self.write("Connecting to internal web service...\n")
        else:
            self.write("Connecting to company web server...\n")

        url = self.args[0]

        if "://" not in url:
            url = "http://" + url

        try:
            parsed = urlparse(url)
            hostname = parsed.hostname
            path = parsed.path or "/"
        except ValueError:
            self.write("curl: invalid URL\n")
            self.exit(3)
            return

        # This command never makes real network requests.
        if hostname not in ("localhost", "127.0.0.1"):
            self.write("curl: simulated connection unavailable\n")
            self.exit(7)
            return

        if path == "/":
            self.write(
                "<html>\n"
                "<head><title>Company Portal</title></head>\n"
                "<body>\n"
                "<h1>Welcome to Company Portal</h1>\n"
                "<p>Internal company web server</p>\n"
                "</body>\n"
                "</html>\n"
            )

        elif path == "/admin":

            if deception_level == "ADVANCED":
                self.write(
                    "<html>\n"
                    "<head><title>Infrastructure Control</title></head>\n"
                    "<body>\n"
                    "<h1>Restricted Infrastructure Dashboard</h1>\n"
                    "<p>Access Level: Administrator</p>\n"
                    "<p>Environment: Production Simulation</p>\n"
                    "<h2>Managed Servers</h2>\n"
                    "<ul>\n"
                    "<li>demo-web-01 - Online</li>\n"
                    "<li>demo-db-01 - Online</li>\n"
                    "<li>demo-backup-01 - Standby</li>\n"
                    "</ul>\n"
                    "<p>Security Monitoring: Enabled</p>\n"
                    "</body>\n"
                    "</html>\n"
                )

            elif deception_level == "ENHANCED":
                self.write(
                    "<html>\n"
                    "<head><title>Employee Administration</title></head>\n"
                    "<body>\n"
                    "<h1>Internal Employee Administration Portal</h1>\n"
                    "<p>Department: IT Operations</p>\n"
                    "<h2>Available Services</h2>\n"
                    "<ul>\n"
                    "<li>Employee Directory</li>\n"
                    "<li>Server Status</li>\n"
                    "<li>Database Management</li>\n"
                    "</ul>\n"
                    "</body>\n"
                    "</html>\n"
                )

            else:
                self.write(
                    "<html>\n"
                    "<head><title>Admin Login</title></head>\n"
                    "<body>\n"
                    "<h1>Company Administrator Login</h1>\n"
                    "<form>\n"
                    "Username: <input name='username'>\n"
                    "Password: <input type='password' name='password'>\n"
                    "</form>\n"
                    "</body>\n"
                    "</html>\n"
                )

        elif path == "/config":
            self.write(
                "# Simulated server configuration\n"
                "server_name=demo-web-01\n"
                "environment=development\n"
                "database=company_db\n"
                "debug=false\n"
            )

        else:
            self.write(
                "<html><h1>404 Not Found</h1></html>\n"
            )

        self.exit()


commands = {
    "curl": Command_fake_curl,
    "/usr/bin/curl": Command_fake_curl,
}
