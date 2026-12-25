"""Automatic error detector from any log file (v1.15.0).

Original stdlib-only implementation, no network, no writes outside the
sibling ledger.jsonl file next to the log; ideas in original wording,
no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — pattern detection, not truth verification (كشف أنماط لا تحقق):
This module detects error patterns in log text using regex heuristics.
It cannot verify that log lines describe real events, that timestamps
are accurate, or that the assigned priority is correct in every context.
Human review remains essential for P1 decisions.

Usage:
    python3 error_detector.py /path/to/logfile [--dry-run]

Output:
    Appends new, deduplicated detections to ledger.jsonl next to the log.
    Prints a summary JSON to stdout.
    With --dry-run: prints findings without writing ledger.jsonl.

P1 patterns: DB corruption, crash, unhandled exception, data loss
P2 patterns: 429 / rate-limit / cooldown, auth error, timeout
P3 patterns: warning, deprecation, minor note

Fingerprint: sha8 — first 8 hex chars of SHA-256 over (line + pattern name).
Deduplication: a fingerprint already in ledger.jsonl is silently skipped.
No network calls; no data leaves the local machine.

— KingDarkMN 🧛
"""
import datetime
import hashlib
import json
import os
import re
import sys

# ---------------------------------------------------------------------------
# Safety banner (بوابة الأمان)
# ---------------------------------------------------------------------------
SAFETY_BANNER = (
    "Safety note: stdlib-only, no network, no writes outside ledger.jsonl; "
    "nothing runs automatically. Human review required for P1 decisions. "
    "— KingDarkMN \U0001f9db"
)

ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "1.15.0"

# ---------------------------------------------------------------------------
# Pattern definitions — P1/P2/P3
# ---------------------------------------------------------------------------
# Each entry: (priority, name, compiled regex)
# Patterns are checked in P1 → P2 → P3 order; first match wins per line.
_RAW_PATTERNS = [
    # --- P1: catastrophic / data-threatening ---
    ("P1", "db_corruption",
     r"(?i)(database\s+corrupt|db\s+corrupt|corruption\s+detected"
     r"|page\s+is\s+wrong|PRAGMA\s+integrity_check.*FAIL"
     r"|disk\s+I/O\s+error|sqlite.*malformed)"),
    ("P1", "crash",
     r"(?i)(segfault|segmentation\s+fault|core\s+dump|fatal\s+error"
     r"|SIGKILL|SIGSEGV|SIGABRT|kernel\s+panic|process\s+killed"
     r"|OOM\s+killer|out[\s-]of[\s-]memory[\s-]kill)"),
    ("P1", "unhandled_exception",
     r"(?i)(unhandled\s+exception|uncaught\s+exception|traceback\s+\(most\s+recent"
     r"|Traceback\s*\(most\s+recent\s+call\s+last\)"
     r"|RuntimeError|SystemExit\s*\(\s*[^0]"
     r"|FATAL\s+EXCEPTION|Exception\s+in\s+thread\s+main)"),
    ("P1", "data_loss",
     r"(?i)(data\s+loss|data\s+lost|records?\s+lost|file\s+deleted\s+by\s+error"
     r"|accidental\s+delete|permanently\s+deleted|irreversible\s+loss"
     r"|truncation\s+error|dropped\s+table)"),

    # --- P2: moderate / recoverable with action ---
    ("P2", "rate_limit",
     r"(?i)(429|rate[\s_-]limit|too\s+many\s+requests|quota\s+exceeded"
     r"|daily[\s_-]quota|cooling?\s+down|cooldown|retry[\s_-]after"
     r"|throttl|backoff|slow\s+down)"),
    ("P2", "auth_error",
     r"(?i)(401\s+unauthorized|403\s+forbidden|authentication\s+failed"
     r"|auth\s+error|invalid\s+(api[\s_-]?key|token|credential)"
     r"|access\s+denied|permission\s+denied|no[\s_-]?key"
     r"|key\s+not\s+found|credentials?\s+invalid)"),
    ("P2", "timeout",
     r"(?i)(timed?\s+out|connection\s+timed?\s+out|read\s+timed?\s+out"
     r"|request\s+timed?\s+out|deadline\s+exceeded|timeout\s+error"
     r"|ETIMEOUT|connect\s+timeout)"),
    ("P2", "ssh_key_error",
     r"(?i)(host\s+key\s+(mismatch|changed|verification\s+failed)"
     r"|WARNING.*REMOTE\s+HOST\s+IDENTIFICATION\s+HAS\s+CHANGED"
     r"|man.in.the.middle|ECDSA\s+host\s+key|ssh.*key\s+error)"),

    # --- P3: minor / informational ---
    ("P3", "warning",
     r"(?i)\b(warning|warn|WARN)\b(?!\s*:\s*0\s+warnings?)"),
    ("P3", "deprecation",
     r"(?i)(deprecated|deprecation|will\s+be\s+removed\s+in"
     r"|\bDeprecatedWarning\b|\bFutureWarning\b|\bPendingDeprecationWarning\b)"),
    ("P3", "minor_note",
     r"(?i)(note\s*:\s*minor|minor\s+(issue|error|problem)"
     r"|\bNOTICE\b|\bINFO\b.*\berror\b)"),
]

