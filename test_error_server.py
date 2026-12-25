"""Isolated unit tests for error_server.py — v2.2.0.

Tests run without spawning a real daemon or touching the network.
33 tests across 18 classes cover: constants, server init, stop flag,
missing log, no new lines, P1 detection, P1 alert output, ledger writes,
deduplication, custom ledger, sha8, CLI parser, status report JSON,
P2 without alert, incremental polling, run() quick stop, _load_seen_fps,
multiple distinct P1 lines.

Run:
    python3 -m pytest test_error_server.py -v
    # or
    python3 -m unittest test_error_server -v

— KingDarkMN 🧛
"""
from __future__ import annotations

import datetime
import json
import os
import sys
import tempfile
import time
import unittest
from io import StringIO
from unittest.mock import patch

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import error_server
from error_server import (
    ATTRIBUTION, SAFETY_BANNER, VERSION,
    ErrorServer,
    _append_to_ledger, _build_parser, _load_seen_fps,
    _run_detect_with_custom_ledger, _sha8,
)


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def _tmp_log(lines=None):
    fd, path = tempfile.mkstemp(suffix=".log", prefix="kec_test_")
    os.close(fd)
    if lines:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
    return path


def _tmp_ledger():
    fd, path = tempfile.mkstemp(suffix=".jsonl", prefix="kec_ledger_")
    os.close(fd)
    return path


def _read_ledger(path):
    if not os.path.isfile(path):
        return []
    entries = []
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                entries.append(json.loads(line))
    return entries


# ---------------------------------------------------------------------------
# Test 01 — constants
# ---------------------------------------------------------------------------
class Test01Constants(unittest.TestCase):
    def test_version_is_220(self):
        self.assertEqual(VERSION, "2.2.0")

    def test_attribution_contains_kingdarkmn(self):
        self.assertIn("KingDarkMN", ATTRIBUTION)

    def test_safety_banner_mentions_stdlib(self):
        self.assertIn("stdlib", SAFETY_BANNER.lower())

    def test_safety_banner_mentions_human_review(self):
        self.assertIn("Human review", SAFETY_BANNER)


# ---------------------------------------------------------------------------
# Test 02 — ErrorServer init
# ---------------------------------------------------------------------------
class Test02ServerInit(unittest.TestCase):
    def setUp(self):
        self.log = _tmp_log(["normal"])
        self.ledger = _tmp_ledger()

    def tearDown(self):
        for p in (self.log, self.ledger):
            try: os.unlink(p)
            except OSError: pass

    def test_log_path_is_absolute(self):
        srv = ErrorServer(log_path=self.log, ledger_path=self.ledger)
        self.assertTrue(os.path.isabs(srv.log_path))

    def test_ledger_path_stored(self):
        srv = ErrorServer(log_path=self.log, ledger_path=self.ledger)
        self.assertEqual(srv.ledger_path, os.path.abspath(self.ledger))

    def test_default_ledger_path_next_to_log(self):
        srv = ErrorServer(log_path=self.log)
        self.assertEqual(os.path.dirname(srv.ledger_path),
                         os.path.dirname(os.path.abspath(self.log)))
        self.assertTrue(srv.ledger_path.endswith("ledger.jsonl"))

    def test_interval_stored(self):
        srv = ErrorServer(log_path=self.log, interval=60)
        self.assertEqual(srv.interval, 60)

    def test_minimum_interval_is_one(self):
        srv = ErrorServer(log_path=self.log, interval=0)
        self.assertGreaterEqual(srv.interval, 1)

    def test_initial_stopped_is_false(self):
        srv = ErrorServer(log_path=self.log)
        self.assertFalse(srv.stopped)


# ---------------------------------------------------------------------------
# Test 03 — stop()
# ---------------------------------------------------------------------------
class Test03StopFlag(unittest.TestCase):
    def test_stop_sets_flag(self):
        log = _tmp_log(["ok"])
        try:
            srv = ErrorServer(log_path=log, interval=1)
            self.assertFalse(srv.stopped)
            srv.stop()
            self.assertTrue(srv.stopped)
        finally:
            os.unlink(log)


# ---------------------------------------------------------------------------
# Test 04 — _poll_once: missing log
# ---------------------------------------------------------------------------
class Test04PollMissingLog(unittest.TestCase):
    def test_error_logged_when_log_absent(self):
        srv = ErrorServer(log_path="/nonexistent/path/to/fake.log")
        summary = srv._poll_once()
        self.assertEqual(summary.get("error"), "log_file_not_found")


# ---------------------------------------------------------------------------
# Test 05 — _poll_once: no new lines
# ---------------------------------------------------------------------------
class Test05PollNoNewLines(unittest.TestCase):
    def test_zero_new_lines_on_first_empty_poll(self):
        log = _tmp_log([])
        ledger = _tmp_ledger()
        try:
            srv = ErrorServer(log_path=log, ledger_path=ledger)
            summary = srv._poll_once()
            self.assertEqual(summary["new_lines"], 0)
        finally:
            os.unlink(log); os.unlink(ledger)


