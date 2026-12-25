"""
test_quick_audit.py — king-error-compensation v2.0.0 — KingDarkMN 🧛

> Safety note: Isolated unit tests using Python standard library only.
> Tests run in a temporary directory; no files are modified in the repo.
> — KingDarkMN 🧛

14 isolated tests for quick_audit.py:
  schema pass/fail, dedup catch/pass, priority distribution, unresolved P1 found/not,
  category breakdown, timestamp out-of-order/pass, auto-fix candidates, governance
  catch/pass, full pipeline valid.
"""

import json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quick_audit import (
    check_schema, check_deduplication, check_priority_distribution,
    check_unresolved_p1, check_category_breakdown, check_timestamp_order,
    check_auto_fix_candidates, check_governance, load_ledger,
)


def _good(line_num=1, **overrides):
    base = {
        "ts": f"2026-12-25T{10 + line_num:02d}:00:00Z",
        "priority": "P2",
        "category": "rate-limit",
        "description": "HTTP 429 from provider",
        "fingerprint": f"{line_num:08x}",
        "resolved": False,
    }
    base.update(overrides)
    return (line_num, base)


def _write_jsonl(path, dicts):
    with open(path, "w", encoding="utf-8") as f:
        for d in dicts:
            f.write(json.dumps(d) + "\n")


class TestQuickAudit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def _ledger(self, dicts):
        path = os.path.join(self.tmp, "test.jsonl")
        _write_jsonl(path, dicts)
        return path

    def test_schema_check_passes_valid(self):
        result = check_schema([_good(1)], [])
        self.assertEqual(result.status, "PASS", result.errors)

    def test_schema_check_catches_missing_field(self):
        entry = {"priority": "P1", "category": "ssh-key", "description": "test",
                 "fingerprint": "a1b2c3d4", "resolved": False}  # ts missing
        result = check_schema([(1, entry)], [])
        self.assertEqual(result.status, "FAIL")
        self.assertTrue(any("ts" in e for e in result.errors))

    def test_dedup_catches_duplicates(self):
        entries = [(1, {**_good(1)[1], "fingerprint": "aabbccdd"}),
                   (2, {**_good(2)[1], "fingerprint": "aabbccdd"})]
        result = check_deduplication(entries)
        self.assertEqual(result.status, "WARN")
        self.assertTrue(any("aabbccdd" in w for w in result.warnings))

    def test_dedup_passes_unique(self):
        entries = [(1, {**_good(1)[1], "fingerprint": "aabbccdd"}),
                   (2, {**_good(2)[1], "fingerprint": "11223344"})]
        result = check_deduplication(entries)
        self.assertEqual(result.status, "PASS")

    def test_priority_distribution_info(self):
        entries = [(1, {**_good(1)[1], "priority": "P1"}),
                   (2, {**_good(2)[1], "priority": "P2"}),
                   (3, {**_good(3)[1], "priority": "P3"})]
        result = check_priority_distribution(entries)
        info_text = " ".join(result.info)
        for p in ["P1", "P2", "P3"]:
            self.assertIn(p, info_text)

    def test_unresolved_p1_found(self):
        entries = [(1, {**_good(1)[1], "priority": "P1", "resolved": False})]
        result = check_unresolved_p1(entries)
        self.assertEqual(result.status, "FAIL")

    def test_unresolved_p1_not_found_when_resolved(self):
        entries = [(1, {**_good(1)[1], "priority": "P1", "resolved": True})]
        result = check_unresolved_p1(entries)
        self.assertEqual(result.status, "PASS")

    def test_category_breakdown_populated(self):
        entries = [(1, {**_good(1)[1], "category": "rate-limit"}),
                   (2, {**_good(2)[1], "category": "ssh-key"}),
                   (3, {**_good(3)[1], "category": "rate-limit"})]
        result = check_category_breakdown(entries)
        info_text = " ".join(result.info)
        self.assertIn("rate-limit", info_text)
        self.assertIn("ssh-key", info_text)

    def test_timestamp_out_of_order(self):
        entries = [(1, {**_good(1)[1], "ts": "2026-12-25T12:00:00Z"}),
                   (2, {**_good(2)[1], "ts": "2026-12-25T10:00:00Z"})]
        result = check_timestamp_order(entries)
        self.assertEqual(result.status, "WARN")

    def test_timestamp_in_order_passes(self):
        entries = [(1, {**_good(1)[1], "ts": "2026-12-25T10:00:00Z"}),
                   (2, {**_good(2)[1], "ts": "2026-12-25T11:00:00Z"}),
                   (3, {**_good(3)[1], "ts": "2026-12-25T12:00:00Z"})]
        result = check_timestamp_order(entries)
        self.assertEqual(result.status, "PASS")

    def test_auto_fix_candidates_found(self):
        entries = [(1, {**_good(1)[1], "category": "rate-limit", "resolved": False}),
                   (2, {**_good(2)[1], "category": "ssh-key", "resolved": False})]
        result = check_auto_fix_candidates(entries)
        info_text = " ".join(result.info)
        self.assertIn("rate-limit", info_text)
        self.assertIn("ssh-key", info_text)

    def test_governance_catches_secret(self):
        entries = [(1, {**_good(1)[1], "description": "Error with key sk-abcdefghijklmnopqrstuvwx in log"})]
        result = check_governance(entries)
        self.assertEqual(result.status, "FAIL")
        self.assertTrue(any("secret" in e.lower() for e in result.errors))

    def test_governance_passes_no_secrets(self):
        result = check_governance([_good(1), _good(2)])
        self.assertEqual(result.status, "PASS")

    def test_full_pipeline_valid_ledger(self):
        path = self._ledger([
            {"ts": "2026-12-25T10:00:00Z", "priority": "P2", "category": "rate-limit",
             "description": "HTTP 429 from provider", "fingerprint": "a1b2c3d4", "resolved": True},
            {"ts": "2026-12-25T11:00:00Z", "priority": "P3", "category": "missing-file",
             "description": "Config file not found", "fingerprint": "b2c3d4e5", "resolved": True},
        ])
        entries, parse_errors = load_ledger(path)
        results = [
            check_schema(entries, parse_errors),
            check_deduplication(entries),
            check_unresolved_p1(entries),
            check_governance(entries),
        ]
        for r in results:
            self.assertNotEqual(r.status, "FAIL", f"{r.name} failed: {r.errors}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
