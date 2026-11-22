"""Offline regression checks for the project's hybrid risk and deception logic.

Run from repository root: python -m unittest discover -s tests -v
No Docker, Flask server, or AWS account required.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ai_engine"))
sys.path.insert(0, str(ROOT))

from security_rules import apply_security_rules
from adaptive_engine import select_environment, select_deception_level
from decoy_environments import session_manager


class HybridRiskTests(unittest.TestCase):
    def test_netcat_listener_is_high(self):
        self.assertEqual(apply_security_rules("nc -lvnp 7777", "MEDIUM")[0], "HIGH")

    def test_sensitive_directory_is_medium(self):
        self.assertEqual(apply_security_rules("ls -lah /root", "LOW")[0], "MEDIUM")

    def test_preserve_higher_ai_risk(self):
        self.assertEqual(apply_security_rules("ls /etc/ssh", "HIGH")[0], "HIGH")

    def test_regular_command_remains_low(self):
        self.assertEqual(apply_security_rules("whoami", "LOW")[0], "LOW")

    def test_environment_selection(self):
        self.assertEqual(select_environment("mysql"), "DATABASE")
        self.assertEqual(select_environment("SHOW DATABASES;"), "DATABASE")
        self.assertEqual(select_environment("curl http://example.com"), "WEB SERVER")
        self.assertEqual(select_environment("uname -a"), "LINUX")
        self.assertIsNone(select_environment("exit"))

    def test_deception_levels(self):
        self.assertEqual(select_deception_level("HIGH"), "ADVANCED")
        self.assertEqual(select_deception_level("MEDIUM"), "ENHANCED")
        self.assertEqual(select_deception_level("LOW"), "BASIC")

    def test_session_deception_never_downgrades(self):
        from tempfile import TemporaryDirectory
        from unittest.mock import patch

        with TemporaryDirectory() as directory:
            with patch.object(session_manager, "SESSION_FILE", Path(directory) / "sessions.json"):
                session_manager.update_session("test-session", "LINUX", "HIGH", "nc -lvnp 7777", "ADVANCED")
                session_manager.update_session("test-session", "DATABASE", "LOW", "mysql", "BASIC")
                saved = session_manager.get_session("test-session")
                self.assertEqual(saved["deception_level"], "ADVANCED")
                self.assertEqual(saved["environment"], "DATABASE")


if __name__ == "__main__":
    unittest.main()