PATTERNS = [
    (priority, name, re.compile(pattern))
    for priority, name, pattern in _RAW_PATTERNS
]


def _sha8(text: str) -> str:
    """Return first 8 hex characters of SHA-256 over *text* (UTF-8)."""
    return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()[:8]


def _fingerprint(line: str, pattern_name: str) -> str:
    return _sha8(line.strip() + "\x00" + pattern_name)


def _load_seen_fingerprints(ledger_path: str) -> set:
    """Return the set of fingerprints already in ledger.jsonl."""
    seen = set()
    if not os.path.isfile(ledger_path):
        return seen
    try:
        with open(ledger_path, "r", encoding="utf-8", errors="replace") as fh:
            for raw in fh:
                raw = raw.strip()
                if not raw:
                    continue
                try:
                    entry = json.loads(raw)
                    fp = entry.get("fingerprint", "")
                    if fp:
                        seen.add(fp)
                except (json.JSONDecodeError, ValueError):
                    pass
    except OSError:
        pass
    return seen


def _classify_line(line: str):
    """Return (priority, pattern_name) for the first matching pattern, else None."""
    for priority, name, regex in PATTERNS:
        if regex.search(line):
            return priority, name
    return None


def detect_errors(log_path: str, dry_run: bool = False) -> dict:
    """Scan *log_path* and append new errors to ledger.jsonl beside it.

    Parameters
    ----------
    log_path : str
        Absolute or relative path to any plain-text log file.
    dry_run : bool
        If True, do not write to ledger.jsonl; only return findings.

    Returns
    -------
    dict
        ``{"scanned": int, "new": int, "skipped_duplicate": int,
           "findings": [...], "ledger_path": str, "log_path": str,
           "version": str, "attribution": str}``
    """
    if not os.path.isfile(log_path):
        return {
            "error": "log_file_not_found",
            "log_path": log_path,
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }

    ledger_path = os.path.join(os.path.dirname(os.path.abspath(log_path)),
                               "ledger.jsonl")
    seen = _load_seen_fingerprints(ledger_path)

    findings = []
    skipped = 0
    scanned = 0

    try:
        with open(log_path, "r", encoding="utf-8", errors="replace") as fh:
            lines = fh.readlines()
    except OSError as exc:
        return {
            "error": f"cannot_read_log: {exc}",
            "log_path": log_path,
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }

    for lineno, line in enumerate(lines, start=1):
        scanned += 1
        result = _classify_line(line)
        if result is None:
            continue
        priority, pattern_name = result
        fp = _fingerprint(line, pattern_name)
        if fp in seen:
            skipped += 1
            continue
        seen.add(fp)
        entry = {
            "ts": datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z",
            "priority": priority,
            "pattern": pattern_name,
            "line_no": lineno,
            "excerpt": line.strip()[:200],
            "fingerprint": fp,
            "log_path": os.path.abspath(log_path),
            "ledger_path": ledger_path,
            "resolved": False,
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }
        findings.append(entry)

    if not dry_run and findings:
        try:
            with open(ledger_path, "a", encoding="utf-8") as fh:
                for entry in findings:
                    fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
        except OSError as exc:
            return {
                "error": f"cannot_write_ledger: {exc}",
                "findings": findings,
                "log_path": log_path,
                "ledger_path": ledger_path,
                "version": VERSION,
                "attribution": ATTRIBUTION,
            }

    return {
        "scanned": scanned,
        "new": len(findings),
        "skipped_duplicate": skipped,
        "findings": findings,
        "ledger_path": ledger_path if not dry_run else "(dry-run, not written)",
        "log_path": os.path.abspath(log_path),
        "version": VERSION,
        "attribution": ATTRIBUTION,
        "dry_run": dry_run,
    }


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------
def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]

    if not argv or argv[0] in ("-h", "--help"):
        print(
            "Usage: python3 error_detector.py <log_path> [--dry-run]\n"
            "\n"
            "Scans <log_path> for P1/P2/P3 error patterns and appends new\n"
            "deduplicated entries to ledger.jsonl in the same directory.\n"
            "With --dry-run, prints findings without writing ledger.jsonl.\n"
            "\n" + ATTRIBUTION
        )
        return 0

    log_path = argv[0]
    dry_run = "--dry-run" in argv[1:]

    result = detect_errors(log_path, dry_run=dry_run)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
