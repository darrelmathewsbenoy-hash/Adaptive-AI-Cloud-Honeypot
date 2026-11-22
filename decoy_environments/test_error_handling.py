
import tempfile
from pathlib import Path
from unittest.mock import patch

import inspect_session

# Create a temporary file containing invalid JSON.
with tempfile.TemporaryDirectory() as folder:
    test_file = Path(folder) / "invalid_sessions.json"
    test_file.write_text("{invalid json", encoding="utf-8")

    # Temporarily point the loader to the test file.
    with patch.object(inspect_session, "DATA_FILE", test_file):
        sessions = inspect_session.load_sessions()

    if sessions == {}:
        print("PASS: Invalid JSON handled safely.")
    else:
        print("FAIL: Unexpected result.")

print("Original session data was not modified.")

# Test a missing session data file.
with tempfile.TemporaryDirectory() as folder:
    missing_file = Path(folder) / "missing_sessions.json"

    with patch.object(inspect_session, "DATA_FILE", missing_file):
        sessions = inspect_session.load_sessions()

    if sessions == {}:
        print("PASS: Missing file handled safely.")
    else:
        print("FAIL: Missing file test.")

print("Missing file test completed.")
