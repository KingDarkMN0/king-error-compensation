#!/usr/bin/env python3
"""
quick_audit.py — king-error-compensation v2.0.0 — KingDarkMN 🧛

> Safety note: stdlib only. No network calls, no writes.
> Reads only the ledger file you explicitly pass. — KingDarkMN 🧛

Runs 8 audit checks against a ledger.jsonl and prints a unified report.

Usage:
    python3 quick_audit.py ledger.jsonl
    python3 quick_audit.py ledger.jsonl --json
    python3 quick_audit.py ledger.jsonl --fail-on-p1
    python3 quick_audit.py ledger.jsonl --quiet

Exit codes: 0 = all passed, 1 = issues found, 2 = usage/file error
"""

import json, sys, os, re
from typing import Any, Dict, List, Optional, Tuple
from collections import Counter
from datetime import datetime

SAFETY = "quick_audit.py — stdlib only, no network, no writes. — KingDarkMN 🧛"
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_DEFAULT_SCHEMA = os.path.join(_SCRIPT_DIR, "ledger-schema.json")

_SECRET_PATTERNS = [
    re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bghp_[A-Za-z0-9]{30,}\b"),
    re.compile(r"\bAIza[A-Za-z0-9_-]{35}\b"),
    re.compile(r"\bBearer\s+[A-Za-z0-9._-]{20,}\b"),
]

_AUTO_FIX_MAP = {
    "rate-limit":    "Increase cooldown; use exponential backoff (Retry-After header).",
    "cloudflare":    "Add explicit User-Agent header; check CF-RAY in response.",
    "ssh-key":       "Run ssh-add; check HostKeyAlgorithms in ~/.ssh/config.",
    "db-error":      "Run PRAGMA integrity_check; restore from last backup.",
    "no-key":        "Export API key env var; source .env file.",
    "timeout":       "Increase timeout value; reduce batch size.",
    "circular":      "Add explicit iteration counter; break after N retries.",
    "git-push":      "Check git remote -v; verify SSH; git pull --rebase first.",
    "lang-mismatch": "Specify target language explicitly in first line of prompt.",
    "malformed-json":"Wrap json.loads() in try/except; log raw response on error.",
    "daily-quota":   "Wait for quota reset (usually 00:00 UTC); monitor usage.",
    "git-conflict":  "git pull --rebase before push; resolve conflicts manually.",
    "db-deadlock":   "PRAGMA journal_mode=WAL; PRAGMA busy_timeout=5000;",
    "oom":           "Reduce batch size; use generators instead of loading all in memory.",
    "encoding-error":"Open files with encoding='utf-8', errors='replace'.",
}

_REQUIRED = ["ts", "priority", "category", "description", "fingerprint", "resolved"]
_PRIORITY_VALUES = {"P1", "P2", "P3"}
_TS_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}")
_FP_RE = re.compile(r"^[0-9a-f]{8}$")


def _schema_errors(entry: Dict, line_num: int) -> List[str]:
    errors = []
    for field in _REQUIRED:
        if field not in entry:
            errors.append(f"line {line_num}: missing required field '{field}'")
    if "priority" in entry and entry["priority"] not in _PRIORITY_VALUES:
        errors.append(f"line {line_num}: priority must be P1/P2/P3, got {entry['priority']!r}")
    if "ts" in entry and not _TS_RE.match(str(entry.get("ts", ""))):
        errors.append(f"line {line_num}: 'ts' must be ISO 8601 timestamp")
    if "fingerprint" in entry and not _FP_RE.match(str(entry.get("fingerprint", ""))):
        errors.append(f"line {line_num}: 'fingerprint' must be 8-char hex")
    if "resolved" in entry and not isinstance(entry["resolved"], bool):
        errors.append(f"line {line_num}: 'resolved' must be boolean")
    if "description" in entry:
        d = entry["description"]
        if not isinstance(d, str) or len(d) == 0:
            errors.append(f"line {line_num}: 'description' must be non-empty string")
        if isinstance(d, str) and len(d) > 2048:
            errors.append(f"line {line_num}: 'description' exceeds 2048 chars")
    if "category" in entry:
        c = entry["category"]
        if not isinstance(c, str) or len(c) == 0:
            errors.append(f"line {line_num}: 'category' must be non-empty string")
    return errors


def _has_secret(text: str) -> bool:
    return any(pat.search(text) for pat in _SECRET_PATTERNS)


