
# ADAPTIVE AI-POWERED CLOUD HONEYPOT
# AI Training Dataset
#
# This file contains training examples only.
# It does not train or save the AI model.

# Original training examples
training_data = [
    # LOW RISK
    ("whoami", "LOW"),
    ("pwd", "LOW"),
    ("ls", "LOW"),
    ("ls -la", "LOW"),
    ("date", "LOW"),
    ("hostname", "LOW"),
    ("echo hello", "LOW"),
    ("uptime", "LOW"),
    ("clear", "LOW"),
    ("exit", "LOW"),
    ("uname -a", "LOW"),
    ("id", "LOW"),

    # MEDIUM RISK
    ("cat /etc/passwd", "MEDIUM"),
    ("cat /etc/shadow", "MEDIUM"),
    ("find / -name config", "MEDIUM"),
    ("sudo -l", "MEDIUM"),
    ("su root", "MEDIUM"),
    ("chmod 777 file", "MEDIUM"),
    ("ps aux", "MEDIUM"),
    ("env", "MEDIUM"),
    ("printenv", "MEDIUM"),
    ("cat /etc/hosts", "MEDIUM"),
    ("find /home -type f", "MEDIUM"),
    ("ls /root", "MEDIUM"),

    # HIGH RISK
    ("wget http://example.com/file", "HIGH"),
    ("curl http://example.com/script", "HIGH"),
    ("nc -l 4444", "HIGH"),
    ("nmap 127.0.0.1", "HIGH"),
    ("wget http://example.org/test", "HIGH"),
    ("curl -O http://example.org/file", "HIGH"),
    ("nc 127.0.0.1 4444", "HIGH"),
    ("nmap -sV localhost", "HIGH"),
    ("python -m http.server 8000", "HIGH"),
    ("ssh root@192.0.2.10", "HIGH"),
    ("scp file user@192.0.2.10:/tmp", "HIGH"),
    ("curl -I http://example.com", "HIGH")
]


# Additional training examples
additional_training_data = [
    # LOW RISK
    ("whoami -a", "LOW"),
    ("pwd -P", "LOW"),
    ("ls -l", "LOW"),
    ("ls -lh", "LOW"),
    ("date -u", "LOW"),
    ("hostname -s", "LOW"),
    ("echo test", "LOW"),
    ("uptime -p", "LOW"),
    ("uname -r", "LOW"),
    ("id -u", "LOW"),

    # MEDIUM RISK
    ("cat /etc/group", "MEDIUM"),
    ("cat /etc/sudoers", "MEDIUM"),
    ("sudo -n -l", "MEDIUM"),
    ("find / -perm -4000", "MEDIUM"),
    ("chmod 777 /tmp/test", "MEDIUM"),
    ("chmod 777 backup.sh", "MEDIUM"),
    ("chmod -R 777 /tmp/data", "MEDIUM"),
    ("ls -la /root", "MEDIUM"),
    ("printenv PATH", "MEDIUM"),
    ("cat /root/.bash_history", "MEDIUM"),

    # HIGH RISK
    ("nmap -sV 192.0.2.10", "HIGH"),
    ("nmap -sS 192.0.2.20", "HIGH"),
    ("nmap -A 127.0.0.1", "HIGH"),
    ("nmap -p 22 localhost", "HIGH"),
    ("nc -lvnp 4444", "HIGH"),
    ("nc 192.0.2.10 4444", "HIGH"),
    ("curl http://example.org/payload.sh", "HIGH"),
    ("wget http://example.org/script.sh", "HIGH"),
    ("python3 -m http.server 9000", "HIGH"),
    ("ssh root@192.0.2.20", "HIGH")
]

training_data.extend(additional_training_data)


# Reliability improvement examples
reliability_training_data = [
    # MEDIUM RISK: Administrative permission checks
    ("sudo -l -n", "MEDIUM"),
    ("sudo -ll", "MEDIUM"),
    ("sudo -U root -l", "MEDIUM"),
    ("sudo --list", "MEDIUM"),
    ("sudo -k -l", "MEDIUM"),
    ("sudo -n --list", "MEDIUM"),

    # LOW RISK: Session-ending commands
    ("exit 0", "LOW"),
    ("exit 1", "LOW"),
    ("logout", "LOW"),
    ("quit", "LOW"),
    ("exit 2", "LOW"),
    ("logout now", "LOW")
]

training_data.extend(reliability_training_data)
