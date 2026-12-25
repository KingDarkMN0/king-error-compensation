"""test_agent_protocol.py — isolated tests for agent_protocol.py (v2.5.0).

20+ tests covering all four public hooks, edge cases, and integration paths.
All stdlib-only; no network; no writes to disk.

Run:
    python3 -m pytest test_agent_protocol.py -v
    python3 test_agent_protocol.py          # standalone

Attribution: KingDarkMN 🧛
"""
from __future__ import annotations

import sys
import os
import unittest

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import agent_protocol as ap
from agent_protocol import (
    AgentProtocol,
    AgentContext,
    _extract_error_text,
    _classify,
    SAFETY_BANNER,
    ATTRIBUTION,
    VERSION,
)


def _fresh():
    proto = AgentProtocol(dry_run=True, verbose=False)
    ctx = AgentContext(agent_id="test-agent", action_limit=10)
    return proto, ctx


class TestVersionAndBanner(unittest.TestCase):
    """Tests 1-3: Version, attribution, safety banner."""

    def test_01_version_string(self):
        """VERSION must equal 2.5.0."""
        self.assertEqual(VERSION, "2.5.0")

    def test_02_attribution_contains_kingdarkmn(self):
        """ATTRIBUTION must mention KingDarkMN and the repo URL."""
        self.assertIn("KingDarkMN", ATTRIBUTION)
        self.assertIn("king-error-compensation", ATTRIBUTION)

    def test_03_safety_banner_mentions_no_network(self):
        """SAFETY_BANNER must mention no network and approval."""
        self.assertIn("no network", SAFETY_BANNER)
        self.assertIn("approval", SAFETY_BANNER)


class TestBeforeAction(unittest.TestCase):
    """Tests 4-6: before_action hook."""

    def test_04_before_action_allows_within_limit(self):
        """before_action returns True when count < limit."""
        proto, ctx = _fresh()
        result = proto.before_action(ctx)
        self.assertTrue(result)
        self.assertEqual(ctx.action_count, 1)

    def test_05_before_action_increments_counter(self):
        """before_action increments action_count on each call."""
        proto, ctx = _fresh()
        for i in range(1, 6):
            proto.before_action(ctx)
            self.assertEqual(ctx.action_count, i)

    def test_06_before_action_blocks_at_limit(self):
        """before_action returns False and records entry when limit reached."""
        proto, ctx = _fresh()
        ctx.action_limit = 2
        proto.before_action(ctx)
        proto.before_action(ctx)
        result = proto.before_action(ctx)
        self.assertFalse(result)
        self.assertEqual(ctx.action_count, 2)
        entries = proto.get_entries()
        self.assertTrue(any(e.get("pattern") == "action_limit_reached" for e in entries))


class TestAfterAction(unittest.TestCase):
    """Tests 7-11: after_action hook."""

    def test_07_after_action_returns_none_on_success(self):
        """after_action returns None when no error text found."""
        proto, ctx = _fresh()
        proto.before_action(ctx)
        entry = proto.after_action({"result": "ok"}, ctx)
        self.assertIsNone(entry)

    def test_08_after_action_detects_rate_limit(self):
        """after_action classifies 429 as P2/rate_limit."""
        proto, ctx = _fresh()
        proto.before_action(ctx)
        entry = proto.after_action(
            None, ctx,
            error_text="429 Too Many Requests: rate limit exceeded"
        )
        self.assertIsNotNone(entry)
        self.assertEqual(entry["priority"], "P2")
        self.assertEqual(entry["pattern"], "rate_limit")

    def test_09_after_action_detects_p1_crash(self):
        """after_action classifies OOM/crash as P1."""
        proto, ctx = _fresh()
        proto.before_action(ctx)
        entry = proto.after_action(
            None, ctx,
            error_text="SIGKILL: OOM killer terminated the process"
        )
        self.assertIsNotNone(entry)
        self.assertEqual(entry["priority"], "P1")
        self.assertTrue(entry["requires_human_approval"])

    def test_10_after_action_fix_suggestion_present(self):
        """after_action entry always has a non-empty fix_suggestion."""
        proto, ctx = _fresh()
        proto.before_action(ctx)
        entry = proto.after_action(
            None, ctx,
            error_text="authentication failed: invalid API key (401)"
        )
        self.assertIsNotNone(entry)
        self.assertIn("fix_suggestion", entry)
        self.assertTrue(len(entry["fix_suggestion"]) > 0)

    def test_11_after_action_deduplication(self):
        """after_action deduplicates identical fingerprints."""
        proto, ctx = _fresh()
        proto.before_action(ctx)
        err = "429 Too Many Requests: rate limit"
        proto.after_action(None, ctx, error_text=err)
        proto.before_action(ctx)
        proto.after_action(None, ctx, error_text=err)
        rate_limit_entries = [
            e for e in proto.get_entries() if e.get("pattern") == "rate_limit"
        ]
        self.assertEqual(len(rate_limit_entries), 1)

    def test_11b_after_action_p3_deprecation(self):
        """after_action classifies DeprecationWarning as P3."""
        proto, ctx = _fresh()
        proto.before_action(ctx)
        entry = proto.after_action(
            None, ctx,
            error_text="DeprecationWarning: use new_api() instead"
        )
        self.assertIsNotNone(entry)
        self.assertEqual(entry["priority"], "P3")