class AuditResult:
    def __init__(self, name: str):
        self.name = name
        self.passed = True
        self.warnings: List[str] = []
        self.errors: List[str] = []
        self.info: List[str] = []

    def add_error(self, msg: str):
        self.errors.append(msg)
        self.passed = False

    def add_warning(self, msg: str):
        self.warnings.append(msg)

    def add_info(self, msg: str):
        self.info.append(msg)

    @property
    def status(self) -> str:
        if self.errors:
            return "FAIL"
        if self.warnings:
            return "WARN"
        return "PASS"


def load_ledger(path: str) -> Tuple[List[Dict], List[str]]:
    entries = []
    parse_errors = []
    if not os.path.isfile(path):
        print(f"ERROR: ledger file not found: {path}", file=sys.stderr)
        sys.exit(2)
    with open(path, encoding="utf-8") as f:
        for i, raw in enumerate(f, 1):
            line = raw.rstrip("\n")
            if not line.strip():
                continue
            try:
                entries.append((i, json.loads(line)))
            except json.JSONDecodeError as exc:
                parse_errors.append(f"line {i}: JSON parse error — {exc}")
    return entries, parse_errors


def check_schema(entries: List[Tuple[int, Dict]], parse_errors: List[str]) -> AuditResult:
    r = AuditResult("1. Schema Validation")
    for msg in parse_errors:
        r.add_error(msg)
    for line_num, entry in entries:
        for err in _schema_errors(entry, line_num):
            r.add_error(err)
    if r.passed and not parse_errors:
        r.add_info(f"All {len(entries)} entries pass schema validation.")
    return r


def check_deduplication(entries: List[Tuple[int, Dict]]) -> AuditResult:
    r = AuditResult("2. Fingerprint Deduplication")
    seen: Dict[str, List[int]] = {}
    for line_num, entry in entries:
        fp = entry.get("fingerprint", "")
        if fp:
            seen.setdefault(fp, []).append(line_num)
    dups = {fp: lines for fp, lines in seen.items() if len(lines) > 1}
    if dups:
        for fp, lines in dups.items():
            r.add_warning(f"Duplicate fingerprint '{fp}' at lines {lines}")
    else:
        r.add_info(f"No duplicate fingerprints found ({len(seen)} unique).")
    return r


def check_priority_distribution(entries: List[Tuple[int, Dict]]) -> AuditResult:
    r = AuditResult("3. Priority Distribution")
    counts = Counter(e.get("priority", "?") for _, e in entries)
    for p in ["P1", "P2", "P3"]:
        r.add_info(f"  {p}: {counts.get(p, 0)} entries")
    if counts.get("P1", 0) > len(entries) * 0.5:
        r.add_warning("More than 50% of entries are P1 — review priorities.")
    return r


def check_unresolved_p1(entries: List[Tuple[int, Dict]]) -> AuditResult:
    r = AuditResult("4. Unresolved P1 Items")
    p1_open = [(ln, e) for ln, e in entries
               if e.get("priority") == "P1" and not e.get("resolved", True)]
    if p1_open:
        for ln, e in p1_open:
            cat = e.get("category", "?")
            desc = str(e.get("description", ""))[:60]
            r.add_error(f"line {ln} [{cat}]: {desc}")
    else:
        r.add_info("No unresolved P1 items.")
    return r


def check_category_breakdown(entries: List[Tuple[int, Dict]]) -> AuditResult:
    r = AuditResult("5. Category Breakdown")
    counts = Counter(e.get("category", "?") for _, e in entries)
    for cat, n in counts.most_common(10):
        r.add_info(f"  {cat}: {n}")
    return r


def check_timestamp_order(entries: List[Tuple[int, Dict]]) -> AuditResult:
    r = AuditResult("6. Timestamp Ordering")
    prev_ts: Optional[str] = None
    prev_line = 0
    out_of_order = 0
    for line_num, entry in entries:
        ts = entry.get("ts", "")
        if prev_ts and ts and ts < prev_ts:
            out_of_order += 1
            if out_of_order <= 3:
                r.add_warning(f"Out-of-order: line {prev_line} ({prev_ts}) > line {line_num} ({ts})")
        if ts:
            prev_ts = ts
            prev_line = line_num
    if out_of_order > 3:
        r.add_warning(f"...and {out_of_order - 3} more out-of-order entries.")
    if out_of_order == 0:
        r.add_info("All timestamps are in chronological order.")
    return r