# ---------------------------------------------------------------------------
# Test 06 — _poll_once detects P1 and writes ledger
# ---------------------------------------------------------------------------
class Test06PollDetectsP1(unittest.TestCase):
    def test_p1_crash_line_detected(self):
        log = _tmp_log(["2026-12-25 segmentation fault detected in worker"])
        ledger = _tmp_ledger()
        try:
            srv = ErrorServer(log_path=log, ledger_path=ledger)
            with patch("builtins.print"):
                summary = srv._poll_once()
            self.assertGreater(summary["new_findings"], 0)
            self.assertGreater(summary["p1_count"], 0)
        finally:
            os.unlink(log); os.unlink(ledger)


# ---------------------------------------------------------------------------
# Test 07 — P1 alert printer
# ---------------------------------------------------------------------------
class Test07P1AlertPrinter(unittest.TestCase):
    def test_p1_alert_contains_emoji(self):
        finding = {
            "ts": "2026-12-25T12:00:00Z", "priority": "P1",
            "pattern": "crash", "line_no": 1,
            "excerpt": "segfault", "fingerprint": "abc12345",
        }
        buf = StringIO()
        with patch("sys.stdout", buf):
            error_server._print_p1_alert(finding)
        output = buf.getvalue()
        self.assertIn("\U0001f6a8", output)
        self.assertIn("P1-ALERT", output)
        self.assertIn("crash", output)


# ---------------------------------------------------------------------------
# Test 08 — _append_to_ledger
# ---------------------------------------------------------------------------
class Test08AppendLedger(unittest.TestCase):
    def test_entries_written_as_jsonl(self):
        ledger = _tmp_ledger()
        try:
            entries = [
                {"ts": "2026-12-25T00:00:00Z", "priority": "P2", "fingerprint": "aa001122"},
                {"ts": "2026-12-25T00:01:00Z", "priority": "P1", "fingerprint": "bb334455"},
            ]
            _append_to_ledger(ledger, entries)
            written = _read_ledger(ledger)
            self.assertEqual(len(written), 2)
            self.assertEqual(written[0]["priority"], "P2")
            self.assertEqual(written[1]["fingerprint"], "bb334455")
        finally:
            os.unlink(ledger)


# ---------------------------------------------------------------------------
# Test 09 — deduplication
# ---------------------------------------------------------------------------
class Test09Deduplication(unittest.TestCase):
    def test_known_fingerprint_not_re_added(self):
        log = _tmp_log(["segmentation fault detected", "segmentation fault detected"])
        ledger = _tmp_ledger()
        try:
            srv = ErrorServer(log_path=log, ledger_path=ledger)
            with patch("builtins.print"):
                srv._poll_once()
            count_first = len(_read_ledger(ledger))
            with patch("builtins.print"):
                srv._poll_once()
            count_second = len(_read_ledger(ledger))
            self.assertEqual(count_first, count_second)
        finally:
            os.unlink(log); os.unlink(ledger)


# ---------------------------------------------------------------------------
# Test 10 — custom ledger path
# ---------------------------------------------------------------------------
class Test10CustomLedger(unittest.TestCase):
    def test_p1_in_custom_ledger(self):
        log = _tmp_log(["FATAL ERROR: database corrupt"])
        ledger = _tmp_ledger()
        try:
            with open(log, "r") as fh:
                all_lines = fh.readlines()
            findings = _run_detect_with_custom_ledger(all_lines, 0, log, ledger)
            self.assertTrue(any(f["priority"] == "P1" for f in findings))
            entries = _read_ledger(ledger)
            self.assertGreater(len(entries), 0)
        finally:
            os.unlink(log); os.unlink(ledger)


# ---------------------------------------------------------------------------
# Test 11 — _sha8
# ---------------------------------------------------------------------------
class Test11Sha8(unittest.TestCase):
    def test_sha8_length(self):
        self.assertEqual(len(_sha8("any text")), 8)

    def test_sha8_is_hex(self):
        int(_sha8("text"), 16)

    def test_sha8_deterministic(self):
        self.assertEqual(_sha8("hello"), _sha8("hello"))

    def test_sha8_different_inputs(self):
        self.assertNotEqual(_sha8("hello"), _sha8("world"))


