"""test_dashboard.py — 12 isolated tests for dashboard.py (v2.4.0).

stdlib only, no network, no writes outside /tmp.
Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import dashboard


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

def _make_ledger(entries: list[dict], *, tmp_dir: str) -> str:
    path = os.path.join(tmp_dir, "ledger.jsonl")
    with open(path, "w", encoding="utf-8") as fh:
        for e in entries:
            fh.write(json.dumps(e) + "\n")
    return path


_ENTRY_P1 = {
    "ts": "2026-12-01T10:00:00Z", "priority": "P1",
    "category": "db-error", "description": "DB corruption detected.",
    "fingerprint": "aabbccdd", "resolved": False,
}
_ENTRY_P2 = {
    "ts": "2026-12-01T11:00:00Z", "priority": "P2",
    "category": "rate-limit", "description": "HTTP 429 from provider.",
    "fingerprint": "11223344", "resolved": False,
}
_ENTRY_P3_RES = {
    "ts": "2026-12-01T12:00:00Z", "priority": "P3",
    "category": "deprecation", "description": "Deprecated API endpoint used.",
    "fingerprint": "55667788", "resolved": True,
}


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

class TestLoadEntries(unittest.TestCase):

    def test_empty_file_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "empty.jsonl")
            open(path, "w").close()
            self.assertEqual(dashboard._load_entries(path), [])

    def test_missing_file_returns_empty_list(self):
        result = dashboard._load_entries("/tmp/this_file_does_not_exist_kec.jsonl")
        self.assertEqual(result, [])

    def test_loads_valid_entries(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_ENTRY_P1, _ENTRY_P2], tmp_dir=td)
            entries = dashboard._load_entries(path)
            self.assertEqual(len(entries), 2)

    def test_tolerates_malformed_json_lines(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "bad.jsonl")
            with open(path, "w") as fh:
                fh.write("not json\n")
                fh.write(json.dumps(_ENTRY_P1) + "\n")
            entries = dashboard._load_entries(path)
            self.assertEqual(len(entries), 1)

    def test_tolerates_blank_lines(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "blank.jsonl")
            with open(path, "w") as fh:
                fh.write("\n")
                fh.write(json.dumps(_ENTRY_P2) + "\n")
                fh.write("   \n")
            entries = dashboard._load_entries(path)
            self.assertEqual(len(entries), 1)


class TestParseTs(unittest.TestCase):

    def test_parses_z_suffix(self):
        dt = dashboard._parse_ts("2026-12-01T10:00:00Z")
        self.assertIsNotNone(dt)
        self.assertEqual(dt.year, 2026)

    def test_parses_no_suffix(self):
        dt = dashboard._parse_ts("2026-12-01T10:00:00")
        self.assertIsNotNone(dt)

    def test_returns_none_for_garbage(self):
        self.assertIsNone(dashboard._parse_ts("not-a-date"))

    def test_returns_none_for_empty(self):
        self.assertIsNone(dashboard._parse_ts(""))


class TestComputeStats(unittest.TestCase):

    def test_counts_priorities(self):
        entries = [_ENTRY_P1, _ENTRY_P2, _ENTRY_P3_RES]
        stats = dashboard._compute_stats(entries)
        self.assertEqual(stats["counts"]["P1"], 1)
        self.assertEqual(stats["counts"]["P2"], 1)
        self.assertEqual(stats["counts"]["P3"], 1)
        self.assertEqual(stats["counts"]["total"], 3)

    def test_resolution_counts(self):
        entries = [_ENTRY_P1, _ENTRY_P2, _ENTRY_P3_RES]
        stats = dashboard._compute_stats(entries)
        self.assertEqual(stats["counts"]["resolved"], 1)
        self.assertEqual(stats["counts"]["unresolved"], 2)

    def test_last5_excludes_resolved(self):
        entries = [_ENTRY_P1, _ENTRY_P2, _ENTRY_P3_RES]
        stats = dashboard._compute_stats(entries)
        self.assertEqual(len(stats["last5"]), 2)

    def test_last5_max_five(self):
        entries = [
            {"ts": f"2026-12-01T0{i}:00:00Z", "priority": "P3",
             "category": "test", "description": f"err {i}",
             "fingerprint": f"0000000{i}", "resolved": False}
            for i in range(7)
        ]
        stats = dashboard._compute_stats(entries)
        self.assertLessEqual(len(stats["last5"]), 5)

    def test_empty_entries(self):
        stats = dashboard._compute_stats([])
        self.assertEqual(stats["counts"]["total"], 0)
        self.assertEqual(stats["rate_hour"], 0)
        self.assertEqual(stats["last5"], [])

    def test_res_rate_hundred_percent(self):
        entries = [dict(_ENTRY_P3_RES)]
        stats = dashboard._compute_stats(entries)
        self.assertAlmostEqual(stats["res_rate"], 100.0)


class TestRender(unittest.TestCase):

    def test_render_contains_p1_p2_p3(self):
        entries = [_ENTRY_P1, _ENTRY_P2, _ENTRY_P3_RES]
        stats = dashboard._compute_stats(entries)
        output = dashboard.render(stats, "test.jsonl", use_colour=False)
        self.assertIn("P1", output)
        self.assertIn("P2", output)
        self.assertIn("P3", output)

    def test_render_no_unresolved_message(self):
        entries = [_ENTRY_P3_RES]
        stats = dashboard._compute_stats(entries)
        output = dashboard.render(stats, "test.jsonl", use_colour=False)
        self.assertIn("No unresolved", output)

    def test_render_contains_attribution(self):
        stats = dashboard._compute_stats([])
        output = dashboard.render(stats, "test.jsonl", use_colour=False)
        self.assertIn("KingDarkMN", output)

    def test_render_contains_safety_banner(self):
        stats = dashboard._compute_stats([])
        output = dashboard.render(stats, "test.jsonl", use_colour=False)
        self.assertIn("Safety note", output)

    def test_render_with_colour_enabled(self):
        entries = [_ENTRY_P1]
        stats = dashboard._compute_stats(entries)
        output = dashboard.render(stats, "test.jsonl", use_colour=True)
        self.assertIn("\033[", output)


class TestMainOnce(unittest.TestCase):

    def test_main_once_exit_zero(self):
        with tempfile.TemporaryDirectory() as td:
            path = _make_ledger([_ENTRY_P1, _ENTRY_P2], tmp_dir=td)
            rc = dashboard.main(["--ledger", path, "--once", "--no-color"])
            self.assertEqual(rc, 0)

    def test_main_missing_ledger_still_exits_zero(self):
        rc = dashboard.main([
            "--ledger", "/tmp/no_such_ledger_kec.jsonl",
            "--once", "--no-color",
        ])
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
