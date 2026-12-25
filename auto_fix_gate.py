"""auto_fix_gate.py — automatic fix suggestions from ledger.jsonl (v1.15.0).

Original stdlib-only implementation, no network, no writes; ideas in
original wording, no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — suggestions only, never automatic application (اقتراحات فقط):
This gate reads ledger.jsonl and proposes one fix suggestion per error
pattern. It NEVER applies a fix automatically. Every suggestion requires
explicit user approval before action. Human review is required.

Usage:
    python3 auto_fix_gate.py /path/to/ledger.jsonl [--unresolved-only]

Output:
    Prints a JSON report with one suggestion per unique pattern found.

Fix mapping (قواعد الإصلاح):
    rate_limit     → "cooldown: wait {N}s before retry"
    auth_error     → "verify provider credentials / API key"
    ssh_key_error  → "use -o HostKeyAlgorithms=ssh-ed25519 or trust new key"
    db_corruption  → "run PRAGMA integrity_check; backup before repair"
    crash          → "collect core dump; check OOM score; restart with guard"
    unhandled_exception → "add try/except at outermost call site; log traceback"
    data_loss      → "restore from last known-good backup; halt writes"
    timeout        → "increase timeout or implement exponential backoff"
    no-key         → "verify provider credentials are set in environment"
    cloudflare_403 → "change User-Agent header; check CF access rules"

No network calls; no data leaves the local machine.

— KingDarkMN 🧛
"""
import json
import os
import re
import sys

# ---------------------------------------------------------------------------
# Safety banner (بوابة الأمان)
# ---------------------------------------------------------------------------
SAFETY_BANNER = (
    "Safety note: stdlib-only, no network, no writes; nothing runs automatically. "
    "All suggestions require explicit user approval before action. "
    "— KingDarkMN \U0001f9db"
)

ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "1.15.0"

# ---------------------------------------------------------------------------
# Fix rules — pattern → suggestion
# Each rule: (pattern_name_or_regex, fix_text_template, detail_key)
# Patterns are matched against entry["pattern"] or entry["excerpt"].
# ---------------------------------------------------------------------------

# Cooldown extraction: try to find a number after "retry-after" or "wait N"
_RETRY_RE = re.compile(
    r"(?i)(retry[\s_-]?after[:\s=]+(\d+)|wait[\s:=]+(\d+)|cooldown[\s:=]+(\d+))"
)


def _extract_wait_seconds(excerpt: str) -> str:
    m = _RETRY_RE.search(excerpt or "")
    if m:
        for g in m.groups()[1:]:
            if g:
                return g
    return "60"  # safe default


# Cloudflare 403 — look for "cloudflare" or "cf-ray" in excerpt
_CF_RE = re.compile(r"(?i)(cloudflare|cf[\s_-]ray|__cfduid)")

FIX_RULES = [
    # (pattern_name, fix_text_callable_or_str)
    ("rate_limit",
     lambda e: f"cooldown: wait {_extract_wait_seconds(e.get('excerpt', ''))}s before retry; "
               "implement exponential backoff; check daily quota"),
    ("auth_error",
     lambda e: (
         "change User-Agent header and check Cloudflare access rules"
         if _CF_RE.search(e.get("excerpt", ""))
         else "verify provider credentials / API key; "
              "re-authenticate and confirm key is active"
     )),
    ("ssh_key_error",
     lambda e: "use -o HostKeyAlgorithms=ssh-ed25519; "
               "run ssh-keygen -R <host> after confirming the new key with the host admin"),
    ("db_corruption",
     lambda e: "run PRAGMA integrity_check on the database; "
               "stop all writes immediately; restore from last known-good backup"),
    ("crash",
     lambda e: "collect core dump / stack trace; "
               "check OOM score (dmesg | grep -i oom); "
               "restart process under a supervisor with memory limits"),
    ("unhandled_exception",
     lambda e: "add try/except at outermost call site; "
               "log full traceback to a file; "
               "set sys.excepthook to catch unhandled exceptions globally"),
    ("data_loss",
     lambda e: "halt all further writes immediately; "
               "restore from last known-good backup; "
               "audit recent write operations before resuming"),
    ("timeout",
     lambda e: "increase timeout threshold or implement exponential backoff; "
               "check network path latency; "
               "consider circuit breaker if timeout persists"),
    ("warning",
     lambda e: "review warning message and address root cause; "
               "suppress only after root cause is fixed and documented"),
    ("deprecation",
     lambda e: "migrate to the replacement API before the deprecation deadline; "
               "pin to a supported version in the interim"),
    ("minor_note",
     lambda e: "review note for future action; "
               "document in ledger if it may escalate"),
]