class TestShouldRetry(unittest.TestCase):
    """Tests 12-16: should_retry hook."""

    def test_12_should_retry_p2_attempt1(self):
        """P2 rate-limit at attempt 1 returns retry=True."""
        proto, ctx = _fresh()
        decision = proto.should_retry("429 rate limit exceeded", attempt=1)
        self.assertTrue(decision["retry"])
        self.assertEqual(decision["priority"], "P2")
        self.assertGreater(decision["suggested_wait_s"], 0)

    def test_13_should_retry_p1_never(self):
        """P1 crash always returns retry=False."""
        proto, ctx = _fresh()
        decision = proto.should_retry("segmentation fault: core dump written", attempt=1)
        self.assertFalse(decision["retry"])
        self.assertEqual(decision["priority"], "P1")

    def test_14_should_retry_exhausted(self):
        """P2 error at attempt > max_retries returns retry=False."""
        proto, ctx = _fresh()
        decision = proto.should_retry("429 rate limit", attempt=10)
        self.assertFalse(decision["retry"])

    def test_15_should_retry_exponential_backoff(self):
        """suggested_wait_s grows with attempt number."""
        proto, ctx = _fresh()
        waits = [
            proto.should_retry("429 rate limit", attempt=n)["suggested_wait_s"]
            for n in range(1, 4)
        ]
        for i in range(1, len(waits)):
            self.assertGreaterEqual(waits[i], waits[i - 1])

    def test_16_should_retry_unrecognised(self):
        """Unrecognised error returns retry=False, requires_human_approval=True."""
        proto, ctx = _fresh()
        decision = proto.should_retry("some completely unknown message XYZ", attempt=1)
        self.assertFalse(decision["retry"])
        self.assertTrue(decision["requires_human_approval"])

    def test_16b_should_retry_has_version(self):
        """should_retry result always includes version and attribution."""
        proto, ctx = _fresh()
        decision = proto.should_retry("429 rate limit", attempt=1)
        self.assertIn("version", decision)
        self.assertIn("attribution", decision)
        self.assertEqual(decision["version"], "2.5.0")


class TestReportToHuman(unittest.TestCase):
    """Tests 17-21: report_to_human hook."""

    def test_17_report_p1_crash(self):
        """P1 crash triggers report=True."""
        proto, ctx = _fresh()
        rth = proto.report_to_human("FATAL: segmentation fault — core dump")
        self.assertTrue(rth["report"])
        self.assertEqual(rth["priority"], "P1")

    def test_18_no_report_p2_rate_limit(self):
        """P2 rate-limit does NOT trigger report."""
        proto, ctx = _fresh()
        rth = proto.report_to_human("429 Too Many Requests: rate limit")
        self.assertFalse(rth["report"])

    def test_19_no_report_p3(self):
        """P3 deprecation warning does NOT trigger report."""
        proto, ctx = _fresh()
        rth = proto.report_to_human("DeprecationWarning: use new_api() instead")
        self.assertFalse(rth["report"])

    def test_20_no_report_unknown(self):
        """Unrecognised text does NOT trigger report."""
        proto, ctx = _fresh()
        rth = proto.report_to_human("everything went fine actually")
        self.assertFalse(rth["report"])

    def test_21_report_fix_suggestion_present(self):
        """report_to_human always includes fix_suggestion key."""
        proto, ctx = _fresh()
        rth = proto.report_to_human("FATAL: database corrupt — disk I/O error")
        self.assertIn("fix_suggestion", rth)
        self.assertTrue(len(rth["fix_suggestion"]) > 0)


