# test_auto_fix_gate.py — isolated tests, KingDarkMN 🧛
# Dummy data only. No network, no writes.
# Run: python3 test_auto_fix_gate.py
import json
import os
import sys
import tempfile

import auto_fix_gate as afg

passed = failed = 0


def check(name, condition):
    global passed, failed
    if condition:
        passed += 1
    else:
        failed += 1
        print("FAIL", name)


# ---------------------------------------------------------------------------
# Helper — write a temp ledger.jsonl and build a report from it
# ---------------------------------------------------------------------------
def _report(entries, unresolved_only=False):
    with tempfile.TemporaryDirectory() as tmpdir:
        ledger_path = os.path.join(tmpdir, "ledger.jsonl")
        with open(ledger_path, "w", encoding="utf-8") as fh:
            for entry in entries:
                fh.write(json.dumps(entry) + "\n")
        return afg.build_report(ledger_path, unresolved_only=unresolved_only)


def _make_entry(priority="P2", pattern="rate_limit",
                excerpt="HTTP 429 Too Many Requests",
                fingerprint="abcd1234", resolved=False):
    return {
        "priority": priority,
        "pattern": pattern,
        "excerpt": excerpt,
        "fingerprint": fingerprint,
        "resolved": resolved,
        "version": "1.15.0",
        "attribution": "KingDarkMN 🧛",
    }


# ---------------------------------------------------------------------------
# Test 1: 429 rate_limit → fix contains "cooldown"
# ---------------------------------------------------------------------------
report = _report([_make_entry(priority="P2", pattern="rate_limit",
                              excerpt="HTTP 429 retry-after: 30")])
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "rate_limit"), None)
check("T01 rate_limit fix contains 'cooldown'",
      suggestion is not None and "cooldown" in suggestion["fix"].lower())

# Test 2: rate_limit — wait seconds extracted from excerpt
report = _report([_make_entry(priority="P2", pattern="rate_limit",
                              excerpt="429 Too Many Requests retry-after: 90")])
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "rate_limit"), None)
check("T02 wait seconds extracted",
      suggestion is not None and "90" in suggestion["fix"])

# Test 3: auth_error → Cloudflare 403 fix
report = _report([_make_entry(priority="P2", pattern="auth_error",
                              excerpt="403 Forbidden — cloudflare cf-ray blocked")])
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "auth_error"), None)
check("T03 cloudflare 403 → User-Agent fix",
      suggestion is not None and "user-agent" in suggestion["fix"].lower())

# Test 4: auth_error non-cloudflare → credential fix
report = _report([_make_entry(priority="P2", pattern="auth_error",
                              excerpt="401 Unauthorized: invalid API key")])
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "auth_error"), None)
check("T04 auth_error → credential fix",
      suggestion is not None and "credential" in suggestion["fix"].lower())

# Test 5: ssh_key_error → HostKeyAlgorithms fix
report = _report([_make_entry(priority="P2", pattern="ssh_key_error",
                              excerpt="host key mismatch — WARNING REMOTE HOST")])
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "ssh_key_error"), None)
check("T05 ssh_key_error → HostKeyAlgorithms fix",
      suggestion is not None and "hostkeyalgorithms" in suggestion["fix"].lower())

# Test 6: db_corruption → PRAGMA fix
report = _report([_make_entry(priority="P1", pattern="db_corruption",
                              excerpt="PRAGMA integrity_check FAIL")])
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "db_corruption"), None)
check("T06 db_corruption → PRAGMA integrity_check fix",
      suggestion is not None and "pragma" in suggestion["fix"].lower())

# Test 7: empty ledger → zero suggestions
report = _report([])
check("T07 empty ledger — zero suggestions",
      report["total_entries"] == 0 and report["suggestions"] == [])

# Test 8: missing ledger file — returns empty list from load_ledger
result = afg.load_ledger("/nonexistent/ledger.jsonl")
check("T08 missing ledger — load_ledger returns empty list", result == [])

# Test 9: unresolved_only=True filters resolved entries
entries = [
    _make_entry(pattern="rate_limit", fingerprint="fp01", resolved=False),
    _make_entry(pattern="timeout", fingerprint="fp02", resolved=True),
]
report = _report(entries, unresolved_only=True)
check("T09 unresolved_only filters resolved",
      report["total_entries"] == 1
      and all(s["pattern"] != "timeout" for s in report["suggestions"]))

