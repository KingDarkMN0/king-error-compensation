# test_ledger_view.py — isolated tests for ledger_view.py, KingDarkMN 🧛
# Dummy data only. No network. No external deps. stdlib only.
# Run: python3 test_ledger_view.py
import json
import os
import sys
import tempfile

import ledger_view as lv

passed = failed = 0


def check(name, condition):
    global passed, failed
    if condition:
        passed += 1
    else:
        failed += 1
        print("FAIL", name)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _write_ledger(entries, tmpdir):
    path = os.path.join(tmpdir, "ledger.jsonl")
    with open(path, "w", encoding="utf-8") as fh:
        for e in entries:
            fh.write(json.dumps(e) + "\n")
    return path


def _make_entry(priority="P2", resolved=False, category="rate_limit",
                description="HTTP 429", fix="cooldown", prevention="backoff",
                fingerprint="abcd1234", ts="2026-12-25T10:00:00Z"):
    return {
        "ts": ts,
        "priority": priority,
        "category": category,
        "description": description,
        "fix": fix,
        "prevention": prevention,
        "fingerprint": fingerprint,
        "resolved": resolved,
    }


# ---------------------------------------------------------------------------
# T01 — load_ledger returns empty list for missing file
# ---------------------------------------------------------------------------
check("T01 load_ledger missing file → empty list",
      lv.load_ledger("/nonexistent/does_not_exist.jsonl") == [])

# ---------------------------------------------------------------------------
# T02 — load_ledger reads valid JSONL correctly
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = _write_ledger([_make_entry("P1"), _make_entry("P2")], tmpdir)
    entries = lv.load_ledger(path)
    check("T02 load_ledger reads 2 entries", len(entries) == 2)

# ---------------------------------------------------------------------------
# T03 — load_ledger tolerates malformed JSON lines (parse_error)
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = os.path.join(tmpdir, "ledger.jsonl")
    with open(path, "w") as fh:
        fh.write('{"priority":"P1","resolved":false}\n')
        fh.write("not-valid-json\n")
        fh.write('{"priority":"P3","resolved":true}\n')
    entries = lv.load_ledger(path)
    parse_errors = [e for e in entries if "_parse_error" in e]
    check("T03 malformed line is parse_error", len(parse_errors) == 1)

# ---------------------------------------------------------------------------
# T04 — filter_entries — priority filter works
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = _write_ledger([
        _make_entry("P1", fingerprint="fp111111"),
        _make_entry("P2", fingerprint="fp222222"),
        _make_entry("P3", fingerprint="fp333333"),
    ], tmpdir)
    entries = lv.load_ledger(path)
    p1_only = lv.filter_entries(entries, priority="P1")
    check("T04 filter_entries P1 only → 1 entry",
          len(p1_only) == 1 and p1_only[0]["priority"] == "P1")

# ---------------------------------------------------------------------------
# T05 — filter_entries — unresolved_only filter works
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = _write_ledger([
        _make_entry("P1", resolved=False, fingerprint="fp000001"),
        _make_entry("P2", resolved=True,  fingerprint="fp000002"),
        _make_entry("P3", resolved=False, fingerprint="fp000003"),
    ], tmpdir)
    entries = lv.load_ledger(path)
    unresolved = lv.filter_entries(entries, unresolved_only=True)
    check("T05 filter_entries unresolved_only → 2 entries",
          len(unresolved) == 2)

# ---------------------------------------------------------------------------
# T06 — filter_entries — combined priority + unresolved
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = _write_ledger([
        _make_entry("P1", resolved=False, fingerprint="fp111001"),
        _make_entry("P1", resolved=True,  fingerprint="fp111002"),
        _make_entry("P2", resolved=False, fingerprint="fp222001"),
    ], tmpdir)
    entries = lv.load_ledger(path)
    result = lv.filter_entries(entries, priority="P1", unresolved_only=True)
    check("T06 P1 + unresolved → only 1 match", len(result) == 1)

