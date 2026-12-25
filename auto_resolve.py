"""auto_resolve.py — auto-mark stale P2/P3 errors as resolved (v2.4.0).

Original stdlib-only implementation, no network; ideas in original wording,
no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — user-approved writes only (كتابة بموافقة المستخدم فقط):
With --dry-run (default-safe), prints what would change without writing.
Only P2 and P3 entries older than --days (default 7) are eligible.
P1 entries are NEVER auto-resolved; they always require human review.
No network calls, no secrets.

Usage:
    python3 auto_resolve.py --ledger PATH [--days 7] [--dry-run]

Options:
    --ledger PATH   Path to error-ledger.jsonl (required)
    --days N        Mark P2/P3 unresolved entries older than N days (default: 7)
    --dry-run       Print eligible entries without modifying the ledger

— KingDarkMN 🧛
"""
from __future__ import annotations

import argparse
import copy
import datetime
import json
import os
import sys

# ---------------------------------------------------------------------------
# Safety banner (بوابة الأمان)
# ---------------------------------------------------------------------------
SAFETY_BANNER = (
    "Safety note: stdlib-only, no network; P1 entries are NEVER auto-resolved; "
    "use --dry-run first; nothing runs automatically. "
    "— KingDarkMN \U0001f9db"
)

ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "2.4.0"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _now_utc() -> datetime.datetime:
    return datetime.datetime.utcnow()


def _parse_ts(ts_str: str) -> datetime.datetime | None:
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


def _load_ledger(path: str) -> list[tuple[str, dict | None]]:
    """
    Return list of (raw_line, parsed_dict_or_None).
    Preserves blank lines and malformed JSON as (raw_line, None).
    """
    rows: list[tuple[str, dict | None]] = []
    if not os.path.exists(path):
        return rows
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            stripped = line.rstrip("\n")
            if not stripped.strip():
                rows.append(("", None))
                continue
            try:
                obj = json.loads(stripped)
                rows.append((stripped, obj if isinstance(obj, dict) else None))
            except json.JSONDecodeError:
                rows.append((stripped, None))
    return rows


def _write_ledger(path: str, rows: list[tuple[str, dict | None]]) -> None:
    """Atomically rewrite the ledger from updated rows."""
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        for _, obj in rows:
            if obj is None:
                fh.write("\n")
            else:
                fh.write(json.dumps(obj, ensure_ascii=False) + "\n")
    os.replace(tmp_path, path)


def _is_eligible(entry: dict, cutoff: datetime.datetime) -> bool:
    """Return True if the entry should be auto-resolved."""
    if entry.get("priority") == "P1":
        return False  # P1 is NEVER auto-resolved
    if entry.get("priority") not in ("P2", "P3"):
        return False
    if entry.get("resolved"):
        return False
    ts_dt = _parse_ts(entry.get("ts", ""))
    if ts_dt is None:
        return False
    return ts_dt < cutoff


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def auto_resolve(
    ledger_path: str,
    days: int = 7,
    dry_run: bool = True,
) -> dict:
    """
    Mark stale P2/P3 entries as resolved.

    Returns:
        {
          "total": int,
          "eligible": int,
          "resolved_count": int,  # 0 when dry_run=True
          "dry_run": bool,
          "entries": [list of eligible entry dicts]
        }
    """
    if days < 0:
        raise ValueError("--days must be >= 0")

    cutoff = _now_utc() - datetime.timedelta(days=days)
    rows   = _load_ledger(ledger_path)

    eligible_indices: list[int] = []
    for idx, (_, obj) in enumerate(rows):
        if obj is not None and _is_eligible(obj, cutoff):
            eligible_indices.append(idx)

    eligible_entries = [rows[i][1] for i in eligible_indices]
    total  = sum(1 for _, o in rows if isinstance(o, dict))
    result = {
        "total": total,
        "eligible": len(eligible_indices),
        "resolved_count": 0,
        "dry_run": dry_run,
        "entries": eligible_entries,
    }

    if dry_run or not eligible_indices:
        return result

    # Apply: mutate copies, preserve row order
    resolve_ts = _now_utc().strftime("%Y-%m-%dT%H:%M:%SZ")
    new_rows = list(rows)
    for idx in eligible_indices:
        raw, obj = rows[idx]
        updated = copy.deepcopy(obj)
        updated["resolved"]          = True
        updated["auto_resolved_ts"]  = resolve_ts
        updated["auto_resolved_by"]  = f"auto_resolve.py v{VERSION} — KingDarkMN 🧛"
        new_rows[idx]                = (raw, updated)

    _write_ledger(ledger_path, new_rows)
    result["resolved_count"] = len(eligible_indices)
    return result


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="KEC auto-resolver for stale P2/P3 errors — KingDarkMN 🧛",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=SAFETY_BANNER,
    )
    p.add_argument("--ledger", required=True, metavar="PATH",
                   help="Path to error-ledger.jsonl")
    p.add_argument("--days", type=int, default=7, metavar="N",
                   help="Resolve P2/P3 entries older than N days (default: 7)")
    p.add_argument("--dry-run", dest="dry_run", action="store_true",
                   help="Print eligible entries without writing (safe default)")
    return p


def _print_result(result: dict) -> None:
    mode = "DRY-RUN" if result["dry_run"] else "APPLIED"
    print(f"[auto_resolve] mode={mode} | total={result['total']} | "
          f"eligible={result['eligible']} | resolved={result['resolved_count']}")
    for e in result["entries"]:
        ts   = e.get("ts", "unknown")[:19]
        p    = e.get("priority", "?")
        cat  = e.get("category", "unknown")
        desc = e.get("description", "")[:60]
        print(f"  → [{p}] {ts} {cat}: {desc}")
    if result["dry_run"] and result["eligible"] > 0:
        print("[auto_resolve] Re-run without --dry-run to apply changes.")
    elif result["resolved_count"] > 0:
        print(f"[auto_resolve] {result['resolved_count']} entr(ies) marked resolved.")
    elif result["eligible"] == 0:
        print("[auto_resolve] No eligible entries found.")
    print(f"[auto_resolve] {SAFETY_BANNER}")


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args   = parser.parse_args(argv)

    if args.days < 0:
        parser.error("--days must be >= 0")

    if not os.path.exists(args.ledger):
        print(f"[auto_resolve] ERROR: ledger not found: {args.ledger}", file=sys.stderr)
        return 1

    result = auto_resolve(args.ledger, days=args.days, dry_run=args.dry_run)
    _print_result(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
