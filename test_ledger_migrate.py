# test_ledger_migrate.py — isolated tests for ledger_migrate.py, KingDarkMN 🧛
# Dummy data only. No network. No external deps. stdlib only.
# Run: python3 test_ledger_migrate.py
import json
import os
import sys
import tempfile

import ledger_migrate as lm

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
def _write_jsonl(entries, tmpdir, name="ledger.jsonl"):
    path = os.path.join(tmpdir, name)
    with open(path, "w", encoding="utf-8") as fh:
        for e in entries:
            fh.write(json.dumps(e) + "\n")
    return path


def _make_v0_entry(ts="2026-12-25T10:00:00Z", priority="P2",
                   description="429 too many requests",
                   resolved=False):
    """v0: no fingerprint, no version, resolved may be string."""
    return {
        "ts": ts,
        "priority": priority,
        "description": description,
        "resolved": resolved,
    }


def _make_v1_entry(**kwargs):
    """v1: has fingerprint but pattern not renamed."""
    e = _make_v0_entry(**kwargs)
    e["fingerprint"] = "abcd1234"
    e["pattern"] = "rate_limit"
    return e


def _run(entries, **kwargs):
    with tempfile.TemporaryDirectory() as tmpdir:
        src = _write_jsonl(entries, tmpdir)
        out = os.path.join(tmpdir, "out.jsonl")
        result = lm.run_migration(src, out, no_backup=True, **kwargs)
        migrated = []
        if result.get("ok") and os.path.isfile(out):
            with open(out, encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if line:
                        migrated.append(json.loads(line))
        return result, migrated


# ---------------------------------------------------------------------------
# T01 — missing source → ok=False, error=source_not_found
# ---------------------------------------------------------------------------
result = lm.run_migration("/no/such.jsonl", "/tmp/out.jsonl")
check("T01 missing source → error", result.get("ok") is False
      and "source_not_found" in result.get("error", ""))

# ---------------------------------------------------------------------------
# T02 — v0→v5: fingerprint added for entries that lacked it
# ---------------------------------------------------------------------------
result, migrated = _run([_make_v0_entry()])
check("T02 v0→v5 adds fingerprint",
      result.get("ok") is True
      and migrated
      and len(migrated[0].get("fingerprint", "")) == 8)

# ---------------------------------------------------------------------------
# T03 — v1→v5: pattern renamed to category
# ---------------------------------------------------------------------------
result, migrated = _run([_make_v1_entry()], from_ver=1)
check("T03 v1→v5 pattern→category rename",
      result.get("ok") is True
      and migrated
      and migrated[0].get("category") == "rate_limit")

# ---------------------------------------------------------------------------
# T04 — v2→v5: resolved string "true" normalised to bool True
# ---------------------------------------------------------------------------
entry = _make_v0_entry(resolved="true")
entry["fingerprint"] = "fp220001"
result, migrated = _run([entry], from_ver=2)
check("T04 resolved string 'true' → bool True",
      result.get("ok") is True
      and migrated
      and migrated[0].get("resolved") is True)

# ---------------------------------------------------------------------------
# T05 — v2→v5: resolved string "false" normalised to bool False
# ---------------------------------------------------------------------------
entry = _make_v0_entry(resolved="false")
entry["fingerprint"] = "fp220002"
result, migrated = _run([entry], from_ver=2)
check("T05 resolved string 'false' → bool False",
      result.get("ok") is True
      and migrated
      and migrated[0].get("resolved") is False)

# ---------------------------------------------------------------------------
# T06 — v3→v5: missing version field gets 'legacy'
# ---------------------------------------------------------------------------
entry = _make_v0_entry()
entry["fingerprint"] = "fp330001"
result, migrated = _run([entry], from_ver=3)
check("T06 missing version → 'legacy'",
      result.get("ok") is True
      and migrated
      and migrated[0].get("version") == "legacy")

# ---------------------------------------------------------------------------
# T07 — v4→v5: _line and _ledger_lineno stripped
# ---------------------------------------------------------------------------
entry = _make_v0_entry()
entry["fingerprint"] = "fp440001"
entry["version"] = "1.14.0"
entry["_line"] = 5
entry["_ledger_lineno"] = 5
result, migrated = _run([entry], from_ver=4)
check("T07 _line and _ledger_lineno stripped",
      result.get("ok") is True
      and migrated
      and "_line" not in migrated[0]
      and "_ledger_lineno" not in migrated[0])

# ---------------------------------------------------------------------------
# T08 — from_ver > to_ver returns error
# ---------------------------------------------------------------------------
result = lm.run_migration("/nonexistent.jsonl", "/tmp/out.jsonl",
                          from_ver=5, to_ver=2)
check("T08 from_ver > to_ver → error",
      result.get("ok") is False)

# ---------------------------------------------------------------------------
# T09 — dry_run does not write any file
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    src = _write_jsonl([_make_v0_entry()], tmpdir)
    out = os.path.join(tmpdir, "dry.jsonl")
    result = lm.run_migration(src, out, no_backup=True, dry_run=True)
    check("T09 dry_run writes no file",
          result.get("ok") is True
          and not os.path.isfile(out)
          and result.get("dry_run") is True)

# ---------------------------------------------------------------------------
# T10 — backup created by default
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    src = _write_jsonl([_make_v0_entry()], tmpdir)
    out = os.path.join(tmpdir, "out.jsonl")
    result = lm.run_migration(src, out, no_backup=False)
    check("T10 backup file written by default",
          result.get("ok") is True
          and os.path.isfile(src + ".bak"))

# ---------------------------------------------------------------------------
# T11 — no_backup skips backup
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    src = _write_jsonl([_make_v0_entry()], tmpdir)
    out = os.path.join(tmpdir, "out.jsonl")
    result = lm.run_migration(src, out, no_backup=True)
    check("T11 no_backup=True → no .bak file",
          result.get("ok") is True
          and not os.path.isfile(src + ".bak"))

# ---------------------------------------------------------------------------
# T12 — detect_schema_version on v0 entries returns 0
# ---------------------------------------------------------------------------
entries_v0 = [{"ts": "2026-01-01T00:00:00Z", "priority": "P1",
               "description": "crash", "resolved": False}]
ver = lm.detect_schema_version(entries_v0)
check("T12 detect_schema_version v0 → 0", ver == 0)

# ---------------------------------------------------------------------------
# T13 — detect_schema_version on fully-migrated entries returns LATEST
# ---------------------------------------------------------------------------
entries_v5 = [{
    "ts": "2026-01-01T00:00:00Z", "priority": "P1",
    "category": "crash", "description": "crash",
    "fingerprint": "deadbeef", "resolved": False, "version": "1.18.0",
}]
ver = lm.detect_schema_version(entries_v5)
check("T13 detect_schema_version v5 → LATEST",
      ver == lm.LATEST_SCHEMA)

# ---------------------------------------------------------------------------
# T14 — select_steps returns correct steps for range
# ---------------------------------------------------------------------------
steps_0_2 = lm.select_steps(0, 2)
check("T14 select_steps(0, 2) returns 2 steps", len(steps_0_2) == 2)

# ---------------------------------------------------------------------------
# T15 — select_steps returns empty for same version
# ---------------------------------------------------------------------------
steps_same = lm.select_steps(3, 3)
check("T15 select_steps(3,3) is empty", steps_same == [])

# ---------------------------------------------------------------------------
# T16 — multiple entries migrated: all get fingerprints
# ---------------------------------------------------------------------------
entries_multi = [_make_v0_entry(ts=f"2026-01-0{i}T00:00:00Z",
                                description=f"error {i}")
                 for i in range(1, 5)]
result, migrated = _run(entries_multi)
check("T16 all 4 entries get fingerprints",
      result.get("ok") is True
      and len(migrated) == 4
      and all(len(e.get("fingerprint", "")) == 8 for e in migrated))

# ---------------------------------------------------------------------------
# T17 — _sha8 returns 8-char hex string
# ---------------------------------------------------------------------------
fp = lm._sha8("test-input")
check("T17 _sha8 returns 8-char lowercase hex",
      len(fp) == 8 and all(c in "0123456789abcdef" for c in fp))

# ---------------------------------------------------------------------------
# T18 — _to_bool handles bool, string, int
# ---------------------------------------------------------------------------
check("T18 _to_bool handles True/false/'true'/0/1",
      lm._to_bool(True) is True
      and lm._to_bool(False) is False
      and lm._to_bool("true") is True
      and lm._to_bool("false") is False
      and lm._to_bool("yes") is True
      and lm._to_bool(0) is False
      and lm._to_bool(1) is True)

# ---------------------------------------------------------------------------
# T19 — load_jsonl skips blank lines
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = os.path.join(tmpdir, "ledger.jsonl")
    with open(path, "w") as fh:
        fh.write("\n")
        fh.write('{"priority":"P1","resolved":false}\n')
        fh.write("\n\n")
    entries = lm.load_jsonl(path)
    check("T19 load_jsonl skips blank lines → 1 entry", len(entries) == 1)

# ---------------------------------------------------------------------------
# T20 — load_jsonl missing file → empty list
# ---------------------------------------------------------------------------
check("T20 load_jsonl missing → empty list",
      lm.load_jsonl("/no/such/file.jsonl") == [])

# ---------------------------------------------------------------------------
# T21 — entries_migrated count in result excludes parse errors
# ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmpdir:
    path = os.path.join(tmpdir, "ledger.jsonl")
    with open(path, "w") as fh:
        fh.write('{"priority":"P2","description":"429","resolved":false}\n')
        fh.write("not-json\n")
    out = os.path.join(tmpdir, "out.jsonl")
    result = lm.run_migration(path, out, no_backup=True)
    check("T21 entries_migrated excludes parse errors",
          result.get("ok") is True
          and result.get("entries_migrated") == 1)

# ---------------------------------------------------------------------------
# T22 — log list in result is non-empty
# ---------------------------------------------------------------------------
result, _ = _run([_make_v0_entry()])
check("T22 result log is non-empty list",
      isinstance(result.get("log"), list) and len(result["log"]) > 0)

# ---------------------------------------------------------------------------
# T23 — LATEST_SCHEMA constant is 5
# ---------------------------------------------------------------------------
check("T23 LATEST_SCHEMA == 5", lm.LATEST_SCHEMA == 5)

# ---------------------------------------------------------------------------
# T24 — from_ver defaults to auto-detect (None in call)
# ---------------------------------------------------------------------------
result, migrated = _run([_make_v0_entry()])
check("T24 from_ver=None auto-detects correctly (fingerprint added)",
      result.get("ok") is True
      and migrated
      and migrated[0].get("fingerprint"))

# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print(f"\n{'OK' if failed == 0 else 'FAILED'} — "
          f"ledger_migrate: {passed} passed, {failed} failed")
    raise SystemExit(0 if failed == 0 else 1)