# ---------------------------------------------------------------------------
# T07 — compute_stats — totals correct
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = _write_ledger([
        _make_entry("P1", resolved=False, fingerprint="fp7a"),
        _make_entry("P2", resolved=True,  fingerprint="fp7b"),
        _make_entry("P3", resolved=False, fingerprint="fp7c"),
    ], tmpdir)
    entries = lv.load_ledger(path)
    stats = lv.compute_stats(entries)
    check("T07 compute_stats total/resolved/unresolved correct",
          stats["total"] == 3 and stats["resolved"] == 1 and stats["unresolved"] == 2)

# ---------------------------------------------------------------------------
# T08 — compute_stats — by_priority distribution
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = _write_ledger([
        _make_entry("P1", fingerprint="fp8a"),
        _make_entry("P1", fingerprint="fp8b"),
        _make_entry("P2", fingerprint="fp8c"),
        _make_entry("P3", fingerprint="fp8d"),
    ], tmpdir)
    entries = lv.load_ledger(path)
    stats = lv.compute_stats(entries)
    bp = stats["by_priority"]
    check("T08 by_priority counts P1=2 P2=1 P3=1",
          bp["P1"] == 2 and bp["P2"] == 1 and bp["P3"] == 1)

# ---------------------------------------------------------------------------
# T09 — compute_stats — parse_errors counted
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = os.path.join(tmpdir, "ledger.jsonl")
    with open(path, "w") as fh:
        fh.write("bad json line\n")
        fh.write('{"priority":"P2","resolved":false}\n')
    entries = lv.load_ledger(path)
    stats = lv.compute_stats(entries)
    check("T09 parse_errors count = 1", stats["parse_errors"] == 1)

# ---------------------------------------------------------------------------
# T10 — render_entry — P1 entry contains 'P1' text
# ---------------------------------------------------------------------------
entry = _make_entry("P1", resolved=False)
entry["_line"] = 1
rendered = lv.render_entry(entry, use_colour=False, index=1)
check("T10 render_entry P1 contains 'P1'", "P1" in rendered)

# ---------------------------------------------------------------------------
# T11 — render_entry — resolved flag shown
# ---------------------------------------------------------------------------
entry_res = _make_entry("P2", resolved=True)
entry_res["_line"] = 1
rendered_res = lv.render_entry(entry_res, use_colour=False, index=1)
check("T11 render_entry resolved flag visible",
      "resolved" in rendered_res.lower())

# ---------------------------------------------------------------------------
# T12 — render_entry — parse error variant
# ---------------------------------------------------------------------------
bad_entry = {"_parse_error": "broken line here", "_line": 5}
rendered_bad = lv.render_entry(bad_entry, use_colour=False, index=3)
check("T12 render_entry parse_error variant contains 'PARSE ERROR'",
      "PARSE ERROR" in rendered_bad)

# ---------------------------------------------------------------------------
# T13 — render_entries — empty list returns no-match message
# ---------------------------------------------------------------------------
rendered_empty = lv.render_entries([], use_colour=False)
check("T13 render_entries empty → no-match message",
      "no entries" in rendered_empty.lower())

# ---------------------------------------------------------------------------
# T14 — main --stats --json returns valid JSON with totals
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = _write_ledger([
        _make_entry("P1", fingerprint="fp14a"),
        _make_entry("P2", fingerprint="fp14b"),
    ], tmpdir)
    import io
    from contextlib import redirect_stdout
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = lv.main(["--file", path, "--stats", "--json"])
    data = json.loads(buf.getvalue())
    check("T14 main --stats --json has 'total'=2",
          code == 0 and data.get("total") == 2)

# ---------------------------------------------------------------------------
# T15 — main --json without filters returns all entries
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = _write_ledger([
        _make_entry("P1", fingerprint="fp15a"),
        _make_entry("P3", fingerprint="fp15b"),
    ], tmpdir)
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = lv.main(["--file", path, "--json"])
    data = json.loads(buf.getvalue())
    check("T15 main --json shown=2",
          code == 0 and data.get("shown") == 2)

