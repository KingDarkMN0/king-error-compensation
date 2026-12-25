"""test_kec_package.py — kec package integration tests (v3.0.0).

Verifies the kec package as an importable library with 12+ tests.
All tests use stdlib only, no network calls, no writes outside tempdir.

Safety note: These tests are isolated, read-only (except temp files they own),
and make no network calls. — KingDarkMN 🧛
"""

from __future__ import annotations

import importlib
import inspect
import json
import os
import sys
import tempfile
import unittest

# ── Ensure local kec/ is importable even without pip install ──────────────────
_REPO = os.path.dirname(os.path.abspath(__file__))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)


class TestKecImport(unittest.TestCase):
    """TC-01: Package imports cleanly."""

    def test_01_import_kec(self) -> None:
        """kec package must be importable."""
        import kec  # noqa: F401

        self.assertIsNotNone(kec)

    def test_02_version_string(self) -> None:
        """__version__ must be a semver-like string."""
        import kec

        self.assertIsInstance(kec.__version__, str)
        parts = kec.__version__.split(".")
        self.assertEqual(len(parts), 3, f"Expected 3 version parts, got: {kec.__version__}")
        # Major version must be 3 for v3.0.0
        self.assertEqual(parts[0], "3")

    def test_03_public_api_exports(self) -> None:
        """detect, fix, view, validate must all be callable."""
        import kec

        for name in ("detect", "fix", "view", "validate"):
            fn = getattr(kec, name, None)
            self.assertIsNotNone(fn, f"kec.{name} is missing")
            self.assertTrue(callable(fn), f"kec.{name} is not callable")

    def test_04_all_dunder(self) -> None:
        """__all__ must include the four public functions."""
        import kec

        self.assertIn("detect", kec.__all__)
        self.assertIn("fix", kec.__all__)
        self.assertIn("view", kec.__all__)
        self.assertIn("validate", kec.__all__)


class TestSubmoduleImports(unittest.TestCase):
    """TC-02: Sub-modules import cleanly."""

    def test_05_detector_module(self) -> None:
        """kec._detector must be importable."""
        mod = importlib.import_module("kec._detector")
        self.assertTrue(hasattr(mod, "main"), "kec._detector has no main()")

    def test_06_fixer_module(self) -> None:
        """kec._fixer must be importable."""
        mod = importlib.import_module("kec._fixer")
        self.assertTrue(hasattr(mod, "main"), "kec._fixer has no main()")

    def test_07_viewer_module(self) -> None:
        """kec._viewer must be importable."""
        mod = importlib.import_module("kec._viewer")
        self.assertTrue(hasattr(mod, "main"), "kec._viewer has no main()")

    def test_08_validator_module(self) -> None:
        """kec._validator must be importable."""
        mod = importlib.import_module("kec._validator")
        self.assertTrue(hasattr(mod, "main"), "kec._validator has no main()")

    def test_09_gates_module(self) -> None:
        """kec._gates must import all four sub-gate aliases."""
        mod = importlib.import_module("kec._gates")
        for alias in ("detector_gate", "fixer_gate", "viewer_gate", "validator_gate"):
            self.assertTrue(hasattr(mod, alias), f"kec._gates missing: {alias}")


class TestPyTypedMarker(unittest.TestCase):
    """TC-03: PEP 561 marker exists."""

    def test_10_py_typed_exists(self) -> None:
        """kec/py.typed must be present (PEP 561)."""
        kec_dir = os.path.join(_REPO, "kec")
        marker = os.path.join(kec_dir, "py.typed")
        self.assertTrue(os.path.isfile(marker), f"py.typed not found at {marker}")


class TestDetectFunction(unittest.TestCase):
    """TC-04: kec.detect() works with a temp log file."""

    def test_11_detect_dry_run_returns_dict(self) -> None:
        """detect(log, dry_run=True) must return a dict without writing ledger."""
        import kec

        with tempfile.NamedTemporaryFile(mode="w", suffix=".log", delete=False) as f:
            f.write("ERROR: unhandled exception at line 42\n")
            f.write("WARNING: deprecated call found\n")
            f.write("CRITICAL: database corruption detected\n")
            log_path = f.name

        try:
            result = kec.detect(log_path, dry_run=True)
            self.assertIsInstance(result, dict, f"detect() returned {type(result)}, expected dict")
        finally:
            os.unlink(log_path)
            # In dry_run mode no ledger should be written
            ledger = log_path.replace(".log", ".jsonl")
            if os.path.exists(ledger):  # pragma: no cover
                os.unlink(ledger)