class TestExtractErrorText(unittest.TestCase):
    """Tests 22-23: _extract_error_text utility."""

    def test_22_extract_from_various_types(self):
        """_extract_error_text handles str, Exception, dict, None."""
        self.assertEqual(_extract_error_text(None), "")
        self.assertEqual(_extract_error_text("plain error"), "plain error")
        exc_text = _extract_error_text(ValueError("bad value"))
        self.assertIn("ValueError", exc_text)
        dict_text = _extract_error_text({"error": "not found"})
        self.assertIn("not found", dict_text)

    def test_23_extract_from_nested_dict(self):
        """_extract_error_text picks up 'message' and 'stderr' keys."""
        msg_text = _extract_error_text({"message": "something went wrong"})
        self.assertIn("something went wrong", msg_text)
        stderr_text = _extract_error_text({"stderr": "timeout occurred"})
        self.assertIn("timeout", stderr_text)


class TestFunctionalAPI(unittest.TestCase):
    """Tests 24-25: module-level functional API wrappers."""

    def test_24_functional_before_after(self):
        """Module-level before_action and after_action work without class."""
        ctx = AgentContext(agent_id="functional-test", action_limit=5)
        allowed = ap.before_action(ctx)
        self.assertTrue(allowed)
        entry = ap.after_action(None, ctx, error_text="ReadTimeoutError: request timed out")
        self.assertIsNotNone(entry)
        self.assertEqual(entry["priority"], "P2")

    def test_25_functional_should_retry_and_report(self):
        """Module-level should_retry and report_to_human work correctly."""
        decision = ap.should_retry("429 rate limit", attempt=1)
        self.assertTrue(decision["retry"])
        rth = ap.report_to_human("OOM killer: process killed")
        self.assertTrue(rth["report"])


class TestGetEntries(unittest.TestCase):
    """Tests 26-27: get_entries and get_p1_entries."""

    def test_26_get_entries_empty_initially(self):
        """New AgentProtocol has no entries before any action."""
        proto = AgentProtocol(dry_run=True)
        self.assertEqual(proto.get_entries(), [])

    def test_27_get_p1_entries_filters_correctly(self):
        """get_p1_entries returns only P1 entries."""
        proto, ctx = _fresh()
        proto.before_action(ctx)
        proto.after_action(None, ctx, error_text="429 rate limit")
        proto.before_action(ctx)
        proto.after_action(None, ctx, error_text="segfault core dump")
        p1 = proto.get_p1_entries()
        self.assertEqual(len(p1), 1)
        self.assertEqual(p1[0]["priority"], "P1")


class TestAgentContext(unittest.TestCase):
    """Tests 28-29: AgentContext behaviour."""

    def test_28_context_session_id_auto_generated(self):
        """AgentContext auto-generates a session_id when not provided."""
        ctx = AgentContext(agent_id="test")
        self.assertIsNotNone(ctx.session_id)
        self.assertGreater(len(ctx.session_id), 0)

    def test_29_context_explicit_session_id(self):
        """AgentContext uses provided session_id."""
        ctx = AgentContext(agent_id="test", session_id="my-session-123")
        self.assertEqual(ctx.session_id, "my-session-123")


class TestDryRun(unittest.TestCase):
    """Test 30: dry_run=True produces no ledger file."""

    def test_30_dry_run_no_file_written(self):
        """dry_run=True: entries recorded in memory but no file written."""
        import tempfile
        with tempfile.TemporaryDirectory() as tmpdir:
            ledger_path = os.path.join(tmpdir, "ledger.jsonl")
            proto = AgentProtocol(ledger_path=ledger_path, dry_run=True)
            ctx = AgentContext(agent_id="dry-run-test")
            proto.before_action(ctx)
            proto.after_action(None, ctx, error_text="429 rate limit")
            self.assertGreater(len(proto.get_entries()), 0)
            self.assertFalse(os.path.exists(ledger_path))


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(sys.modules[__name__])
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
