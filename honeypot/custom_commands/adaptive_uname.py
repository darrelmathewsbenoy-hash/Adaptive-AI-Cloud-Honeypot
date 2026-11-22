
from cowrie.shell.command import HoneyPotCommand
from cowrie.commands.adaptive_decision import get_session_deception_level


class Command_adaptive_uname(HoneyPotCommand):

    def start(self):
        transport = self.protocol.getProtoTransport()
        session_id = transport.transportId

        deception_level = get_session_deception_level(session_id)

        if self.args and self.args not in (["-a"], ["--all"]):
            self.write("uname: unsupported simulated option\n")
            self.exit(1)
            return

        if deception_level == "ADVANCED":
            hostname = "infra-control-01"
            kernel = "5.15.0-91-generic"
            description = "Restricted Infrastructure Server"

        elif deception_level == "ENHANCED":
            hostname = "company-app-01"
            kernel = "5.15.0-86-generic"
            description = "Internal Company Application Server"

        else:
            hostname = "demo-linux-01"
            kernel = "5.15.0-76-generic"
            description = "Standard Linux Server"

        if self.args:
            self.write(
                f"Linux {hostname} {kernel} "
                f"#1 SMP x86_64 GNU/Linux\n"
            )
        else:
            self.write("Linux\n")

        self.exit()


commands = {
    "uname": Command_adaptive_uname,
    "/bin/uname": Command_adaptive_uname,
}
