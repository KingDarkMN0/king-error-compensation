"""test_notifier.py — 12 isolated tests for notifier.py (v2.4.0).

stdlib only, no network, no actual notify-send calls in tests.
Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(__file__))
import notifier


class TestBuildLogEntry(unittest.TestCase):

    def test_returns_valid_json(self):
        line = notifier._build_log_entry("P1", "DB crash", "KEC Alert [P1]", "2026-12-25T00:00:00Z")
        obj = json.loads(line)
        self.assertEqual(obj["priority"], "P1")
        self.assertEqual(obj["message"], "DB crash")

    def test_contains_attribution(self):
        line = notifier._build_log_entry("P2", "rate-limit", "KEC", "2026-12-25T00:00:00Z")
        self.assertIn("KingDarkMN", line)

    def test_contains_timestamp(self):
        ts = "2026-12-25T10:30:00Z"
        line = notifier._build_log_entry("P1", "msg", "title", ts)
        obj = json.loads(line)
        self.assertEqual(obj["ts"], ts)


class TestWriteLog(unittest.TestCase):

    def test_creates_file_and_appends(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "alerts.log")
            notifier._write_log(path, "line1")
            notifier._write_log(path, "line2")
            with open(path) as fh:
                lines = fh.readlines()
            self.assertEqual(len(lines), 2)
            self.assertIn("line1", lines[0])

    def test_appends_newline(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "alerts.log")
            notifier._write_log(path, "hello")
            with open(path) as fh:
                content = fh.read()
            self.assertTrue(content.endswith("\n"))


class TestNotifyDryRun(unittest.TestCase):

    def test_dry_run_does_not_write_log(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "dry.log")
            result = notifier.notify("P1", "test message", log_path=path, dry_run=True)
            self.assertFalse(result["log_written"])
            self.assertFalse(os.path.exists(path))

    def test_dry_run_returns_dry_run_true(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "dry.log")
            result = notifier.notify("P1", "msg", log_path=path, dry_run=True)
            self.assertTrue(result["dry_run"])


class TestNotifyRealWrite(unittest.TestCase):

    def test_p1_writes_log(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "real.log")
            with patch("notifier._send_desktop_notification", return_value=False):
                result = notifier.notify("P1", "critical error!", log_path=path)
            self.assertTrue(result["log_written"])
            self.assertTrue(os.path.exists(path))

    def test_p2_writes_log_no_desktop(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "p2.log")
            result = notifier.notify("P2", "rate limit", log_path=path)
            self.assertTrue(result["log_written"])
            self.assertFalse(result["desktop_sent"])

    def test_p3_writes_log_no_desktop(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "p3.log")
            result = notifier.notify("P3", "minor warn", log_path=path)
            self.assertTrue(result["log_written"])
            self.assertFalse(result["desktop_sent"])

    def test_log_contains_valid_json(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "json.log")
            with patch("notifier._send_desktop_notification", return_value=False):
                notifier.notify("P1", "json test", log_path=path)
            with open(path) as fh:
                obj = json.loads(fh.readline())
            self.assertEqual(obj["priority"], "P1")
            self.assertEqual(obj["message"], "json test")

    def test_p1_attempts_desktop_notification(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "desktop.log")
            with patch("notifier._send_desktop_notification", return_value=True) as mock_send:
                result = notifier.notify("P1", "critical!", log_path=path)
            mock_send.assert_called_once()
            self.assertTrue(result["desktop_sent"])


class TestValidation(unittest.TestCase):

    def test_invalid_priority_raises(self):
        with self.assertRaises(ValueError):
            notifier.notify("P9", "msg", log_path="/tmp/x.log")

    def test_empty_message_raises(self):
        with self.assertRaises(ValueError):
            notifier.notify("P1", "", log_path="/tmp/x.log")

    def test_default_title_contains_priority(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "title.log")
            with patch("notifier._send_desktop_notification", return_value=False):
                notifier.notify("P1", "test", log_path=path)
            with open(path) as fh:
                obj = json.loads(fh.readline())
            self.assertIn("P1", obj["title"])


class TestMainCLI(unittest.TestCase):

    def test_main_dry_run_exit_zero(self):
        rc = notifier.main(["--priority", "P1", "--message", "test", "--dry-run"])
        self.assertEqual(rc, 0)

    def test_main_real_write_exit_zero(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "cli.log")
            with patch("notifier._send_desktop_notification", return_value=False):
                rc = notifier.main(["--priority", "P2", "--message", "cli test",
                                    "--log", path])
            self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
