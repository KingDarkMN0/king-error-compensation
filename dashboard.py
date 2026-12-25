"""dashboard.py — live terminal status dashboard for error-ledger.jsonl (v2.4.0).

Original stdlib-only implementation, no network, no writes; ideas in
original wording, no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — read-only dashboard (لوحة للقراءة فقط):
Reads ledger.jsonl and renders a live terminal status view using ANSI
escape codes. No writes, no network, no secrets.

Usage:
    python3 dashboard.py [--ledger PATH] [--refresh N] [--once] [--no-color]

Options:
    --ledger PATH   Path to the ledger .jsonl file (default: ledger.jsonl)
    --refresh N     Refresh interval in seconds (default: 5)
    --once          Print once and exit (non-interactive / CI mode)
    --no-color      Disable ANSI colors

— KingDarkMN 🧛
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import sys
import time

# ---------------------------------------------------------------------------
# Safety banner (بوابة الأمان)
# ---------------------------------------------------------------------------
SAFETY_BANNER = (
    "Safety note: stdlib-only, read-only dashboard, no network, no writes; "
    "nothing runs automatically. Human review required for P1 decisions. "
    "— KingDarkMN \U0001f9db"
)

ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "2.4.0"

# ---------------------------------------------------------------------------
# ANSI helpers
# ---------------------------------------------------------------------------
_RESET  = "\033[0m"
_BOLD   = "\033[1m"
_DIM    = "\033[2m"
_RED    = "\033[91m"
_YELLOW = "\033[93m"
_GREEN  = "\033[92m"
_CYAN   = "\033[96m"
_WHITE  = "\033[97m"

_PRIORITY_COLOUR = {"P1": _RED, "P2": _YELLOW, "P3": _GREEN}

# ANSI clear-screen + move-to-top
_CLEAR = "\033[2J\033[H"


def _c(text: str, code: str, use_colour: bool = True) -> str:
    return f"{code}{text}{_RESET}" if use_colour else text


def _supports_colour() -> bool:
    if os.environ.get("NO_COLOR"):
        return False
    return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()


# ---------------------------------------------------------------------------
# Ledger parsing
# ---------------------------------------------------------------------------
def _load_entries(ledger_path: str) -> list[dict]:
    """Return list of valid ledger dicts; tolerant of malformed lines."""
    entries: list[dict] = []
    if not os.path.exists(ledger_path):
        return entries
    with open(ledger_path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                if isinstance(obj, dict):
                    entries.append(obj)
            except json.JSONDecodeError:
                pass
    return entries


def _parse_ts(ts_str: str) -> datetime.datetime | None:
    """Parse ISO 8601 timestamp; return None on failure."""
    if not ts_str:
        return None
    for fmt in (
        "%Y-%m-%dT%H:%M:%SZ",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%dT%H:%M:%S.%fZ",
        "%Y-%m-%dT%H:%M:%S.%f",
    ):
        try:
            return datetime.datetime.strptime(ts_str, fmt)
        except ValueError:
            pass
    return None


# ---------------------------------------------------------------------------
# Statistics
# ---------------------------------------------------------------------------
def _compute_stats(entries: list[dict]) -> dict:
    """Compute dashboard metrics from entries list."""
    counts: dict[str, int] = {
        "P1": 0, "P2": 0, "P3": 0,
        "total": 0, "resolved": 0, "unresolved": 0,
    }
    for e in entries:
        p = e.get("priority", "P3")
        counts[p] = counts.get(p, 0) + 1
        counts["total"] += 1
        if e.get("resolved"):
            counts["resolved"] += 1
        else:
            counts["unresolved"] += 1

    # Error rate per hour (entries in last 60 min)
    now = datetime.datetime.utcnow()
    one_hour_ago = now - datetime.timedelta(hours=1)
    rate_hour = sum(
        1 for e in entries
        if (_parse_ts(e.get("ts", "")) or datetime.datetime.min) >= one_hour_ago
    )

    # Resolution rate
    total = counts["total"]
    res_rate = (counts["resolved"] / total * 100) if total else 0.0

    # Last 5 unresolved (most-recent first)
    timestamped = [
        (_parse_ts(e.get("ts", "")) or datetime.datetime.min, e)
        for e in entries
    ]
    timestamped.sort(key=lambda x: x[0], reverse=True)
    last5 = [e for _, e in timestamped if not e.get("resolved")][:5]

    return {
        "counts": counts,
        "rate_hour": rate_hour,
        "res_rate": res_rate,
        "last5": last5,
        "as_of": now.strftime("%Y-%m-%d %H:%M:%S UTC"),
    }


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------
def _bar(value: int, total: int, width: int = 20, use_colour: bool = True) -> str:
    if total == 0:
        filled = 0
    else:
        filled = max(0, min(width, int(value / total * width)))
    empty = width - filled
    bar = "█" * filled + "░" * empty
    return _c(bar, _CYAN, use_colour)


def render(stats: dict, ledger_path: str, use_colour: bool = True) -> str:
    """Build the full dashboard string."""
    counts   = stats["counts"]
    last5    = stats["last5"]
    rate_h   = stats["rate_hour"]
    res_rate = stats["res_rate"]
    as_of    = stats["as_of"]
    total    = counts["total"]

    W = 60  # panel width
    sep    = _c("─" * W, _DIM, use_colour)
    title  = _c(f"{'KEC Dashboard':^{W}}", _BOLD + _WHITE, use_colour)
    attrib = _c(f"{'KingDarkMN 🧛':^{W}}", _DIM, use_colour)

    lines: list[str] = [
        sep, title, attrib, sep,
        _c(f" Ledger : {ledger_path}", _DIM, use_colour),
        _c(f" As of  : {as_of}", _DIM, use_colour),
        sep,
    ]

    # Priority counters
    p1_txt = _c("P1 (Critical)", _RED if use_colour else "", use_colour)
    p2_txt = _c("P2 (Moderate)", _YELLOW if use_colour else "", use_colour)
    p3_txt = _c("P3 (Minor)   ", _GREEN if use_colour else "", use_colour)
    lines += [
        _c(" PRIORITY COUNTS", _BOLD, use_colour),
        f"  {p1_txt} : {_c(str(counts['P1']).rjust(5), _RED, use_colour)}  "
        + _bar(counts["P1"], total, use_colour=use_colour),
        f"  {p2_txt} : {_c(str(counts['P2']).rjust(5), _YELLOW, use_colour)}  "
        + _bar(counts["P2"], total, use_colour=use_colour),
        f"  {p3_txt} : {_c(str(counts['P3']).rjust(5), _GREEN, use_colour)}  "
        + _bar(counts["P3"], total, use_colour=use_colour),
        f"  {'Total':<14}  {total:>5}",
        sep,
    ]

    # Resolution status
    resolved_lbl   = _c("Resolved  ", _GREEN, use_colour)
    unresolved_lbl = _c("Unresolved", _RED,   use_colour)
    lines += [
        _c(" RESOLUTION STATUS", _BOLD, use_colour),
        f"  {resolved_lbl} : {counts['resolved']:>5}  ({res_rate:5.1f}%)",
        f"  {unresolved_lbl}: {counts['unresolved']:>5}",
        sep,
    ]

    # Error rate per hour
    rate_colour = _RED if rate_h >= 10 else (_YELLOW if rate_h >= 3 else _GREEN)
    lines += [
        _c(" ERROR RATE / HOUR", _BOLD, use_colour),
        f"  {_c(str(rate_h), rate_colour, use_colour)} new entries in the last 60 minutes",
        sep,
    ]

    # Last 5 unresolved errors
    lines.append(_c(" LAST 5 UNRESOLVED ERRORS", _BOLD, use_colour))
    if not last5:
        lines.append(_c("  ✓ No unresolved errors", _GREEN, use_colour))
    else:
        for idx, e in enumerate(last5, 1):
            p    = e.get("priority", "?")
            ts   = e.get("ts", "unknown")[:19]
            cat  = e.get("category", "unknown")
            desc = e.get("description", "")
            pc   = _PRIORITY_COLOUR.get(p, "")
            p_lbl = _c(f"[{p}]", pc, use_colour)
            short_desc = (desc[:40] + "…") if len(desc) > 40 else desc
            lines.append(f"  {idx}. {p_lbl} {_c(ts, _DIM, use_colour)} {cat}")
            lines.append(f"     {_c(short_desc, _DIM, use_colour)}")

    lines += [
        sep,
        _c(f" {SAFETY_BANNER}", _DIM, use_colour),
        sep,
        "",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Main loop
# ---------------------------------------------------------------------------
def _run(ledger_path: str, refresh: int, once: bool, use_colour: bool) -> None:
    while True:
        entries = _load_entries(ledger_path)
        stats   = _compute_stats(entries)
        frame   = render(stats, ledger_path, use_colour=use_colour)

        if not once:
            sys.stdout.write(_CLEAR)
            sys.stdout.flush()

        sys.stdout.write(frame)
        sys.stdout.flush()

        if once:
            break
        try:
            time.sleep(refresh)
        except KeyboardInterrupt:
            print("\nDashboard stopped. — KingDarkMN 🧛")
            break


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="KEC live terminal dashboard — KingDarkMN 🧛",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=SAFETY_BANNER,
    )
    p.add_argument("--ledger", default="ledger.jsonl", metavar="PATH",
                   help="Path to error-ledger.jsonl (default: ledger.jsonl)")
    p.add_argument("--refresh", type=int, default=5, metavar="N",
                   help="Refresh interval in seconds (default: 5)")
    p.add_argument("--once", action="store_true",
                   help="Print once and exit (CI/non-interactive mode)")
    p.add_argument("--no-color", dest="no_color", action="store_true",
                   help="Disable ANSI colors")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args   = parser.parse_args(argv)

    if args.refresh < 1:
        parser.error("--refresh must be >= 1")

    use_colour = not args.no_color and _supports_colour()
    try:
        _run(args.ledger, args.refresh, args.once, use_colour)
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
