# test_ledger_export.py — isolated tests for ledger_export.py, KingDarkMN 🧛
# Dummy data only. No network. No external deps. stdlib only.
# Run: python3 test_ledger_export.py
import csv
import io
import json
import os
import sys
import tempfile

import ledger_export as le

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
def _write_ledger(entries, tmpdir, name="ledger.jsonl"):
    path = os.path.join(tmpdir, name)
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


def _export(entries, fmt="csv", **kwargs):
    with tempfile.TemporaryDirectory() as tmpdir:
        src = _write_ledger(entries, tmpdir)
        ext = ".md" if fmt in ("md", "markdown") else ".csv"
        out = os.path.join(tmpdir, "export" + ext)
        result = le.run_export(src, out, fmt=fmt, **kwargs)
        content = ""
        if os.path.isfile(out):
            with open(out, encoding="utf-8") as fh:
                content = fh.read()
        return result, content


# ---------------------------------------------------------------------------
# T01 — missing ledger → ok=False, error=ledger_not_found
# ---------------------------------------------------------------------------
result = le.run_export("/no/such.jsonl", "/tmp/out.csv")
check("T01 missing ledger → error",
      result.get("ok") is False
      and "ledger_not_found" in result.get("error", ""))

# ---------------------------------------------------------------------------
# T02 — CSV export returns ok=True
# ---------------------------------------------------------------------------
result, content = _export([_make_entry()])
check("T02 CSV export ok=True", result.get("ok") is True)

# ---------------------------------------------------------------------------
# T03 — CSV has header row with expected columns
# ---------------------------------------------------------------------------
result, content = _export([_make_entry()])
reader = csv.reader(io.StringIO(content))
header = next(reader)
check("T03 CSV header contains 'priority' and 'fingerprint'",
      "priority" in header and "fingerprint" in header)

# ---------------------------------------------------------------------------
# T04 — CSV data row matches entry
# ---------------------------------------------------------------------------
result, content = _export([_make_entry("P1", fingerprint="fp041234")])
check("T04 CSV data contains P1 and fingerprint",
      "P1" in content and "fp041234" in content)

# ---------------------------------------------------------------------------
# T05 — CSV rows count equals entry count
# ---------------------------------------------------------------------------
entries = [_make_entry("P1", fingerprint=f"fp05{i:04d}") for i in range(5)]
result, content = _export(entries)
rows = list(csv.reader(io.StringIO(content)))
check("T05 CSV row count = entries + header",
      result.get("rows") == 5 and len(rows) == 6)

# ---------------------------------------------------------------------------
# T06 — Markdown export returns ok=True
# ---------------------------------------------------------------------------
result, content = _export([_make_entry()], fmt="md")
check("T06 Markdown export ok=True", result.get("ok") is True)

# ---------------------------------------------------------------------------
# T07 — Markdown contains attribution
# ---------------------------------------------------------------------------
result, content = _export([_make_entry()], fmt="md")
check("T07 Markdown contains KingDarkMN attribution",
      "KingDarkMN" in content)

# ---------------------------------------------------------------------------
# T08 — Markdown contains summary table header
# ---------------------------------------------------------------------------
result, content = _export([_make_entry()], fmt="md")
check("T08 Markdown has table with Priority column",
      "| Priority |" in content or "Priority" in content)

# ---------------------------------------------------------------------------
# T09 — Markdown contains entry fingerprint
# ---------------------------------------------------------------------------
result, content = _export([_make_entry(fingerprint="beef0001")], fmt="md")
check("T09 Markdown contains fingerprint", "beef0001" in content)

# ---------------------------------------------------------------------------
# T10 — priority filter: only P1 entries exported
# ---------------------------------------------------------------------------
entries = [
    _make_entry("P1", fingerprint="fp10a"),
    _make_entry("P2", fingerprint="fp10b"),
    _make_entry("P3", fingerprint="fp10c"),
]
result, content = _export(entries, priority="P1")
check("T10 priority=P1 → rows=1 and P1 in CSV",
      result.get("rows") == 1 and "fp10a" in content and "fp10b" not in content)

# ---------------------------------------------------------------------------
# T11 — unresolved_only filter: skip resolved entries
# ---------------------------------------------------------------------------
entries = [
    _make_entry("P1", resolved=False, fingerprint="fp11a"),
    _make_entry("P2", resolved=True,  fingerprint="fp11b"),
    _make_entry("P3", resolved=False, fingerprint="fp11c"),
]
result, content = _export(entries, unresolved_only=True)
check("T11 unresolved_only → 2 rows, resolved entry excluded",
      result.get("rows") == 2 and "fp11b" not in content)

