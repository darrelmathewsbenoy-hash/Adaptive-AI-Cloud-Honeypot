
# ADAPTIVE AI CLOUD HONEYPOT
# Security Rules for Hybrid Threat Detection

import shlex


def apply_security_rules(command, predicted_risk):
    """
    Apply security rules to a machine learning prediction.

    Returns:
        final_risk, reason
    """

    command = command.strip()

    try:
        parts = shlex.split(command)
    except ValueError:
        parts = command.split()

    if not parts:
        return predicted_risk, "Empty command"

    first_word = parts[0].lower()
    arguments = [part.lower() for part in parts[1:]]

    # HIGH: Netcat used to listen for connections
    if first_word in ("nc", "netcat", "ncat"):
        options = [
            arg for arg in arguments
            if arg.startswith("-") and not arg.startswith("--")
        ]

        if any("l" in option[1:] for option in options):
            return "HIGH", "Netcat listening command"

    # MEDIUM: Listing sensitive directories
    if first_word == "ls":
        sensitive_paths = (
            "/root",
            "/etc/ssh",
        )

        for argument in arguments:
            for path in sensitive_paths:
                if argument == path or argument.startswith(path + "/"):
                    if predicted_risk == "HIGH":
                        return "HIGH", "Preserved higher AI risk"

                    return "MEDIUM", "Sensitive directory listing"

    return predicted_risk, "AI prediction retained"
