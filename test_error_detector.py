# test_error_detector.py — isolated tests, KingDarkMN 🧛
# Dummy data only. No network, no writes (uses --dry-run / temp files).
# Run: python3 test_error_detector.py
import json
import os
import sys
import tempfile

import error_detector as ed

passed = failed = 0


def check(name, condition):
    global passed, failed
    if condition:
        passed += 1
    else:
        failed += 1
        print("FAIL", name)


# ---------------------------------------------------------------------------
# Helper — write a temp log and detect errors with dry_run=True
# ---------------------------------------------------------------------------
def _detect(lines, extra_ledger_lines=None):
    """Write lines to a temp log and run detect_errors with dry_run=True.

    If extra_ledger_lines is provided, write them to ledger.jsonl next to
    the log first (simulating pre-existing ledger entries).
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        log_path = os.path.join(tmpdir, "app.log")
        ledger_path = os.path.join(tmpdir, "ledger.jsonl")
        with open(log_path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        if extra_ledger_lines:
            with open(ledger_path, "w", encoding="utf-8") as fh:
                for line in extra_ledger_lines:
                    fh.write(json.dumps(line) + "\n")
        return ed.detect_errors(log_path, dry_run=True)


# ---------------------------------------------------------------------------
# Test 1: P1 — crash keyword detected
# ---------------------------------------------------------------------------
result = _detect(["FATAL: segmentation fault in worker thread"])
check("T01 crash P1 detected",
      result.get("new") == 1 and result["findings"][0]["priority"] == "P1")

# Test 2: P1 — unhandled exception (Traceback)
result = _detect(["Traceback (most recent call last):",
                  "    File 'app.py', line 42, in run",
                  "RuntimeError: unexpected state"])
check("T02 unhandled_exception P1",
      any(f["priority"] == "P1" and "exception" in f["pattern"]
          for f in result["findings"]))

# Test 3: P1 — DB corruption
result = _detect(["PRAGMA integrity_check FAIL — database corrupt"])
check("T03 db_corruption P1",
      result.get("new", 0) >= 1
      and result["findings"][0]["priority"] == "P1"
      and result["findings"][0]["pattern"] == "db_corruption")

# Test 4: P2 — rate limit (HTTP 429)
result = _detect(["HTTP 429 Too Many Requests — retry after 60s"])
check("T04 rate_limit P2",
      result.get("new") == 1 and result["findings"][0]["priority"] == "P2"
      and result["findings"][0]["pattern"] == "rate_limit")

# Test 5: P2 — auth error
result = _detect(["401 Unauthorized: invalid API key provided"])
check("T05 auth_error P2",
      result.get("new") == 1 and result["findings"][0]["priority"] == "P2"
      and result["findings"][0]["pattern"] == "auth_error")

# Test 6: P2 — timeout
result = _detect(["Request timed out after 30s — connection timeout"])
check("T06 timeout P2",
      result.get("new") == 1 and result["findings"][0]["priority"] == "P2"
      and result["findings"][0]["pattern"] == "timeout")

# Test 7: P3 — deprecation warning
result = _detect(["DeprecatedWarning: use new_api() instead of old_api()"])
check("T07 deprecation P3",
      result.get("new") == 1 and result["findings"][0]["priority"] == "P3")

# Test 8: P3 — generic warning
result = _detect(["WARNING: disk space low, 95% used"])
check("T08 warning P3",
      result.get("new") == 1 and result["findings"][0]["priority"] == "P3")

# Test 9: clean log — no findings
result = _detect(["INFO: server started on port 8080",
                  "INFO: request processed successfully",
                  "DEBUG: cache hit ratio 0.95"])
check("T09 clean log — zero findings", result.get("new") == 0)

# Test 10: deduplication — same line twice gives only 1 finding
line = "HTTP 429 Too Many Requests"
result_first = _detect([line])
fp = result_first["findings"][0]["fingerprint"]
# Pre-populate ledger with that fingerprint
pre_entry = {
    "fingerprint": fp,
    "priority": "P2",
    "pattern": "rate_limit",
    "excerpt": line,
}
result_dup = _detect([line], extra_ledger_lines=[pre_entry])
check("T10 deduplication — duplicate skipped",
      result_dup.get("new") == 0 and result_dup.get("skipped_duplicate") == 1)

# Test 11: missing log file returns error key
result = ed.detect_errors("/nonexistent/path/to/app.log", dry_run=True)
check("T11 missing log — error returned", "error" in result)

# Test 12: dry_run does not write ledger.jsonl
with tempfile.TemporaryDirectory() as tmpdir:
    log_path = os.path.join(tmpdir, "app.log")
    ledger_path = os.path.join(tmpdir, "ledger.jsonl")
    with open(log_path, "w") as fh:
        fh.write("FATAL: segfault\n")
    ed.detect_errors(log_path, dry_run=True)
    check("T12 dry_run — ledger not created", not os.path.isfile(ledger_path))

# Test 13: non-dry-run writes ledger.jsonl
with tempfile.TemporaryDirectory() as tmpdir:
    log_path = os.path.join(tmpdir, "app.log")
    ledger_path = os.path.join(tmpdir, "ledger.jsonl")
    with open(log_path, "w") as fh:
        fh.write("FATAL: segfault\n")
    result = ed.detect_errors(log_path, dry_run=False)
    check("T13 non-dry-run — ledger written and finding count matches",
          os.path.isfile(ledger_path) and result["new"] >= 1)

# Test 14: multi-line log — mixed priorities
result = _detect([
    "INFO: startup complete",
    "HTTP 429 Too Many Requests",
    "FATAL: segmentation fault",
    "DeprecatedWarning: old_api removed in v2",
])
priorities = {f["priority"] for f in result["findings"]}
check("T14 mixed priorities — P1, P2, P3 all detected",
      "P1" in priorities and "P2" in priorities and "P3" in priorities)

# Test 15: SSH key error detected as P2
result = _detect([
    "WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED! — host key mismatch"
])
check("T15 ssh_key_error P2",
      result.get("new") >= 1
      and result["findings"][0]["priority"] == "P2"
      and result["findings"][0]["pattern"] == "ssh_key_error")

# Test 16: data loss P1
result = _detect(["ERROR: data loss detected — records lost during migration"])
check("T16 data_loss P1",
      result.get("new") >= 1
      and result["findings"][0]["priority"] == "P1"
      and result["findings"][0]["pattern"] == "data_loss")

# Test 17: fingerprint is 8 hex chars
result = _detect(["HTTP 429 Too Many Requests — please slow down"])
fp = result["findings"][0]["fingerprint"] if result["findings"] else ""
check("T17 fingerprint is sha8 (8 hex chars)",
      len(fp) == 8 and all(c in "0123456789abcdef" for c in fp))

# Test 18: excerpt is capped at 200 chars
long_line = "WARNING: " + "x" * 300
result = _detect([long_line])
excerpt = result["findings"][0]["excerpt"] if result["findings"] else ""
check("T18 excerpt capped at 200 chars", len(excerpt) <= 200)

# Test 19: cooldown keyword triggers rate_limit P2
result = _detect(["provider cooling down — please wait 120s"])
check("T19 cooldown → rate_limit P2",
      result.get("new") >= 1
      and result["findings"][0]["pattern"] == "rate_limit")

# Test 20: OOM killer crash detected as P1
result = _detect(["kernel: Out-of-memory-kill process 12345 worker"])
check("T20 oom_killer → crash P1",
      result.get("new") >= 1
      and result["findings"][0]["priority"] == "P1"
      and result["findings"][0]["pattern"] == "crash")

# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print(f"\n{'OK' if failed == 0 else 'FAILED'} — "
          f"error_detector: {passed} passed, {failed} failed")
    raise SystemExit(0 if failed == 0 else 1)
