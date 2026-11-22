
from pathlib import Path
import joblib
from evaluation_data import evaluation_data
from fixed_test_data import fixed_test_data
from training_data import training_data

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# Folder containing this Python file
AI_DIR = Path(__file__).resolve().parent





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

print("\nINDIVIDUAL TEST PREDICTIONS")
print("-" * 60)

for command, actual, predicted in zip(X_test, y_test, predictions):
    status = "CORRECT" if actual == predicted else "INCORRECT"

    print(f"Command: {command}")
    print(f"Actual Risk: {actual}")
    print(f"Predicted Risk: {predicted}")
    print(f"Result: {status}")
    print("-" * 60)


print("\nADAPTIVE AI CLOUD HONEYPOT")
print("Machine Learning Training Results")
print("-" * 45)

print(classification_report(
    y_test,
    predictions,
    zero_division=0
))


# Evaluate the model using separate, unseen commands
eval_commands = [item[0] for item in evaluation_data]
eval_labels = [item[1] for item in evaluation_data]

eval_predictions = model.predict(eval_commands)

print("\nSEPARATE EVALUATION RESULTS")
print("-" * 45)

print(classification_report(
    eval_labels,
    eval_predictions,
    zero_division=0
))

print("\nINDIVIDUAL EVALUATION PREDICTIONS")
print("-" * 45)

for command, actual, predicted in zip(
    eval_commands, eval_labels, eval_predictions
):
    status = "CORRECT" if actual == predicted else "INCORRECT"

    print(f"{command}")
    print(f"Expected: {actual} | Predicted: {predicted} | {status}")
    print("-" * 45)

# Fixed test evaluation
fixed_commands = [item[0] for item in fixed_test_data]
fixed_labels = [item[1] for item in fixed_test_data]

fixed_predictions = model.predict(fixed_commands)

print("\nFIXED TEST SET RESULTS")
print("-" * 45)

print(classification_report(
    fixed_labels,
    fixed_predictions,
    zero_division=0
))

print("\nFIXED TEST INDIVIDUAL PREDICTIONS")
print("-" * 45)

for command, actual, predicted in zip(
    fixed_commands, fixed_labels, fixed_predictions
):
    status = "CORRECT" if actual == predicted else "INCORRECT"

    print(f"Command: {command}")
    print(f"Expected: {actual}")
    print(f"Predicted: {predicted}")
    print(f"Result: {status}")
    print("-" * 45)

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
