"""ledger_view.py — interactive CLI viewer for error-ledger.jsonl (v1.18.0).

Original stdlib-only implementation, no network, no writes; ideas in
original wording, no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — read-only viewer (عارض للقراءة فقط):
This tool reads ledger.jsonl and displays its contents. It NEVER writes,
modifies, or deletes any data. No network calls; no data leaves the local
machine.

Usage:
    python3 ledger_view.py [--file PATH] [--priority P1|P2|P3]
                           [--unresolved] [--stats] [--json]

Options:
    --file PATH       Path to the ledger .jsonl file
                      (default: ledger.jsonl in the current directory)
    --priority LEVEL  Filter by priority: P1, P2, or P3
    --unresolved      Show only unresolved entries
    --stats           Show statistics summary (total/resolved/unresolved,
                      P1/P2/P3 counts) instead of entry list
    --json            Output structured JSON instead of coloured text

Output (default): coloured ANSI table — P1=red, P2=yellow, P3=green.
Output (--stats):  quick summary block.
Output (--json):   machine-readable JSON array / stats dict.

— KingDarkMN 🧛
"""
import argparse
import json
import os
import sys

# ---------------------------------------------------------------------------
# Safety banner (بوابة الأمان)
# ---------------------------------------------------------------------------
SAFETY_BANNER = (
    "Safety note: stdlib-only, read-only viewer, no network, no writes; "
    "nothing runs automatically. Human review required for P1 decisions. "
    "— KingDarkMN \U0001f9db"
)

ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "1.18.0"

# ---------------------------------------------------------------------------
# ANSI colour helpers
# ---------------------------------------------------------------------------
_RESET = "\033[0m"
_BOLD  = "\033[1m"
_RED   = "\033[91m"
_YELLOW = "\033[93m"
_GREEN  = "\033[92m"
_CYAN   = "\033[96m"
_DIM    = "\033[2m"

_PRIORITY_COLOUR = {
    "P1": _RED,
    "P2": _YELLOW,
    "P3": _GREEN,
}


def _colour(text: str, code: str, use_colour: bool = True) -> str:
    """Wrap *text* in an ANSI colour escape if *use_colour* is True."""
    if not use_colour:
        return text
    return f"{code}{text}{_RESET}"


def _supports_colour() -> bool:
    """Return True when stdout is a TTY and not set to NO_COLOR."""
    if os.environ.get("NO_COLOR"):
        return False
    return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()


# ---------------------------------------------------------------------------
# Ledger loading
# ---------------------------------------------------------------------------
def load_ledger(file_path: str) -> list:
    """Load all entries from a .jsonl file.

    Parameters
    ----------
    file_path : str
        Path to the ledger .jsonl file.

    Returns
    -------
    list[dict]
        Parsed entries in file order. Malformed lines are included as
        ``{"_parse_error": raw_line, "_line": N}``.
    """
    if not os.path.isfile(file_path):
        return []
    entries = []
    with open(file_path, "r", encoding="utf-8", errors="replace") as fh:
        for lineno, raw in enumerate(fh, start=1):
            raw = raw.strip()
            if not raw:
                continue
            try:
                entry = json.loads(raw)
                entry.setdefault("_line", lineno)
            except (json.JSONDecodeError, ValueError):
                entry = {"_parse_error": raw, "_line": lineno}
            entries.append(entry)
    return entries


def filter_entries(entries: list, priority: str = None,
                   unresolved_only: bool = False) -> list:
    """Filter entries by priority and/or resolved status.

    Parameters
    ----------
    entries : list[dict]
        All ledger entries.
    priority : str or None
        "P1", "P2", "P3", or None (no filter).
    unresolved_only : bool
        If True, include only entries where ``resolved`` is falsy.

    Returns
    -------
    list[dict]
    """
    result = []
    for entry in entries:
        if "_parse_error" in entry:
            # Always show parse errors so the user knows data is damaged
            result.append(entry)
            continue
        if priority and entry.get("priority") != priority:
            continue
        if unresolved_only and entry.get("resolved", False):
            continue
        result.append(entry)
    return result


# ---------------------------------------------------------------------------
# Statistics
# ---------------------------------------------------------------------------
def compute_stats(entries: list) -> dict:
    """Compute summary statistics over *entries*.

    Returns
    -------
    dict
        ``{total, resolved, unresolved, by_priority: {P1, P2, P3},
           parse_errors, version, attribution}``
    """
    total = len(entries)
    resolved = sum(1 for e in entries if e.get("resolved", False))
    by_priority = {"P1": 0, "P2": 0, "P3": 0}
    parse_errors = 0
    for entry in entries:
        if "_parse_error" in entry:
            parse_errors += 1
            continue
        p = entry.get("priority", "")
        if p in by_priority:
            by_priority[p] += 1
    return {
        "total": total,
        "resolved": resolved,
        "unresolved": total - resolved,
        "by_priority": by_priority,
        "parse_errors": parse_errors,
        "version": VERSION,
        "attribution": ATTRIBUTION,
    }


# ---------------------------------------------------------------------------
# Formatting helpers
# ---------------------------------------------------------------------------
def _priority_bar(stats: dict, use_colour: bool) -> str:
    """Return a one-line bar like  P1 ████ 3  P2 ██ 2  P3 █ 1."""
    parts = []
    total = stats["total"] or 1
    for p, colour in [("P1", _RED), ("P2", _YELLOW), ("P3", _GREEN)]:
        count = stats["by_priority"].get(p, 0)
        bar = "█" * max(1, int(count / total * 20)) if count else ""
        label = _colour(f"[{p}]", colour, use_colour)
        parts.append(f"{label} {bar} {count}")
    return "  ".join(parts)


