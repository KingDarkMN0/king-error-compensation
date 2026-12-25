"""test_plugin_loader.py — 29 isolated tests for plugin_loader.py (v2.1.0).

Original stdlib-only tests; no network, no external state.
Each test is fully independent (uses a temporary directory).

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.

— KingDarkMN 🧛
"""
from __future__ import annotations

import json
import os
import re
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import plugin_loader  # noqa: E402
from plugin_loader import (  # noqa: E402
    PLUGIN_FILENAME,
    PluginValidationError,
    _find_plugin_path,
    classify_line,
    load_plugin,
    merge_patterns,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

_MINIMAL_PLUGIN = {
    "name": "test",
    "version": "1.0.0",
    "patterns": [
        {
            "priority": "P2",
            "name": "deploy_error",
            "regex": r"(?i)(deploy\s+fail)",
            "fix": "roll back",
        }
    ],
}

_MULTI_PATTERN_PLUGIN = {
    "name": "multi",
    "version": "2.0.0",
    "merge_mode": "prepend",
    "patterns": [
        {"priority": "P1", "name": "crash", "regex": r"(?i)CRASH", "fix": "restart"},
        {"priority": "P2", "name": "slow",  "regex": r"(?i)slow query", "fix": "index"},
        {"priority": "P3", "name": "note",  "regex": r"(?i)notice", "fix": "log it"},
    ],
}

_FAKE_BUILTIN_3: list[tuple[str, str, re.Pattern]] = [
    ("P1", "db_corruption", re.compile(r"(?i)database corrupt")),
    ("P2", "rate_limit",    re.compile(r"(?i)429")),
]


def _write_plugin(tmpdir: str, data: dict) -> str:
    path = os.path.join(tmpdir, PLUGIN_FILENAME)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
    return path


def _write_ledger(tmpdir: str) -> str:
    path = os.path.join(tmpdir, "ledger.jsonl")
    open(path, "w").close()
    return path


# ===========================================================================
# Tests
# ===========================================================================

class TestFindPluginPath(unittest.TestCase):

    def test_found_when_plugin_exists(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            ledger = _write_ledger(tmpdir)
            plugin_path = _write_plugin(tmpdir, _MINIMAL_PLUGIN)
            result = _find_plugin_path(ledger)
            self.assertEqual(result, plugin_path)

    def test_none_when_plugin_absent(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            ledger = _write_ledger(tmpdir)
            result = _find_plugin_path(ledger)
            self.assertIsNone(result)


class TestLoadPlugin(unittest.TestCase):

    def test_load_valid_plugin_via_path(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = _write_plugin(tmpdir, _MINIMAL_PLUGIN)
            plugin = load_plugin(plugin_path=path)
            self.assertIsNotNone(plugin)
            self.assertEqual(plugin["name"], "test")

    def test_load_valid_plugin_via_ledger(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            ledger = _write_ledger(tmpdir)
            _write_plugin(tmpdir, _MINIMAL_PLUGIN)
            plugin = load_plugin(ledger_path=ledger)
            self.assertIsNotNone(plugin)
            self.assertEqual(plugin["name"], "test")

    def test_returns_none_when_no_plugin(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            ledger = _write_ledger(tmpdir)
            result = load_plugin(ledger_path=ledger)
            self.assertIsNone(result)

    def test_explicit_path_overrides_ledger_path(self):
        with tempfile.TemporaryDirectory() as d1, \
             tempfile.TemporaryDirectory() as d2:
            ledger = _write_ledger(d1)
            explicit = _write_plugin(d2, {**_MINIMAL_PLUGIN, "name": "explicit"})
            plugin = load_plugin(ledger_path=ledger, plugin_path=explicit)
            self.assertIsNotNone(plugin)
            self.assertEqual(plugin["name"], "explicit")

    def test_raises_on_missing_name(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = {k: v for k, v in _MINIMAL_PLUGIN.items() if k != "name"}
            path = _write_plugin(tmpdir, bad)
            with self.assertRaises(PluginValidationError):
                load_plugin(plugin_path=path)

    def test_raises_on_missing_version(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = {k: v for k, v in _MINIMAL_PLUGIN.items() if k != "version"}
            path = _write_plugin(tmpdir, bad)
            with self.assertRaises(PluginValidationError):
                load_plugin(plugin_path=path)

    def test_raises_on_invalid_priority(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = {
                **_MINIMAL_PLUGIN,
                "patterns": [{
                    "priority": "P9",
                    "name": "x",
                    "regex": r"x",
                    "fix": "y",
                }],
            }
            path = _write_plugin(tmpdir, bad)
            with self.assertRaises(PluginValidationError):
                load_plugin(plugin_path=path)

    def test_raises_on_bad_regex(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = {
                **_MINIMAL_PLUGIN,
                "patterns": [{
                    "priority": "P2",
                    "name": "broken",
                    "regex": r"(?i)(unclosed",
                    "fix": "fix",
                }],
            }
            path = _write_plugin(tmpdir, bad)
            with self.assertRaises(PluginValidationError):
                load_plugin(plugin_path=path)

    def test_raises_on_duplicate_pattern_name(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = {
                **_MINIMAL_PLUGIN,
                "patterns": [
                    {"priority": "P2", "name": "dup", "regex": r"a", "fix": "f"},
                    {"priority": "P2", "name": "dup", "regex": r"b", "fix": "g"},
                ],
            }
            path = _write_plugin(tmpdir, bad)
            with self.assertRaises(PluginValidationError):
                load_plugin(plugin_path=path)

    def test_raises_on_invalid_merge_mode(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = {**_MINIMAL_PLUGIN, "merge_mode": "sideways"}
            path = _write_plugin(tmpdir, bad)
            with self.assertRaises(PluginValidationError):
                load_plugin(plugin_path=path)

    def test_optional_fields_accepted(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            data = {
                **_MINIMAL_PLUGIN,
                "description": "A test plugin",
                "attribution": "KingDarkMN 🧛",
            }
            path = _write_plugin(tmpdir, data)
            plugin = load_plugin(plugin_path=path)
            self.assertEqual(plugin["description"], "A test plugin")

    def test_raises_on_missing_fix_field(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = {
                **_MINIMAL_PLUGIN,
                "patterns": [{
                    "priority": "P2",
                    "name": "nofixfield",
                    "regex": r"error",
                    # "fix" missing
                }],
            }
            path = _write_plugin(tmpdir, bad)
            with self.assertRaises(PluginValidationError):
                load_plugin(plugin_path=path)

    def test_raises_on_non_dict_top_level(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, PLUGIN_FILENAME)
            with open(path, "w") as fh:
                json.dump([1, 2, 3], fh)
            with self.assertRaises(PluginValidationError):
                load_plugin(plugin_path=path)

    def test_all_three_valid_priorities_accepted(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            data = {
                **_MINIMAL_PLUGIN,
                "patterns": [
                    {"priority": "P1", "name": "p1_pat", "regex": r"crash", "fix": "fix1"},
                    {"priority": "P2", "name": "p2_pat", "regex": r"rate", "fix": "fix2"},
                    {"priority": "P3", "name": "p3_pat", "regex": r"warn", "fix": "fix3"},
                ],
            }
            path = _write_plugin(tmpdir, data)
            plugin = load_plugin(plugin_path=path)
            self.assertEqual(len(plugin["patterns"]), 3)


class TestMergePatterns(unittest.TestCase):

    def test_prepend_places_plugin_before_builtins(self):
        plugin = {**_MULTI_PATTERN_PLUGIN, "merge_mode": "prepend"}
        merged = merge_patterns(plugin, _FAKE_BUILTIN_3)
        self.assertEqual(merged[0][1], "crash")
        self.assertEqual(merged[3][1], "db_corruption")

    def test_append_places_plugin_after_builtins(self):
        plugin = {**_MULTI_PATTERN_PLUGIN, "merge_mode": "append"}
        merged = merge_patterns(plugin, _FAKE_BUILTIN_3)
        self.assertEqual(merged[0][1], "db_corruption")
        self.assertEqual(merged[2][1], "crash")

    def test_replace_uses_only_plugin_patterns(self):
        plugin = {**_MULTI_PATTERN_PLUGIN, "merge_mode": "replace"}
        merged = merge_patterns(plugin, _FAKE_BUILTIN_3)
        names = [m[1] for m in merged]
        self.assertNotIn("db_corruption", names)
        self.assertIn("crash", names)

    def test_none_plugin_returns_builtins(self):
        merged = merge_patterns(None, _FAKE_BUILTIN_3)
        self.assertEqual(len(merged), len(_FAKE_BUILTIN_3))

    def test_merged_tuples_are_4_elements(self):
        merged = merge_patterns(_MINIMAL_PLUGIN, _FAKE_BUILTIN_3)
        for item in merged:
            self.assertEqual(len(item), 4)
            priority, name, regex, fix = item
            self.assertIn(priority, {"P1", "P2", "P3"})
            self.assertIsInstance(name, str)
            self.assertTrue(hasattr(regex, "search"))
            self.assertIsInstance(fix, str)

    def test_empty_plugin_patterns_returns_builtins(self):
        plugin = {"name": "empty", "version": "1.0.0", "patterns": []}
        merged = merge_patterns(plugin, _FAKE_BUILTIN_3)
        self.assertEqual(len(merged), len(_FAKE_BUILTIN_3))

    def test_total_count_prepend(self):
        plugin = {**_MULTI_PATTERN_PLUGIN, "merge_mode": "prepend"}
        merged = merge_patterns(plugin, _FAKE_BUILTIN_3)
        self.assertEqual(len(merged), 3 + len(_FAKE_BUILTIN_3))

    def test_total_count_append(self):
        plugin = {**_MULTI_PATTERN_PLUGIN, "merge_mode": "append"}
        merged = merge_patterns(plugin, _FAKE_BUILTIN_3)
        self.assertEqual(len(merged), 3 + len(_FAKE_BUILTIN_3))

    def test_replace_count_equals_plugin_patterns(self):
        plugin = {**_MULTI_PATTERN_PLUGIN, "merge_mode": "replace"}
        merged = merge_patterns(plugin, _FAKE_BUILTIN_3)
        self.assertEqual(len(merged), 3)


class TestClassifyLine(unittest.TestCase):

    def _merged(self):
        return merge_patterns(_MULTI_PATTERN_PLUGIN, _FAKE_BUILTIN_3)

    def test_matches_plugin_pattern(self):
        result = classify_line("CRASH detected in worker", self._merged())
        self.assertIsNotNone(result)
        priority, name, fix = result
        self.assertEqual(name, "crash")
        self.assertEqual(priority, "P1")
        self.assertEqual(fix, "restart")

    def test_matches_builtin_pattern_when_plugin_misses(self):
        result = classify_line("HTTP 429 too many requests", self._merged())
        self.assertIsNotNone(result)
        self.assertEqual(result[1], "rate_limit")

    def test_returns_none_for_no_match(self):
        result = classify_line("everything is fine", self._merged())
        self.assertIsNone(result)

    def test_returns_non_empty_fix_string(self):
        result = classify_line("slow query detected: 5000ms", self._merged())
        self.assertIsNotNone(result)
        self.assertGreater(len(result[2]), 0)

    def test_plugin_wins_over_builtin_in_prepend(self):
        """When both plugin and builtin match, prepend mode returns plugin first."""
        # Create a plugin whose pattern overlaps with builtin "rate_limit"
        plugin = {
            "name": "overlap",
            "version": "1.0.0",
            "merge_mode": "prepend",
            "patterns": [
                {"priority": "P3", "name": "my_429", "regex": r"(?i)429", "fix": "custom fix"},
            ],
        }
        merged = merge_patterns(plugin, _FAKE_BUILTIN_3)
        result = classify_line("HTTP 429 error", merged)
        self.assertIsNotNone(result)
        self.assertEqual(result[1], "my_429")  # plugin wins in prepend


class TestVersionAndAttribution(unittest.TestCase):

    def test_version_is_210(self):
        self.assertEqual(plugin_loader.VERSION, "2.1.0")

    def test_attribution_contains_kingdarkmn(self):
        self.assertIn("KingDarkMN", plugin_loader.ATTRIBUTION)

    def test_safety_banner_non_empty(self):
        self.assertGreater(len(plugin_loader.SAFETY_BANNER), 0)

    def test_plugin_filename_constant(self):
        self.assertEqual(PLUGIN_FILENAME, "kec_plugin.json")


if __name__ == "__main__":
    unittest.main(verbosity=2)