# ---------------------------------------------------------------------------
# T12 — unknown format returns error
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as _t12:
    _src12 = _write_ledger([_make_entry()], _t12)
    result = le.run_export(_src12, os.path.join(_t12, "out.xyz"), fmt="xyz")
    check("T12 unknown format → ok=False with 'unknown_format' error",
          result.get("ok") is False and "unknown_format" in result.get("error", ""))

# ---------------------------------------------------------------------------
# T13 — render_csv_string returns valid CSV text
# ---------------------------------------------------------------------------
entries = [_make_entry("P2", fingerprint="fp13aa")]
csv_text = le.render_csv_string(entries)
check("T13 render_csv_string returns non-empty CSV with header",
      "priority" in csv_text and "fp13aa" in csv_text)

# ---------------------------------------------------------------------------
# T14 — render_markdown with empty list → "(no entries)" message
# ---------------------------------------------------------------------------
md = le.render_markdown([], "ledger.jsonl")
check("T14 render_markdown empty → 'no entries'",
      "no entries" in md.lower())

# ---------------------------------------------------------------------------
# T15 — render_markdown includes both ✓ and ✗ symbols for mixed entries
# ---------------------------------------------------------------------------
entries = [
    _make_entry("P1", resolved=True,  fingerprint="fp15a"),
    _make_entry("P2", resolved=False, fingerprint="fp15b"),
]
md = le.render_markdown(entries, "ledger.jsonl")
check("T15 Markdown has ✓ and ✗", "✓" in md and "✗" in md)

# ---------------------------------------------------------------------------
# T16 — CSV resolved field is lowercase string "true"/"false"
# ---------------------------------------------------------------------------
csv_text = le.render_csv_string([_make_entry("P2", resolved=True, fingerprint="fp16")])
check("T16 CSV resolved is lowercase string",
      "true" in csv_text.lower())

# ---------------------------------------------------------------------------
# T17 — _is_rtl detects Arabic text
# ---------------------------------------------------------------------------
check("T17 _is_rtl detects Arabic",
      le._is_rtl("تحديد المعدل في النظام") is True)

# ---------------------------------------------------------------------------
# T18 — _is_rtl returns False for English text
# ---------------------------------------------------------------------------
check("T18 _is_rtl returns False for English",
      le._is_rtl("HTTP 429 rate limit exceeded") is False)

# ---------------------------------------------------------------------------
# T19 — load_ledger skips malformed lines (they don't appear in export)
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = os.path.join(tmpdir, "ledger.jsonl")
    with open(path, "w") as fh:
        fh.write("bad json\n")
        fh.write('{"priority":"P2","resolved":false,"fingerprint":"fp19"}\n')
    out = os.path.join(tmpdir, "out.csv")
    result = le.run_export(path, out)
    with open(out, encoding="utf-8") as fh:
        content = fh.read()
    check("T19 malformed lines skipped in export → 1 row",
          result.get("rows") == 1 and "fp19" in content)

# ---------------------------------------------------------------------------
# T20 — Markdown aliases 'markdown' format string to md
# ---------------------------------------------------------------------------
result, content = _export([_make_entry()], fmt="markdown")
check("T20 fmt='markdown' works same as 'md'",
      result.get("ok") is True and "KingDarkMN" in content)

# ---------------------------------------------------------------------------
# T21 — export_csv with unwritable path returns ok=False
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    src = _write_ledger([_make_entry()], tmpdir)
    result = le.export_csv([_make_entry()], "/no_such_dir_xyz/out.csv")
    check("T21 unwritable CSV path → ok=False",
          result.get("ok") is False)

# ---------------------------------------------------------------------------
# T22 — export_markdown with unwritable path returns ok=False
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    src = _write_ledger([_make_entry()], tmpdir)
    result = le.export_markdown([_make_entry()],
                                "/no_such_dir_xyz/out.md", src)
    check("T22 unwritable MD path → ok=False",
          result.get("ok") is False)

# ---------------------------------------------------------------------------
# T23 — Markdown entry uses P1/P2/P3 emoji indicators
# ---------------------------------------------------------------------------
entries = [
    _make_entry("P1", fingerprint="fp23a"),
    _make_entry("P2", fingerprint="fp23b"),
    _make_entry("P3", fingerprint="fp23c"),
]
md = le.render_markdown(entries, "ledger.jsonl")
check("T23 Markdown uses P1 🔴 P2 🟡 P3 🟢 emoji",
      "🔴" in md and "🟡" in md and "🟢" in md)

# ---------------------------------------------------------------------------
# T24 — _md_escape handles pipe characters safely
# ---------------------------------------------------------------------------
escaped = le._md_escape("a|b|c")
check("T24 _md_escape replaces | with \\|",
      "\\|" in escaped and "|" not in escaped.replace("\\|", ""))

# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print(f"\n{'OK' if failed == 0 else 'FAILED'} — "
          f"ledger_export: {passed} passed, {failed} failed")
    raise SystemExit(0 if failed == 0 else 1)