def check_auto_fix_candidates(entries: List[Tuple[int, Dict]]) -> AuditResult:
    r = AuditResult("7. Auto-Fix Candidates")
    candidates = [(ln, e.get("category", ""), _AUTO_FIX_MAP[e.get("category", "")])
                  for ln, e in entries
                  if e.get("category", "") in _AUTO_FIX_MAP and not e.get("resolved", True)]
    if candidates:
        r.add_info(f"{len(candidates)} unresolved entries have auto-fix suggestions:")
        for ln, cat, suggestion in candidates[:5]:
            r.add_info(f"  line {ln} [{cat}]: {suggestion}")
        if len(candidates) > 5:
            r.add_info(f"  ...and {len(candidates) - 5} more (run with --json for full list)")
    else:
        r.add_info("No unresolved entries with known auto-fix patterns.")
    return r


def check_governance(entries: List[Tuple[int, Dict]]) -> AuditResult:
    r = AuditResult("8. Governance — No Secrets in Descriptions")
    for line_num, entry in entries:
        for field in ["description", "fix", "prevention"]:
            text = entry.get(field, "")
            if isinstance(text, str) and _has_secret(text):
                r.add_error(f"line {line_num}.{field}: potential secret detected")
    if r.passed:
        r.add_info("No potential secrets found in ledger text fields.")
    return r


def render_text(ledger_path: str, total: int, results: List[AuditResult], quiet: bool = False) -> Tuple[bool, str]:
    lines = [
        f"# {SAFETY}",
        f"# ledger : {ledger_path}  ({total} entries)",
        f"# time   : {datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')}",
        "",
        "=" * 60,
        "  QUICK AUDIT REPORT — king-error-compensation v2.0.0",
        "  KingDarkMN \U0001f9db",
        "=" * 60,
        "",
    ]
    icons = {"PASS": "✅", "WARN": "⚠️ ", "FAIL": "❌"}
    all_passed = True
    for r in results:
        icon = icons.get(r.status, "?")
        lines.append(f"{icon}  {r.name}  [{r.status}]")
        if not quiet or r.status != "PASS":
            for msg in r.errors:
                lines.append(f"     ✗ {msg}")
            for msg in r.warnings:
                lines.append(f"     ⚠ {msg}")
            for msg in r.info:
                lines.append(f"       {msg}")
        if r.status == "FAIL":
            all_passed = False
        lines.append("")
    lines.append("=" * 60)
    if all_passed:
        lines.append(f"✅  AUDIT PASSED — {total} entries — KingDarkMN \U0001f9db")
    else:
        failed = sum(1 for r in results if r.status == "FAIL")
        warned = sum(1 for r in results if r.status == "WARN")
        lines.append(f"❌  AUDIT ISSUES — {failed} failed, {warned} warned — {total} entries — KingDarkMN \U0001f9db")
    lines.append("=" * 60)
    return all_passed, "\n".join(lines)


def main() -> None:
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    as_json = "--json" in args
    fail_on_p1 = "--fail-on-p1" in args
    quiet = "--quiet" in args
    positional = [a for a in args if not a.startswith("--")]
    if not positional:
        print("ERROR: ledger file path required.", file=sys.stderr)
        sys.exit(2)
    ledger_path = positional[0]
    entries, parse_errors = load_ledger(ledger_path)
    total = len(entries) + len(parse_errors)
    results = [
        check_schema(entries, parse_errors),
        check_deduplication(entries),
        check_priority_distribution(entries),
        check_unresolved_p1(entries),
        check_category_breakdown(entries),
        check_timestamp_order(entries),
        check_auto_fix_candidates(entries),
        check_governance(entries),
    ]
    if as_json:
        auto_fix_full = [(ln, e.get("category", ""), _AUTO_FIX_MAP[e.get("category", "")])
                         for ln, e in entries
                         if e.get("category", "") in _AUTO_FIX_MAP and not e.get("resolved", True)]
        out = {
            "tool": "quick_audit.py", "version": "2.0.0",
            "ledger": ledger_path, "total_entries": total,
            "timestamp": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
            "summary": {
                "passed": sum(1 for r in results if r.status == "PASS"),
                "warned": sum(1 for r in results if r.status == "WARN"),
                "failed": sum(1 for r in results if r.status == "FAIL"),
            },
            "checks": [{"name": r.name, "status": r.status, "errors": r.errors,
                        "warnings": r.warnings, "info": r.info} for r in results],
            "auto_fix_candidates": [{"line": ln, "category": cat, "suggestion": sug}
                                     for ln, cat, sug in auto_fix_full],
            "attribution": "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation",
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
        exit_code = 0
    else:
        all_passed, report = render_text(ledger_path, total, results, quiet=quiet)
        print(report)
        exit_code = 0 if all_passed else 1
    if fail_on_p1:
        p1_check = next((r for r in results if "Unresolved P1" in r.name), None)
        if p1_check and p1_check.status == "FAIL":
            sys.exit(1)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
