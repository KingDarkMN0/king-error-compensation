# test_ledger_report.py — isolated tests for ledger_report.py, KingDarkMN 🧛
# Dummy data only. No network. No external deps. stdlib only.
# Run: python3 test_ledger_report.py
import json
import os
import sys
import tempfile

import ledger_report as lr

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


def _generate(entries, out_name="report.html"):
    """Write a temp ledger and generate the HTML report; return (result, out_path)."""
    with tempfile.TemporaryDirectory() as tmpdir:
        ledger_path = _write_ledger(entries, tmpdir)
        out_path = os.path.join(tmpdir, out_name)
        result = lr.generate_report(ledger_path, out_path)
        # Read html before tmpdir disappears
        html = ""
        if os.path.isfile(out_path):
            with open(out_path, encoding="utf-8") as fh:
                html = fh.read()
        return result, html


# ---------------------------------------------------------------------------
# T01 — generate_report returns ok=True for valid input
# ---------------------------------------------------------------------------
result, html = _generate([_make_entry()])
check("T01 generate_report ok=True", result.get("ok") is True)

# ---------------------------------------------------------------------------
# T02 — generate_report writes an HTML file
# ---------------------------------------------------------------------------
result, html = _generate([_make_entry()])
check("T02 output is non-empty HTML", len(html) > 100 and "<!DOCTYPE html>" in html)

# ---------------------------------------------------------------------------
# T03 — HTML contains priority badge text
# ---------------------------------------------------------------------------
result, html = _generate([_make_entry("P1")])
check("T03 HTML contains P1 badge", "P1" in html)

# ---------------------------------------------------------------------------
# T04 — generate_report returns error for missing ledger file
# ---------------------------------------------------------------------------
result = lr.generate_report("/nonexistent/no.jsonl", "/tmp/out.html")
check("T04 missing ledger → ok=False, error=ledger_not_found",
      result.get("ok") is False and "ledger_not_found" in result.get("error", ""))

# ---------------------------------------------------------------------------
# T05 — total in result matches entry count
# ---------------------------------------------------------------------------
entries = [
    _make_entry("P1", fingerprint="fp5a"),
    _make_entry("P2", fingerprint="fp5b"),
    _make_entry("P3", fingerprint="fp5c"),
]
result, html = _generate(entries)
check("T05 result total == 3", result.get("total") == 3)

# ---------------------------------------------------------------------------
# T06 — HTML contains RTL direction attribute for body
# ---------------------------------------------------------------------------
result, html = _generate([_make_entry()])
check("T06 HTML has direction attribute", 'dir=' in html)

# ---------------------------------------------------------------------------
# T07 — load_ledger returns empty for missing file
# ---------------------------------------------------------------------------
check("T07 load_ledger missing → empty list",
      lr.load_ledger("/no/such/file.jsonl") == [])

# ---------------------------------------------------------------------------
# T08 — load_ledger reads entries
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = _write_ledger([_make_entry("P1"), _make_entry("P3")], tmpdir)
    entries = lr.load_ledger(path)
    check("T08 load_ledger reads 2 entries", len(entries) == 2)

# ---------------------------------------------------------------------------
# T09 — load_ledger tolerates malformed JSON
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = os.path.join(tmpdir, "ledger.jsonl")
    with open(path, "w") as fh:
        fh.write("not-json\n")
        fh.write('{"priority":"P2","resolved":false}\n')
    entries = lr.load_ledger(path)
    parse_errors = [e for e in entries if "_parse_error" in e]
    check("T09 malformed line is parse_error entry", len(parse_errors) == 1)

# ---------------------------------------------------------------------------
# T10 — compute_stats total/resolved/unresolved
# ---------------------------------------------------------------------------
raw = [
    _make_entry("P1", resolved=False, fingerprint="fp10a"),
    _make_entry("P2", resolved=True,  fingerprint="fp10b"),
    _make_entry("P3", resolved=False, fingerprint="fp10c"),
]
with tempfile.TemporaryDirectory() as tmpdir:
    path = _write_ledger(raw, tmpdir)
    entries = lr.load_ledger(path)
    stats = lr.compute_stats(entries)
    check("T10 stats total=3 resolved=1 unresolved=2",
          stats["total"] == 3 and stats["resolved"] == 1 and stats["unresolved"] == 2)

# ---------------------------------------------------------------------------
# T11 — compute_stats by_priority distribution
# ---------------------------------------------------------------------------
raw = [
    _make_entry("P1", fingerprint="fp11a"),
    _make_entry("P1", fingerprint="fp11b"),
    _make_entry("P2", fingerprint="fp11c"),
]
with tempfile.TemporaryDirectory() as tmpdir:
    path = _write_ledger(raw, tmpdir)
    entries = lr.load_ledger(path)
    stats = lr.compute_stats(entries)
    check("T11 by_priority P1=2 P2=1 P3=0",
          stats["by_priority"]["P1"] == 2
          and stats["by_priority"]["P2"] == 1
          and stats["by_priority"]["P3"] == 0)