# ---------------------------------------------------------------------------
# T16 — main --priority P2 --json filters correctly
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = _write_ledger([
        _make_entry("P1", fingerprint="fp16a"),
        _make_entry("P2", fingerprint="fp16b"),
        _make_entry("P2", fingerprint="fp16c"),
    ], tmpdir)
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = lv.main(["--file", path, "--priority", "P2", "--json"])
    data = json.loads(buf.getvalue())
    check("T16 --priority P2 → shown=2",
          code == 0 and data.get("shown") == 2)

# ---------------------------------------------------------------------------
# T17 — main returns 1 for missing file
# ---------------------------------------------------------------------------
import io
buf = io.StringIO()
from contextlib import redirect_stderr
with redirect_stderr(buf):
    code = lv.main(["--file", "/no/such/ledger.jsonl"])
check("T17 missing file → exit code 1", code == 1)

# ---------------------------------------------------------------------------
# T18 — render_stats output contains expected labels
# ---------------------------------------------------------------------------
stats = {
    "total": 10, "resolved": 4, "unresolved": 6,
    "by_priority": {"P1": 2, "P2": 5, "P3": 3},
    "parse_errors": 0,
}
rendered_stats = lv.render_stats(stats, use_colour=False)
check("T18 render_stats contains 'Total' and 'Unresolved'",
      "Total" in rendered_stats and "Unresolved" in rendered_stats)

# ---------------------------------------------------------------------------
# T19 — load_ledger skips blank lines
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = os.path.join(tmpdir, "ledger.jsonl")
    with open(path, "w") as fh:
        fh.write("\n")
        fh.write('{"priority":"P1","resolved":false}\n')
        fh.write("\n\n")
    entries = lv.load_ledger(path)
    check("T19 blank lines skipped → 1 entry", len(entries) == 1)

# ---------------------------------------------------------------------------
# T20 — _colour helper strips colour when use_colour=False
# ---------------------------------------------------------------------------
raw = lv._colour("hello", lv._RED, use_colour=False)
check("T20 _colour no-colour → plain text equals input", raw == "hello")

# ---------------------------------------------------------------------------
# T21 — filter_entries keeps parse_error entries even with priority filter
# ---------------------------------------------------------------------------
parse_err_entry = {"_parse_error": "broken", "_line": 1}
normal_entry = _make_entry("P2", fingerprint="fp21a")
normal_entry["_line"] = 2
result = lv.filter_entries([parse_err_entry, normal_entry], priority="P1")
check("T21 parse_error entry always passes priority filter",
      any("_parse_error" in e for e in result))

# ---------------------------------------------------------------------------
# T22 — compute_stats with empty input returns all zeros
# ---------------------------------------------------------------------------
stats_empty = lv.compute_stats([])
check("T22 compute_stats empty list → total=0 unresolved=0",
      stats_empty["total"] == 0 and stats_empty["unresolved"] == 0)

# ---------------------------------------------------------------------------
# T23 — render_entry contains fingerprint text
# ---------------------------------------------------------------------------
entry_fp = _make_entry("P3", fingerprint="deadbeef")
entry_fp["_line"] = 1
rendered_fp = lv.render_entry(entry_fp, use_colour=False, index=1)
check("T23 render_entry contains fingerprint", "deadbeef" in rendered_fp)

# ---------------------------------------------------------------------------
# T24 — _supports_colour returns bool
# ---------------------------------------------------------------------------
result_colour = lv._supports_colour()
check("T24 _supports_colour returns bool", isinstance(result_colour, bool))

# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print(f"\n{'OK' if failed == 0 else 'FAILED'} — "
          f"ledger_view: {passed} passed, {failed} failed")
    raise SystemExit(0 if failed == 0 else 1)