# Map pattern name to fix rule for fast lookup
_FIX_MAP = {name: fn for name, fn in FIX_RULES}


def _fix_for_entry(entry: dict) -> str:
    """Return fix suggestion text for a ledger entry."""
    pattern = entry.get("pattern", "")
    # Try exact match first
    if pattern in _FIX_MAP:
        fn = _FIX_MAP[pattern]
        return fn(entry) if callable(fn) else fn
    # Fallback: scan excerpt for cloudflare 403 pattern
    excerpt = entry.get("excerpt", "")
    if _CF_RE.search(excerpt) and "403" in excerpt:
        return ("change User-Agent header; "
                "check Cloudflare access rules; "
                "verify IP is not blocked")
    if re.search(r"(?i)no[\s_-]?key", excerpt):
        return "verify provider credentials are set in environment / config"
    return "review error; consult documentation; escalate to P1 if unresolved"


def load_ledger(ledger_path: str, unresolved_only: bool = False) -> list:
    """Load all entries from ledger.jsonl.

    Parameters
    ----------
    ledger_path : str
        Path to the ledger.jsonl file produced by error_detector.py.
    unresolved_only : bool
        If True, include only entries where ``resolved`` is falsy.

    Returns
    -------
    list[dict]
        Parsed ledger entries, in file order.
    """
    if not os.path.isfile(ledger_path):
        return []
    entries = []
    with open(ledger_path, "r", encoding="utf-8", errors="replace") as fh:
        for lineno, raw in enumerate(fh, start=1):
            raw = raw.strip()
            if not raw:
                continue
            try:
                entry = json.loads(raw)
                entry["_ledger_lineno"] = lineno
            except (json.JSONDecodeError, ValueError):
                entry = {"_parse_error": raw, "_ledger_lineno": lineno}
            if unresolved_only and entry.get("resolved", False):
                continue
            entries.append(entry)
    return entries


def build_report(ledger_path: str, unresolved_only: bool = False) -> dict:
    """Build a fix-suggestion report from *ledger_path*.

    Returns
    -------
    dict
        ``{"ledger_path": str, "total_entries": int,
           "suggestions": [{...}], "version": str, "attribution": str,
           "note": str}``

    Each suggestion:
        ``{"priority": str, "pattern": str, "count": int,
           "fix": str, "example_fingerprint": str, "example_excerpt": str}``
    """
    entries = load_ledger(ledger_path, unresolved_only=unresolved_only)

    # Group by pattern; keep one representative entry per group
    groups: dict = {}
    for entry in entries:
        pattern = entry.get("pattern", "_unknown")
        if pattern not in groups:
            groups[pattern] = {
                "priority": entry.get("priority", "?"),
                "pattern": pattern,
                "count": 0,
                "representative": entry,
            }
        groups[pattern]["count"] += 1

    suggestions = []
    for pattern, info in sorted(
        groups.items(),
        key=lambda kv: ({"P1": 0, "P2": 1, "P3": 2}.get(kv[1]["priority"], 3), kv[0]),
    ):
        rep = info["representative"]
        fix_text = _fix_for_entry(rep)
        suggestions.append({
            "priority": info["priority"],
            "pattern": pattern,
            "count": info["count"],
            "fix": fix_text,
            "example_fingerprint": rep.get("fingerprint", ""),
            "example_excerpt": rep.get("excerpt", "")[:120],
            "requires_user_approval": True,
        })

    return {
        "ledger_path": os.path.abspath(ledger_path),
        "total_entries": len(entries),
        "suggestions": suggestions,
        "unresolved_only": unresolved_only,
        "note": (
            "SUGGESTIONS ONLY — no fix is applied automatically. "
            "Review each suggestion and approve before acting. "
            "— KingDarkMN \U0001f9db"
        ),
        "version": VERSION,
        "attribution": ATTRIBUTION,
    }


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------
def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]

    if not argv or argv[0] in ("-h", "--help"):
        print(
            "Usage: python3 auto_fix_gate.py <ledger.jsonl> [--unresolved-only]\n"
            "\n"
            "Reads ledger.jsonl (written by error_detector.py) and prints a JSON\n"
            "report with one fix suggestion per error pattern.\n"
            "No fix is applied automatically — user approval required.\n"
            "\n" + ATTRIBUTION
        )
        return 0

    ledger_path = argv[0]
    unresolved_only = "--unresolved-only" in argv[1:]

    if not os.path.isfile(ledger_path):
        print(json.dumps({
            "error": "ledger_not_found",
            "ledger_path": ledger_path,
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }, ensure_ascii=False, indent=2))
        return 1

    report = build_report(ledger_path, unresolved_only=unresolved_only)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
