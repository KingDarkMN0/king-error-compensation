"""
test_schema_validate.py — king-error-compensation v2.0.0 — KingDarkMN 🧛

> Safety note: Isolated unit tests using Python standard library only.
> Tests run in a temporary directory; no files are modified in the repo.
> — KingDarkMN 🧛

14 isolated tests for schema_validate.py:
  valid single entry, missing ts, missing priority, wrong priority enum,
  missing fingerprint, bad fingerprint format, bad timestamp, resolved not bool,
  description too long, category empty, multiple valid, blank lines, JSON error,
  mixed valid/invalid.
"""

import json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema_validate import validate_entry, validate_ledger, load_schema, _DEFAULT_SCHEMA


def _write_jsonl(path, lines):
    with open(path, "w", encoding="utf-8") as f:
        for item in lines:
            f.write((json.dumps(item) if isinstance(item, dict) else item) + "\n")


def _good(**overrides):
    base = {"ts": "2026-12-25T10:00:00Z", "priority": "P2", "category": "rate-limit",
            "description": "HTTP 429 from provider", "fingerprint": "a1b2c3d4", "resolved": False}
    base.update(overrides)
    return base


class TestSchemaValidate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.schema = load_schema(_DEFAULT_SCHEMA)

    def _ledger(self, lines):
        path = os.path.join(self.tmp, "test.jsonl")
        _write_jsonl(path, lines)
        return path

    def test_valid_single_entry(self):
        self.assertEqual(validate_entry(_good(), self.schema, 1), [])

    def test_missing_ts(self):
        entry = _good(); del entry["ts"]
        errs = validate_entry(entry, self.schema, 1)
        self.assertTrue(any("ts" in str(e) for e in errs), errs)

    def test_missing_priority(self):
        entry = _good(); del entry["priority"]
        errs = validate_entry(entry, self.schema, 1)
        self.assertTrue(any("priority" in str(e) for e in errs), errs)

    def test_wrong_priority_enum(self):
        errs = validate_entry(_good(priority="P4"), self.schema, 1)
        self.assertTrue(any("enum" in str(e).lower() or "P4" in str(e) for e in errs), errs)

    def test_missing_fingerprint(self):
        entry = _good(); del entry["fingerprint"]
        errs = validate_entry(entry, self.schema, 1)
        self.assertTrue(any("fingerprint" in str(e) for e in errs), errs)

    def test_bad_fingerprint_format(self):
        errs = validate_entry(_good(fingerprint="ZZZZZZZZ"), self.schema, 1)
        self.assertTrue(any("fingerprint" in str(e) or "pattern" in str(e) for e in errs), errs)

    def test_bad_timestamp_format(self):
        errs = validate_entry(_good(ts="25-12-2026 10:00"), self.schema, 1)
        self.assertTrue(any("ts" in str(e) or "pattern" in str(e) for e in errs), errs)

    def test_resolved_not_boolean(self):
        errs = validate_entry(_good(resolved="yes"), self.schema, 1)
        self.assertTrue(any("resolved" in str(e) or "boolean" in str(e) for e in errs), errs)

    def test_description_too_long(self):
        errs = validate_entry(_good(description="x" * 2049), self.schema, 1)
        self.assertTrue(any("maxLength" in str(e) or "2048" in str(e) for e in errs), errs)

    def test_category_empty_string(self):
        errs = validate_entry(_good(category=""), self.schema, 1)
        self.assertTrue(any("minLength" in str(e) or "category" in str(e) for e in errs), errs)

    def test_multiple_valid_entries(self):
        path = self._ledger([_good(fingerprint="a1b2c3d4"), _good(priority="P1", fingerprint="b2c3d4e5", resolved=True), _good(priority="P3", fingerprint="c3d4e5f6")])
        total, err_count, _ = validate_ledger(path, self.schema, quiet=True)
        self.assertEqual(total, 3)
        self.assertEqual(err_count, 0)

    def test_blank_lines_ignored(self):
        path = self._ledger([_good(fingerprint="a1b2c3d4"), "", "   ", _good(fingerprint="b2c3d4e5")])
        total, err_count, _ = validate_ledger(path, self.schema, quiet=True)
        self.assertEqual(total, 2)
        self.assertEqual(err_count, 0)

    def test_json_parse_error_line(self):
        path = self._ledger([_good(fingerprint="a1b2c3d4"), "{not valid json", _good(fingerprint="b2c3d4e5")])
        total, err_count, _ = validate_ledger(path, self.schema, quiet=True)
        self.assertEqual(total, 3)
        self.assertEqual(err_count, 1)

    def test_mixed_valid_invalid(self):
        path = self._ledger([_good(fingerprint="a1b2c3d4"), _good(priority="BAD", fingerprint="b2c3d4e5"), _good(fingerprint="c3d4e5f6")])
        total, err_count, _ = validate_ledger(path, self.schema, quiet=True)
        self.assertEqual(total, 3)
        self.assertGreater(err_count, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
