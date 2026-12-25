"""test_auto_resolve.py — 13 isolated tests for auto_resolve.py (v2.4.0).

stdlib only, no network.
Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation
"""
from __future__ import annotations

import datetime
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import auto_resolve


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

def _past_ts(days: int) -> str:
    dt = datetime.datetime.utcnow() - datetime.timedelta(days=days)
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def _make_ledger(entries: list[dict], *, tmp_dir: str) -> str:
    path = os.path.join(tmp_dir, "ledger.jsonl")
    with open(path, "w", encoding="utf-8") as fh:
        for e in entries:
            fh.write(json.dumps(e) + "\n")
    return path


def _read_entries(path: str) -> list[dict]:
    rows = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return rows


_P1_OLD = {
    "ts": _past_ts(10), "priority": "P1",
    "category": "db-error", "description": "Critical DB crash.",
    "fingerprint": "aabbccdd", "resolved": False,
}
_P2_OLD = {
    "ts": _past_ts(10), "priority": "P2",
    "category": "rate-limit", "description": "HTTP 429 from provider.",
    "fingerprint": "11223344", "resolved": False,
}
_P3_OLD = {
    "ts": _past_ts(10), "priority": "P3",
    "category": "deprecation", "description": "Deprecated endpoint used.",
    "fingerprint": "55667788", "resolved": False,
}
_P2_RECENT = {
    "ts": _past_ts(1), "priority": "P2",
    "category": "rate-limit", "description": "Very recent 429.",
    "fingerprint": "99aabbcc", "resolved": False,
}
_P2_ALREADY_RESOLVED = {
    "ts": _past_ts(10), "priority": "P2",
    "category": "timeout", "description": "Already resolved timeout.",
    "fingerprint": "ddeeff00", "resolved": True,
}


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

class TestIsEligible(unittest.TestCase):

    def _cutoff(self, days: int = 7) -> datetime.datetime:
        return datetime.datetime.utcnow() - datetime.timedelta(days=days)

    def test_p1_never_eligible(self):
        self.assertFalse(auto_resolve._is_eligible(_P1_OLD, self._cutoff()))

    def test_p2_old_eligible(self):
        self.assertTrue(auto_resolve._is_eligible(_P2_OLD, self._cutoff()))

    def test_p3_old_eligible(self):
        self.assertTrue(auto_resolve._is_eligible(_P3_OLD, self._cutoff()))

    def test_p2_recent_not_eligible(self):
        self.assertFalse(auto_resolve._is_eligible(_P2_RECENT, self._cutoff()))

    def test_already_resolved_not_eligible(self):
        self.assertFalse(auto_resolve._is_eligible(_P2_ALREADY_RESOLVED, self._cutoff()))

    def test_missing_ts_not_eligible(self):
        entry = dict(_P2_OLD, ts="")
        self.assertFalse(auto_resolve._is_eligible(entry, self._cutoff()))


class TestAutoResolveDryRun(unittest.TestCase):

    def test_dry_run_does_not_modify_file(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_P2_OLD, _P3_OLD], tmp_dir=td)
            mtime_before = os.path.getmtime(path)
            result = auto_resolve.auto_resolve(path, days=7, dry_run=True)
            mtime_after = os.path.getmtime(path)
            self.assertEqual(mtime_before, mtime_after)
            self.assertTrue(result["dry_run"])
            self.assertEqual(result["resolved_count"], 0)

    def test_dry_run_reports_eligible(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_P2_OLD, _P3_OLD, _P1_OLD], tmp_dir=td)
            result = auto_resolve.auto_resolve(path, days=7, dry_run=True)
            self.assertEqual(result["eligible"], 2)  # P1 excluded

    def test_dry_run_p1_not_in_eligible(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_P1_OLD], tmp_dir=td)
            result = auto_resolve.auto_resolve(path, days=7, dry_run=True)
            self.assertEqual(result["eligible"], 0)


class TestAutoResolveApply(unittest.TestCase):

    def test_applies_resolved_true(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_P2_OLD, _P3_OLD], tmp_dir=td)
            result = auto_resolve.auto_resolve(path, days=7, dry_run=False)
            self.assertEqual(result["resolved_count"], 2)
            entries = _read_entries(path)
            for e in entries:
                self.assertTrue(e["resolved"])

    def test_p1_not_modified(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_P1_OLD, _P2_OLD], tmp_dir=td)
            auto_resolve.auto_resolve(path, days=7, dry_run=False)
            entries = _read_entries(path)
            p1 = next(e for e in entries if e["priority"] == "P1")
            self.assertFalse(p1["resolved"])

    def test_recent_p2_not_modified(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_P2_RECENT], tmp_dir=td)
            auto_resolve.auto_resolve(path, days=7, dry_run=False)
            entries = _read_entries(path)
            self.assertFalse(entries[0]["resolved"])

    def test_resolved_entry_gets_attribution(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_P3_OLD], tmp_dir=td)
            auto_resolve.auto_resolve(path, days=7, dry_run=False)
            entries = _read_entries(path)
            self.assertIn("KingDarkMN", entries[0].get("auto_resolved_by", ""))

    def test_total_count_includes_all(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_P1_OLD, _P2_OLD, _P3_OLD, _P2_ALREADY_RESOLVED], tmp_dir=td)
            result = auto_resolve.auto_resolve(path, days=7, dry_run=True)
            self.assertEqual(result["total"], 4)

    def test_zero_days_resolves_all_p2_p3(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_P2_RECENT, _P3_OLD], tmp_dir=td)
            result = auto_resolve.auto_resolve(path, days=0, dry_run=True)
            self.assertEqual(result["eligible"], 2)


class TestMainCLI(unittest.TestCase):

    def test_missing_ledger_returns_1(self):
        rc = auto_resolve.main(["--ledger", "/tmp/no_such_kec_ledger.jsonl"])
        self.assertEqual(rc, 1)

    def test_dry_run_exit_zero(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_P2_OLD], tmp_dir=td)
            rc = auto_resolve.main(["--ledger", path, "--dry-run"])
            self.assertEqual(rc, 0)

    def test_apply_exit_zero(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_P3_OLD], tmp_dir=td)
            rc = auto_resolve.main(["--ledger", path, "--days", "7"])
            self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