# ---------------------------------------------------------------------------
# T12 — _esc escapes HTML special chars
# ---------------------------------------------------------------------------
check("T12 _esc escapes < > & \"",
      lr._esc("<script>") == "&lt;script&gt;"
      and lr._esc("a&b") == "a&amp;b"
      and lr._esc('"x"') == "&quot;x&quot;")

# ---------------------------------------------------------------------------
# T13 — render_html contains attribution string
# ---------------------------------------------------------------------------
entries = [_make_entry("P2")]
stats = lr.compute_stats(entries)
html_str = lr.render_html(entries, stats, "ledger.jsonl")
check("T13 render_html contains KingDarkMN attribution",
      "KingDarkMN" in html_str)

# ---------------------------------------------------------------------------
# T14 — render_html contains table header columns
# ---------------------------------------------------------------------------
entries = [_make_entry("P1")]
stats = lr.compute_stats(entries)
html_str = lr.render_html(entries, stats, "ledger.jsonl")
check("T14 render_html table has Priority and Fingerprint headers",
      "Priority" in html_str and "Fingerprint" in html_str)

# ---------------------------------------------------------------------------
# T15 — render_html encodes < > in descriptions safely
# ---------------------------------------------------------------------------
entries = [_make_entry("P2", description="<script>alert(1)</script>")]
stats = lr.compute_stats(entries)
html_str = lr.render_html(entries, stats, "ledger.jsonl")
check("T15 render_html escapes <script> in description",
      "<script>" not in html_str and "&lt;script&gt;" in html_str)

# ---------------------------------------------------------------------------
# T16 — HTML bar chart section present
# ---------------------------------------------------------------------------
result, html = _generate([_make_entry("P1"), _make_entry("P2")])
check("T16 HTML contains bar chart section", "bar-fill" in html or "bar-track" in html)

# ---------------------------------------------------------------------------
# T17 — generate_report writes to custom out path
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    ledger_path = _write_ledger([_make_entry("P3")], tmpdir)
    out_path = os.path.join(tmpdir, "custom_report.html")
    result = lr.generate_report(ledger_path, out_path)
    check("T17 custom out path written",
          result.get("ok") is True and os.path.isfile(out_path))

# ---------------------------------------------------------------------------
# T18 — generate_report error for unwritable path (bad dir)
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    ledger_path = _write_ledger([_make_entry()], tmpdir)
    result = lr.generate_report(ledger_path, "/no_such_dir_xyz/out.html")
    check("T18 unwritable out_path → ok=False",
          result.get("ok") is False)

# ---------------------------------------------------------------------------
# T19 — HTML is valid UTF-8 (Arabic category name round-trips)
# ---------------------------------------------------------------------------
entries = [_make_entry("P2", category="تحديد المعدل", description="طلبات كثيرة")]
stats = lr.compute_stats(entries)
html_str = lr.render_html(entries, stats, "ledger.jsonl")
check("T19 Arabic text in HTML round-trips correctly",
      "تحديد" in html_str)

# ---------------------------------------------------------------------------
# T20 — generate_report stats dict returned in result
# ---------------------------------------------------------------------------
entries_raw = [_make_entry("P1", fingerprint="fp20")]
result, _ = _generate(entries_raw)
check("T20 result contains stats sub-dict with by_priority",
      "stats" in result and "by_priority" in result["stats"])

# ---------------------------------------------------------------------------
# T21 — parse_error entries appear in HTML as PARSE ERROR row
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = os.path.join(tmpdir, "ledger.jsonl")
    with open(path, "w") as fh:
        fh.write("not json at all\n")
    out_path = os.path.join(tmpdir, "r.html")
    result = lr.generate_report(path, out_path)
    with open(out_path, encoding="utf-8") as fh:
        html_content = fh.read()
    check("T21 parse_error row in HTML contains PARSE ERROR",
          "PARSE ERROR" in html_content)

# ---------------------------------------------------------------------------
# T22 — empty ledger file produces HTML with 0 entries message
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = os.path.join(tmpdir, "ledger.jsonl")
    open(path, "w").close()   # empty file
    out_path = os.path.join(tmpdir, "r.html")
    result = lr.generate_report(path, out_path)
    check("T22 empty ledger → ok=True, total=0",
          result.get("ok") is True and result.get("total") == 0)

# ---------------------------------------------------------------------------
# T23 — resolved entries show checkmark and unresolved show cross in HTML
# ---------------------------------------------------------------------------
entries_mix = [
    _make_entry("P1", resolved=True,  fingerprint="fp23a"),
    _make_entry("P2", resolved=False, fingerprint="fp23b"),
]
stats = lr.compute_stats(entries_mix)
html_str = lr.render_html(entries_mix, stats, "ledger.jsonl")
check("T23 resolved ✓ and unresolved ✗ symbols in HTML",
      "✓" in html_str and "✗" in html_str)

# ---------------------------------------------------------------------------
# T24 — VERSION constant present in generated HTML
# ---------------------------------------------------------------------------
result, html = _generate([_make_entry()])
check("T24 VERSION in generated HTML",
      lr.VERSION in html)

# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print(f"\n{'OK' if failed == 0 else 'FAILED'} — "
          f"ledger_report: {passed} passed, {failed} failed")
    raise SystemExit(0 if failed == 0 else 1)
