
from pathlib import Path
import joblib

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

from fixed_test_data import fixed_test_data

AI_DIR = Path(__file__).resolve().parent

# Load the current saved model
current_model = joblib.load(AI_DIR / "threat_model.joblib")

# Compare predictions on the same fixed test commands
commands = [item[0] for item in fixed_test_data]
labels = [item[1] for item in fixed_test_data]

predictions = current_model.predict(commands)

print("\nCURRENT MODEL RESULTS")
print("-" * 45)
print("Accuracy:", round(accuracy_score(labels, predictions) * 100, 2), "%")

print(classification_report(
    labels,
    predictions,
    zero_division=0
))

# Train an alternative model using longer character patterns.
# Use the same training split as train_model.py.

from training_data import training_data
from sklearn.model_selection import train_test_split

all_commands = [item[0] for item in training_data]
all_labels = [item[1] for item in training_data]

X_train, X_test, y_train, y_test = train_test_split(
    all_commands,
    all_labels,
    test_size=0.25,
    random_state=42,
    stratify=all_labels
)

alternative_model = Pipeline([
    ("tfidf", TfidfVectorizer(
        analyzer="char",
        ngram_range=(2, 6)
    )),
    ("classifier", LogisticRegression(
        max_iter=1000,
        random_state=42
    ))
])

alternative_model.fit(X_train, y_train)

alternative_predictions = alternative_model.predict(commands)

print("\nALTERNATIVE MODEL RESULTS")
print("-" * 45)

print(
    "Accuracy:",
    round(accuracy_score(labels, alternative_predictions) * 100, 2),
    "%"
)

print(classification_report(
    labels,
    alternative_predictions,
    zero_division=0
))

print("\nMODEL COMPARISON")
print("-" * 45)

current_accuracy = accuracy_score(labels, predictions)
alternative_accuracy = accuracy_score(labels, alternative_predictions)

print("Current model:", round(current_accuracy * 100, 2), "%")
print("Alternative model:", round(alternative_accuracy * 100, 2), "%")

# Compare both models on the separate evaluation dataset
from evaluation_data import evaluation_data

eval_commands = [item[0] for item in evaluation_data]
eval_labels = [item[1] for item in evaluation_data]

current_eval_predictions = current_model.predict(eval_commands)
alternative_eval_predictions = alternative_model.predict(eval_commands)

current_eval_accuracy = accuracy_score(
    eval_labels,
    current_eval_predictions
)

alternative_eval_accuracy = accuracy_score(
    eval_labels,
    alternative_eval_predictions
)

print("\nSEPARATE EVALUATION COMPARISON")
print("-" * 45)

print(
    "Current model:",
    round(current_eval_accuracy * 100, 2),
    "%"
)

print(
    "Alternative model:",
    round(alternative_eval_accuracy * 100, 2),
    "%"
)

print("\nINDIVIDUAL EVALUATION COMPARISON")
print("-" * 45)

for command, actual, current, alternative in zip(
    eval_commands,
    eval_labels,
    current_eval_predictions,
    alternative_eval_predictions
):
    print("Command:", command)
    print("Expected:", actual)
    print("Current model:", current)
    print("Alternative model:", alternative)
    print("-" * 45)

# Test the current AI model on additional commands
from realistic_test_data import realistic_test_data

realistic_commands = [item[0] for item in realistic_test_data]
realistic_labels = [item[1] for item in realistic_test_data]

realistic_predictions = current_model.predict(realistic_commands)

print("\nREALISTIC COMMAND TEST RESULTS")
print("-" * 45)

print(classification_report(
    realistic_labels,
    realistic_predictions,
    zero_division=0
))

print("\nINDIVIDUAL REALISTIC COMMAND PREDICTIONS")
print("-" * 45)

for command, actual, predicted in zip(
    realistic_commands,
    realistic_labels,
    realistic_predictions
):
    status = "CORRECT" if actual == predicted else "INCORRECT"

    print("Command:", command)
    print("Expected:", actual)
    print("Predicted:", predicted)
    print("Result:", status)
    print("-" * 45)