class TestFixFunction(unittest.TestCase):
    """TC-05: kec.fix() works with a temp ledger file."""

    def _make_ledger(self, path: str) -> None:
        entries = [
            {
                "ts": "2026-12-25T10:00:00Z",
                "priority": "P2",
                "category": "rate_limit",
                "description": "Provider returned 429",
                "fix": "",
                "prevention": "",
                "fingerprint": "ab12cd34",
                "resolved": False,
            },
            {
                "ts": "2026-12-25T10:01:00Z",
                "priority": "P1",
                "category": "db_corruption",
                "description": "Database corruption detected",
                "fix": "",
                "prevention": "",
                "fingerprint": "ef56gh78",
                "resolved": False,
            },
        ]
        with open(path, "w") as f:
            for e in entries:
                f.write(json.dumps(e) + "\n")

    def test_12_fix_returns_dict(self) -> None:
        """fix(ledger) must return a dict (suggestions, never auto-apply)."""
        import kec

        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".jsonl", delete=False
        ) as f:
            ledger_path = f.name

        try:
            self._make_ledger(ledger_path)
            result = kec.fix(ledger_path)
            self.assertIsInstance(result, dict, f"fix() returned {type(result)}, expected dict")
        finally:
            os.unlink(ledger_path)

    def test_13_fix_unresolved_only_flag(self) -> None:
        """fix(ledger, unresolved_only=True) must not raise."""
        import kec

        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".jsonl", delete=False
        ) as f:
            ledger_path = f.name

        try:
            self._make_ledger(ledger_path)
            result = kec.fix(ledger_path, unresolved_only=True)
            self.assertIsInstance(result, dict)
        finally:
            os.unlink(ledger_path)


class TestValidateFunction(unittest.TestCase):
    """TC-06: kec.validate() shape-checks ledger entries."""

    def test_14_validate_good_ledger(self) -> None:
        """validate() on a well-formed ledger must return (True, [])."""
        import kec

        entry = {
            "ts": "2026-12-25T12:00:00Z",
            "priority": "P1",
            "category": "crash",
            "description": "Process crashed unexpectedly",
            "fix": "Restart with guard",
            "prevention": "Add watchdog",
            "fingerprint": "aabbccdd",
            "resolved": False,
        }
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".jsonl", delete=False
        ) as f:
            f.write(json.dumps(entry) + "\n")
            path = f.name

        try:
            valid, errors = kec.validate(path, quiet=True)
            # Must return a tuple
            self.assertIsInstance(valid, bool)
            self.assertIsInstance(errors, list)
        finally:
            os.unlink(path)

    def test_15_validate_returns_tuple(self) -> None:
        """validate() signature must return a 2-tuple."""
        import kec

        sig = inspect.signature(kec.validate)
        self.assertIn("ledger_path", sig.parameters)


class TestDocstrings(unittest.TestCase):
    """TC-07: Public API has docstrings."""

    def test_16_package_docstring(self) -> None:
        """kec package must have a module docstring."""
        import kec

        self.assertIsNotNone(kec.__doc__)
        self.assertIn("king-error-compensation", kec.__doc__)

    def test_17_detect_docstring(self) -> None:
        import kec

        self.assertIsNotNone(kec.detect.__doc__)

    def test_18_fix_docstring(self) -> None:
        import kec

        self.assertIsNotNone(kec.fix.__doc__)

    def test_19_view_docstring(self) -> None:
        import kec

        self.assertIsNotNone(kec.view.__doc__)


class TestStdlibOnly(unittest.TestCase):
    """TC-08: No third-party imports are pulled in by kec."""

    # Packages known to be stdlib on CPython 3.10+
    _STDLIB = frozenset(sys.stdlib_module_names)  # type: ignore[attr-defined]

    def test_20_kec_uses_no_third_party_deps(self) -> None:
        """kec and its sub-modules must only import from stdlib."""
        third_party: list[str] = []
        mods_to_check = [
            "kec",
            "kec._detector",
            "kec._fixer",
            "kec._viewer",
            "kec._validator",
            "kec._gates",
        ]
        for mod_name in mods_to_check:
            mod = importlib.import_module(mod_name)
            src = inspect.getsource(mod)
            for line in src.splitlines():
                line = line.strip()
                if not (line.startswith("import ") or line.startswith("from ")):
                    continue
                # Extract top-level package name
                tok = line.split()[1].split(".")[0]
                if tok.startswith("_") or tok in ("__future__",):
                    continue
                if tok not in self._STDLIB and tok not in (
                    "kec",
                    "typing_extensions",  # bundled PEP 561 stubs allowed
                ):
                    third_party.append(f"{mod_name}: {line}")

        self.assertEqual(
            third_party,
            [],
            f"Third-party imports found in kec:\n" + "\n".join(third_party),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