# Test 10: suggestions sorted P1 before P2 before P3
entries = [
    _make_entry(priority="P3", pattern="warning", fingerprint="fp10a"),
    _make_entry(priority="P1", pattern="crash", fingerprint="fp10b"),
    _make_entry(priority="P2", pattern="rate_limit", fingerprint="fp10c"),
]
report = _report(entries)
priorities_order = [s["priority"] for s in report["suggestions"]]
check("T10 suggestions sorted P1 before P2 before P3",
      priorities_order.index("P1") < priorities_order.index("P2") < priorities_order.index("P3"))

# Test 11: count field sums multiple entries of same pattern
entries = [
    _make_entry(pattern="rate_limit", fingerprint="fp11a"),
    _make_entry(pattern="rate_limit", fingerprint="fp11b"),
    _make_entry(pattern="rate_limit", fingerprint="fp11c"),
]
report = _report(entries)
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "rate_limit"), None)
check("T11 count field accumulates correctly",
      suggestion is not None and suggestion["count"] == 3)

# Test 12: requires_user_approval is True in every suggestion
entries = [
    _make_entry(priority="P1", pattern="crash", fingerprint="fp12a"),
    _make_entry(priority="P2", pattern="timeout", fingerprint="fp12b"),
]
report = _report(entries)
check("T12 all suggestions have requires_user_approval=True",
      all(s.get("requires_user_approval") is True
          for s in report["suggestions"]))

# Test 13: report contains attribution and note
report = _report([_make_entry()])
check("T13 report contains attribution and note",
      "KingDarkMN" in report.get("attribution", "")
      and "SUGGESTIONS ONLY" in report.get("note", ""))

# Test 14: crash → core dump fix
report = _report([_make_entry(priority="P1", pattern="crash",
                              excerpt="FATAL: segfault in worker")])
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "crash"), None)
check("T14 crash → core dump fix contains 'core dump'",
      suggestion is not None and "core dump" in suggestion["fix"].lower())

# Test 15: data_loss → backup fix
report = _report([_make_entry(priority="P1", pattern="data_loss",
                              excerpt="ERROR: records lost during migration")])
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "data_loss"), None)
check("T15 data_loss → backup restore fix",
      suggestion is not None and "backup" in suggestion["fix"].lower())

# Test 16: timeout → backoff fix
report = _report([_make_entry(priority="P2", pattern="timeout",
                              excerpt="Request timed out after 30s")])
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "timeout"), None)
check("T16 timeout → backoff fix",
      suggestion is not None and "backoff" in suggestion["fix"].lower())

# Test 17: deprecation → migration fix
report = _report([_make_entry(priority="P3", pattern="deprecation",
                              excerpt="DeprecatedWarning: use new_api()")])
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "deprecation"), None)
check("T17 deprecation → migration fix",
      suggestion is not None and "migrat" in suggestion["fix"].lower())

# Test 18: malformed JSON line in ledger is handled gracefully
with tempfile.TemporaryDirectory() as tmpdir:
    ledger_path = os.path.join(tmpdir, "ledger.jsonl")
    with open(ledger_path, "w") as fh:
        fh.write("{bad json\n")
        fh.write(json.dumps(_make_entry()) + "\n")
    loaded = afg.load_ledger(ledger_path)
    check("T18 malformed JSON line — does not raise, rest loaded",
          len(loaded) == 2)  # one parse_error entry + one valid

# Test 19: unhandled_exception → try/except fix
report = _report([_make_entry(priority="P1", pattern="unhandled_exception",
                              excerpt="RuntimeError: unexpected state")])
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "unhandled_exception"), None)
check("T19 unhandled_exception → try/except fix",
      suggestion is not None and "try" in suggestion["fix"].lower())

# Test 20: example_excerpt is capped at 120 chars
long_excerpt = "WARNING: " + "y" * 300
report = _report([_make_entry(priority="P3", pattern="warning",
                              excerpt=long_excerpt)])
suggestion = next((s for s in report["suggestions"]
                   if s["pattern"] == "warning"), None)
check("T20 example_excerpt capped at 120 chars",
      suggestion is not None and len(suggestion["example_excerpt"]) <= 120)

# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print(f"\n{'OK' if failed == 0 else 'FAILED'} — "
          f"auto_fix_gate: {passed} passed, {failed} failed")
    raise SystemExit(0 if failed == 0 else 1)