# ---------------------------------------------------------------------------
# Test 12 — CLI parser
# ---------------------------------------------------------------------------
class Test12CLIParser(unittest.TestCase):
    def test_missing_log_raises(self):
        parser = _build_parser()
        with self.assertRaises(SystemExit):
            parser.parse_args([])

    def test_log_flag_parsed(self):
        parser = _build_parser()
        args = parser.parse_args(["--log", "/tmp/test.log"])
        self.assertEqual(args.log, "/tmp/test.log")

    def test_interval_default_is_30(self):
        args = _build_parser().parse_args(["--log", "/tmp/x.log"])
        self.assertEqual(args.interval, 30)

    def test_custom_interval_parsed(self):
        args = _build_parser().parse_args(["--log", "/tmp/x.log", "--interval", "60"])
        self.assertEqual(args.interval, 60)

    def test_custom_ledger_parsed(self):
        args = _build_parser().parse_args(["--log", "/tmp/x.log", "--ledger", "/tmp/my.jsonl"])
        self.assertEqual(args.ledger, "/tmp/my.jsonl")


# ---------------------------------------------------------------------------
# Test 13 — _print_report outputs valid JSON
# ---------------------------------------------------------------------------
class Test13PrintReport(unittest.TestCase):
    def test_report_is_valid_json(self):
        log = _tmp_log(["normal"])
        try:
            srv = ErrorServer(log_path=log)
            srv._start_ts = datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z"
            buf = StringIO()
            with patch("sys.stdout", buf):
                srv._print_report()
            data = json.loads(buf.getvalue())
            self.assertEqual(data["event"], "status_report")
            self.assertIn("log_path", data)
            self.assertIn("interval_s", data)
            self.assertIn("server_version", data)
        finally:
            os.unlink(log)


# ---------------------------------------------------------------------------
# Test 14 — P2 line: no P1 alert
# ---------------------------------------------------------------------------
class Test14P2NoAlert(unittest.TestCase):
    def test_p2_rate_limit_no_p1_alert(self):
        log = _tmp_log(["ERROR 429 too many requests — retry after 60s"])
        ledger = _tmp_ledger()
        try:
            srv = ErrorServer(log_path=log, ledger_path=ledger)
            printed = []
            with patch("builtins.print", side_effect=lambda *a, **kw: printed.append(str(a))):
                summary = srv._poll_once()
            p1_alerts = [s for s in printed if "P1-ALERT" in s]
            self.assertEqual(len(p1_alerts), 0)
            self.assertGreater(summary["new_findings"], 0)
            self.assertEqual(summary["p1_count"], 0)
        finally:
            os.unlink(log); os.unlink(ledger)


# ---------------------------------------------------------------------------
# Test 15 — incremental polling
# ---------------------------------------------------------------------------
class Test15IncrementalPoll(unittest.TestCase):
    def test_only_new_lines_processed(self):
        log = _tmp_log(["normal info line"])
        ledger = _tmp_ledger()
        try:
            srv = ErrorServer(log_path=log, ledger_path=ledger)
            with patch("builtins.print"):
                s1 = srv._poll_once()
            self.assertEqual(s1["new_lines"], 1)

            with open(log, "a") as fh:
                fh.write("FATAL: segmentation fault in process\n")

            with patch("builtins.print"):
                s2 = srv._poll_once()
            self.assertEqual(s2["new_lines"], 1)
            self.assertGreater(s2["p1_count"], 0)
        finally:
            os.unlink(log); os.unlink(ledger)


# ---------------------------------------------------------------------------
# Test 16 — run() stops immediately when pre-stopped
# ---------------------------------------------------------------------------
class Test16RunStopsImmediately(unittest.TestCase):
    def test_run_exits_quickly_when_stopped(self):
        log = _tmp_log(["normal"])
        ledger = _tmp_ledger()
        try:
            srv = ErrorServer(log_path=log, ledger_path=ledger, interval=60)
            srv.stop()
            start = time.monotonic()
            with patch("builtins.print"):
                srv.run()
            self.assertLess(time.monotonic() - start, 5.0)
        finally:
            os.unlink(log); os.unlink(ledger)


# ---------------------------------------------------------------------------
# Test 17 — _load_seen_fps with missing file
# ---------------------------------------------------------------------------
class Test17LoadSeenFpsMissing(unittest.TestCase):
    def test_empty_set_for_missing_file(self):
        fps = _load_seen_fps("/nonexistent/path/ledger.jsonl")
        self.assertIsInstance(fps, set)
        self.assertEqual(len(fps), 0)


# ---------------------------------------------------------------------------
# Test 18 — multiple distinct P1 lines
# ---------------------------------------------------------------------------
class Test18MultipleP1Lines(unittest.TestCase):
    def test_two_different_p1_lines_two_entries(self):
        log = _tmp_log([
            "segmentation fault in worker A",
            "kernel panic: out-of-memory kill triggered",
        ])
        ledger = _tmp_ledger()
        try:
            srv = ErrorServer(log_path=log, ledger_path=ledger)
            with patch("builtins.print"):
                srv._poll_once()
            entries = _read_ledger(ledger)
            p1_entries = [e for e in entries if e.get("priority") == "P1"]
            self.assertGreaterEqual(len(p1_entries), 2)
        finally:
            os.unlink(log); os.unlink(ledger)


if __name__ == "__main__":
    unittest.main()