def render_stats(stats: dict, use_colour: bool) -> str:
    """Format *stats* as a human-readable text block."""
    lines = [
        _colour("─" * 60, _CYAN, use_colour),
        _colour(f"  error-ledger stats  —  {ATTRIBUTION}", _BOLD, use_colour),
        _colour("─" * 60, _CYAN, use_colour),
        f"  Total entries  : {stats['total']}",
        f"  Resolved       : {_colour(str(stats['resolved']), _GREEN, use_colour)}",
        f"  Unresolved     : {_colour(str(stats['unresolved']), _RED, use_colour)}",
        f"  Parse errors   : {stats['parse_errors']}",
        "",
        "  Priority distribution:",
        "    " + _priority_bar(stats, use_colour),
        _colour("─" * 60, _CYAN, use_colour),
    ]
    return "\n".join(lines)


def render_entry(entry: dict, use_colour: bool, index: int) -> str:
    """Format a single ledger entry as a coloured text block."""
    if "_parse_error" in entry:
        return (
            _colour(f"[#{index}] PARSE ERROR", _RED, use_colour)
            + f" (line {entry.get('_line', '?')}): {entry['_parse_error'][:120]}"
        )

    priority = entry.get("priority", "?")
    colour = _PRIORITY_COLOUR.get(priority, _DIM)
    resolved = entry.get("resolved", False)
    res_flag = (
        _colour("✓ resolved", _GREEN, use_colour)
        if resolved
        else _colour("✗ unresolved", _RED, use_colour)
    )

    ts = entry.get("ts", "")
    category = entry.get("category") or entry.get("pattern") or "—"
    description = entry.get("description") or entry.get("excerpt", "")[:160]
    fix = entry.get("fix", "")
    prevention = entry.get("prevention", "")
    fingerprint = entry.get("fingerprint", "")

    header = _colour(
        f"[#{index}] {priority}  {ts}  fp:{fingerprint}  {res_flag}",
        colour, use_colour
    )
    lines = [header]
    lines.append(f"  Category   : {category}")
    if description:
        lines.append(f"  Description: {description}")
    if fix:
        lines.append(f"  Fix        : {fix}")
    if prevention:
        lines.append(f"  Prevention : {prevention}")
    lines.append("")
    return "\n".join(lines)


def render_entries(entries: list, use_colour: bool) -> str:
    """Format all entries as coloured text."""
    if not entries:
        return _colour("  (no entries match the current filters)", _DIM, use_colour)
    return "\n".join(
        render_entry(e, use_colour, i + 1) for i, e in enumerate(entries)
    )


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ledger_view.py",
        description=(
            "Interactive CLI viewer for error-ledger.jsonl. "
            "Read-only — no writes. "
            "— " + ATTRIBUTION
        ),
    )
    parser.add_argument(
        "--file", "-f",
        default="ledger.jsonl",
        metavar="PATH",
        help="Path to the .jsonl ledger file (default: ledger.jsonl)",
    )
    parser.add_argument(
        "--priority", "-p",
        choices=["P1", "P2", "P3"],
        default=None,
        metavar="LEVEL",
        help="Filter by priority: P1 (red), P2 (yellow), P3 (green)",
    )
    parser.add_argument(
        "--unresolved", "-u",
        action="store_true",
        default=False,
        help="Show only unresolved entries",
    )
    parser.add_argument(
        "--stats", "-s",
        action="store_true",
        default=False,
        help="Show statistics summary instead of entry list",
    )
    parser.add_argument(
        "--json", "-j",
        action="store_true",
        default=False,
        help="Output structured JSON instead of coloured text",
    )
    parser.add_argument(
        "--version", "-V",
        action="version",
        version=f"ledger_view.py {VERSION} — {ATTRIBUTION}",
    )
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    file_path = args.file
    if not os.path.isfile(file_path):
        msg = {
            "error": "ledger_not_found",
            "file": file_path,
            "hint": "Use --file PATH to specify the ledger file.",
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }
        if args.json:
            print(json.dumps(msg, ensure_ascii=False, indent=2))
        else:
            print(f"Error: ledger file not found: {file_path}", file=sys.stderr)
            print(f"Hint : {msg['hint']}", file=sys.stderr)
        return 1

    entries = load_ledger(file_path)

    if args.stats:
        # Stats are always over all entries (no priority/unresolved filter)
        stats = compute_stats(entries)
        if args.json:
            print(json.dumps(stats, ensure_ascii=False, indent=2))
        else:
            use_colour = _supports_colour()
            print(render_stats(stats, use_colour))
        return 0

    # Apply filters
    visible = filter_entries(entries, priority=args.priority,
                              unresolved_only=args.unresolved)

    if args.json:
        output = {
            "file": os.path.abspath(file_path),
            "filters": {
                "priority": args.priority,
                "unresolved_only": args.unresolved,
            },
            "total_in_file": len(entries),
            "shown": len(visible),
            "entries": visible,
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        use_colour = _supports_colour()
        header = _colour(
            f"error-ledger  •  {os.path.abspath(file_path)}\n"
            f"Showing {len(visible)}/{len(entries)} entries"
            + (f"  [priority={args.priority}]" if args.priority else "")
            + ("  [unresolved only]" if args.unresolved else ""),
            _CYAN, use_colour
        )
        print(header)
        print()
        print(render_entries(visible, use_colour))

    return 0


if __name__ == "__main__":
    sys.exit(main())
