
from pathlib import Path
import joblib

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# Folder containing this Python file
AI_DIR = Path(__file__).resolve().parent

# Example commands for training
training_data = [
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

commands = [item[0] for item in training_data]
labels = [item[1] for item in training_data]

# Split examples into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    commands,
    labels,
    test_size=0.25,
    random_state=42,
    stratify=labels
)

# Create the machine learning model
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        analyzer="char",
        ngram_range=(2, 4)
    )),
    ("classifier", LogisticRegression(
        max_iter=1000,
        random_state=42
    ))
])

# Train the model
model.fit(X_train, y_train)

# Test the model
predictions = model.predict(X_test)

print("\nADAPTIVE AI CLOUD HONEYPOT")
print("Machine Learning Training Results")
print("-" * 45)

print(classification_report(
    y_test,
    predictions,
    zero_division=0
))

# Save the trained model
model_path = AI_DIR / "threat_model.joblib"
joblib.dump(model, model_path)

print("Model saved successfully!")
print("Location:", model_path)

# Try an example prediction
example = "cat /etc/passwd"
prediction = model.predict([example])[0]

print("\nExample Command:", example)
print("Predicted Risk:", prediction)
