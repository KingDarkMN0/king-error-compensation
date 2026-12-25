"""test_plugin_scaffold.py — 29 isolated tests for plugin_scaffold.py (v2.1.0).

Original stdlib-only tests; no network, no external state.
Each test uses a temporary directory and cleans up after itself.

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

import plugin_scaffold  # noqa: E402
from plugin_scaffold import (  # noqa: E402
    TEMPLATE_PATTERNS,
    build_scaffold,
    main as scaffold_main,
    write_scaffold,
)


# ===========================================================================
# Tests for build_scaffold
# ===========================================================================

class TestBuildScaffold(unittest.TestCase):

    def test_returns_dict(self):
        self.assertIsInstance(build_scaffold("myproj"), dict)

    def test_name_field(self):
        self.assertEqual(build_scaffold("cool-project")["name"], "cool-project")

    def test_version_field_present(self):
        result = build_scaffold("proj")
        self.assertIn("version", result)
        self.assertIsInstance(result["version"], str)

    def test_description_mentions_project_name(self):
        self.assertIn("awesome", build_scaffold("awesome")["description"])

    def test_default_merge_mode_is_prepend(self):
        self.assertEqual(build_scaffold("proj")["merge_mode"], "prepend")

    def test_merge_mode_append(self):
        self.assertEqual(build_scaffold("proj", merge_mode="append")["merge_mode"], "append")

    def test_merge_mode_replace(self):
        self.assertEqual(build_scaffold("proj", merge_mode="replace")["merge_mode"], "replace")

    def test_invalid_merge_mode_raises(self):
        with self.assertRaises(ValueError):
            build_scaffold("proj", merge_mode="sideways")

    def test_patterns_is_list(self):
        self.assertIsInstance(build_scaffold("proj")["patterns"], list)

    def test_patterns_non_empty(self):
        self.assertGreater(len(build_scaffold("proj")["patterns"]), 0)

    def test_all_patterns_have_required_fields(self):
        required = {"priority", "name", "regex", "fix"}
        for idx, pat in enumerate(build_scaffold("proj")["patterns"]):
            missing = required - pat.keys()
            self.assertFalse(missing, f"Pattern[{idx}] missing: {missing}")

    def test_all_patterns_valid_priority(self):
        valid = {"P1", "P2", "P3"}
        for idx, pat in enumerate(build_scaffold("proj")["patterns"]):
            self.assertIn(pat["priority"], valid, f"Pattern[{idx}] bad priority")

    def test_all_patterns_regex_compilable(self):
        for idx, pat in enumerate(build_scaffold("proj")["patterns"]):
            try:
                re.compile(pat["regex"])
            except re.error as exc:
                self.fail(f"Pattern[{idx}] regex failed: {exc}")

    def test_attribution_field_present(self):
        result = build_scaffold("proj")
        self.assertIn("attribution", result)
        self.assertIn("KingDarkMN", result["attribution"])

    def test_scaffold_note_present(self):
        result = build_scaffold("proj")
        self.assertIn("_scaffold_note", result)

    def test_all_pattern_names_are_strings(self):
        for pat in build_scaffold("proj")["patterns"]:
            self.assertIsInstance(pat["name"], str)

    def test_all_fix_texts_are_non_empty(self):
        for pat in build_scaffold("proj")["patterns"]:
            self.assertGreater(len(pat["fix"]), 0)


# ===========================================================================
# Tests for write_scaffold
# ===========================================================================

class TestWriteScaffold(unittest.TestCase):

    def test_creates_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            write_scaffold(build_scaffold("proj"), out)
            self.assertTrue(os.path.isfile(out))

    def test_written_file_is_valid_json(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            write_scaffold(build_scaffold("proj"), out)
            with open(out, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            self.assertEqual(data["name"], "proj")

    def test_raises_on_existing_file_without_force(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            write_scaffold(build_scaffold("proj"), out)
            with self.assertRaises(FileExistsError):
                write_scaffold(build_scaffold("proj"), out, force=False)

    def test_force_overwrites_existing_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            write_scaffold(build_scaffold("first"), out)
            write_scaffold(build_scaffold("second"), out, force=True)
            with open(out, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            self.assertEqual(data["name"], "second")

    def test_return_value_has_written_true(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            result = write_scaffold(build_scaffold("proj"), out)
            self.assertTrue(result["written"])

    def test_return_value_includes_abs_path(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            result = write_scaffold(build_scaffold("proj"), out)
            self.assertEqual(result["path"], os.path.abspath(out))

    def test_return_value_includes_pattern_count(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            result = write_scaffold(build_scaffold("proj"), out)
            self.assertGreater(result["pattern_count"], 0)

    def test_return_value_includes_merge_mode(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            result = write_scaffold(build_scaffold("proj", "append"), out)
            self.assertEqual(result["merge_mode"], "append")

    def test_file_ends_with_newline(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            write_scaffold(build_scaffold("proj"), out)
            with open(out, "rb") as fh:
                content = fh.read()
            self.assertEqual(content[-1:], b"\n")


# ===========================================================================
# Tests for CLI (main)
# ===========================================================================

class TestScaffoldCLI(unittest.TestCase):

    def test_cli_creates_file_and_exits_zero(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            exit_code = scaffold_main(["--name", "myproj", "--out", out])
            self.assertEqual(exit_code, 0)
            self.assertTrue(os.path.isfile(out))

    def test_cli_file_contains_correct_name(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            scaffold_main(["--name", "clitest", "--out", out])
            with open(out, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            self.assertEqual(data["name"], "clitest")

    def test_cli_mode_append(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            scaffold_main(["--name", "proj", "--out", out, "--mode", "append"])
            with open(out, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            self.assertEqual(data["merge_mode"], "append")

    def test_cli_exits_one_on_existing_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            scaffold_main(["--name", "first", "--out", out])
            exit_code = scaffold_main(["--name", "second", "--out", out])
            self.assertEqual(exit_code, 1)

    def test_cli_force_overwrites(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "kec_plugin.json")
            scaffold_main(["--name", "first", "--out", out])
            exit_code = scaffold_main(["--name", "second", "--out", out, "--force"])
            self.assertEqual(exit_code, 0)
            with open(out, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            self.assertEqual(data["name"], "second")


# ===========================================================================
# Tests for TEMPLATE_PATTERNS
# ===========================================================================

class TestTemplatePatterns(unittest.TestCase):

    def test_at_least_seven_template_patterns(self):
        self.assertGreaterEqual(len(TEMPLATE_PATTERNS), 7)

    def test_has_all_three_priorities(self):
        priorities = {p["priority"] for p in TEMPLATE_PATTERNS}
        self.assertIn("P1", priorities)
        self.assertIn("P2", priorities)
        self.assertIn("P3", priorities)

    def test_no_duplicate_names_in_template(self):
        names = [p["name"] for p in TEMPLATE_PATTERNS]
        self.assertEqual(len(names), len(set(names)))


# ===========================================================================
# Tests for module-level constants
# ===========================================================================

class TestModuleConstants(unittest.TestCase):

    def test_version(self):
        self.assertEqual(plugin_scaffold.VERSION, "2.1.0")

    def test_attribution_contains_kingdarkmn(self):
        self.assertIn("KingDarkMN", plugin_scaffold.ATTRIBUTION)

    def test_safety_banner_non_empty(self):
        self.assertGreater(len(plugin_scaffold.SAFETY_BANNER), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
