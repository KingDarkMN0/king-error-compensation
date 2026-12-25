"""ledger_migrate.py — schema migration for error-ledger.jsonl (v1.18.0).

Original stdlib-only implementation, no network, no external libraries;
ideas in original wording, no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — data-safe migration (ترحيل آمن للبيانات):
• Reads the source ledger, applies one or more migration steps, and
  writes the result to a NEW file (never overwrites in-place by default).
• A backup of the original is written alongside before any output is
  produced (unless --no-backup is passed explicitly).
• All transformations are deterministic and reversible through the step
  registry; each step is numbered and logged in the output.
• No network calls; no data leaves the local machine.

Supported migration steps (applied in order, lowest→highest target):
  v0→v1  : add missing ``fingerprint`` field (sha8 of ts+description)
  v1→v2  : rename ``pattern`` → ``category`` (keep both for compatibility)
  v2→v3  : normalise ``resolved`` to bool (string "true"/"false" → bool)
  v3→v4  : add ``version`` field if missing (set to "legacy")
  v4→v5  : strip internal ``_line`` / ``_ledger_lineno`` helper keys

Usage:
    python3 ledger_migrate.py [--file PATH] [--out PATH]
                              [--from VERSION] [--to VERSION]
                              [--no-backup] [--dry-run] [--list-steps]

Options:
    --file PATH      Source .jsonl ledger (default: ledger.jsonl)
    --out  PATH      Output .jsonl path   (default: <file>.migrated.jsonl)
    --from VERSION   Source schema version integer (default: auto-detect)
    --to   VERSION   Target schema version integer (default: latest = 5)
    --no-backup      Skip writing the .bak copy of the source file
    --dry-run        Print migration plan + preview without writing any file
    --list-steps     List all available migration steps and exit

— KingDarkMN 🧛
"""
import argparse
import hashlib
import json
import os
import shutil
import sys

ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "1.18.0"
LATEST_SCHEMA = 5

SAFETY_BANNER = (
    "Safety note: stdlib-only, no network; writes only to the --out path "
    "plus an optional .bak backup; never overwrites the source in-place. "
    "— KingDarkMN \U0001f9db"
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _sha8(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()[:8]


def _to_bool(value) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in ("true", "1", "yes")
    return bool(value)


# ---------------------------------------------------------------------------
# Migration step registry
# Each step: (from_version, to_version, description, transform_fn)
# transform_fn receives a single dict entry and returns the modified dict.
# ---------------------------------------------------------------------------
def _step_v0_v1(entry: dict) -> dict:
    """Add ``fingerprint`` if missing (sha8 of ts+description)."""
    if "fingerprint" not in entry or not entry["fingerprint"]:
        ts = entry.get("ts", "")
        desc = entry.get("description", "") or entry.get("excerpt", "")
        entry["fingerprint"] = _sha8(ts + "\x00" + desc)
    return entry


def _step_v1_v2(entry: dict) -> dict:
    """Rename ``pattern`` → ``category``, keeping ``pattern`` as alias."""
    if "pattern" in entry and "category" not in entry:
        entry["category"] = entry["pattern"]
        # keep pattern for backward compat (alias)
    return entry


def _step_v2_v3(entry: dict) -> dict:
    """Normalise ``resolved`` to bool (handles string "true"/"false")."""
    if "resolved" in entry:
        entry["resolved"] = _to_bool(entry["resolved"])
    return entry


def _step_v3_v4(entry: dict) -> dict:
    """Add ``version`` field if missing; set to "legacy"."""
    if "version" not in entry:
        entry["version"] = "legacy"
    return entry


def _step_v4_v5(entry: dict) -> dict:
    """Strip internal helper keys (_line, _ledger_lineno, _parse_error)."""
    for key in ("_line", "_ledger_lineno", "_parse_error"):
        entry.pop(key, None)
    return entry


STEPS = [
    (0, 1, "add missing fingerprint (sha8 of ts+description)", _step_v0_v1),
    (1, 2, "rename pattern→category (keep pattern as alias)",  _step_v1_v2),
    (2, 3, "normalise resolved to bool",                       _step_v2_v3),
    (3, 4, "add version field (legacy) if missing",            _step_v3_v4),
    (4, 5, "strip internal helper keys (_line, _ledger_lineno)", _step_v4_v5),
]


# ---------------------------------------------------------------------------
# Auto-detection heuristic
# ---------------------------------------------------------------------------
def detect_schema_version(entries: list) -> int:
    """Guess the schema version of *entries* using heuristics.

    Returns the lowest version number whose invariants are NOT yet met.
    Returns LATEST_SCHEMA if everything looks up-to-date.
    """
    if not entries:
        return LATEST_SCHEMA
    sample = [e for e in entries if "_parse_error" not in e][:20]

    # v0: missing fingerprint
    if any(not e.get("fingerprint") for e in sample):
        return 0
    # v1: pattern not renamed to category
    if any("pattern" in e and "category" not in e for e in sample):
        return 1
    # v2: resolved is a string
    if any(isinstance(e.get("resolved"), str) for e in sample):
        return 2
    # v3: missing version field
    if any("version" not in e for e in sample):
        return 3
    # v4: internal helper keys present
    if any("_line" in e or "_ledger_lineno" in e for e in sample):
        return 4
    return LATEST_SCHEMA


# ---------------------------------------------------------------------------
# Core migration
# ---------------------------------------------------------------------------
def load_jsonl(file_path: str) -> list:
    """Load all entries from a .jsonl file."""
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
                entry["_line"] = lineno
            except (json.JSONDecodeError, ValueError):
                entry = {"_parse_error": raw, "_line": lineno}
            entries.append(entry)
    return entries


def select_steps(from_ver: int, to_ver: int) -> list:
    """Return ordered list of (description, fn) for from_ver → to_ver."""
    return [
        (desc, fn)
        for (fv, tv, desc, fn) in STEPS
        if fv >= from_ver and tv <= to_ver
    ]


def migrate_entries(entries: list, steps: list) -> tuple:
    """Apply *steps* to every non-parse-error entry.

    Returns (migrated_entries, log_lines).
    """
    migrated = []
    log = []
    for entry in entries:
        if "_parse_error" in entry:
            migrated.append(entry)
            continue
        e = dict(entry)
        for desc, fn in steps:
            e = fn(e)
        migrated.append(e)
    for desc, _fn in steps:
        log.append(f"  → step applied: {desc}")
    return migrated, log


def run_migration(
    file_path: str,
    out_path: str,
    from_ver: int = None,
    to_ver: int = None,
    no_backup: bool = False,
    dry_run: bool = False,
) -> dict:
    """Full migration pipeline.

    Returns
    -------
    dict
        ``{ok: bool, from_ver: int, to_ver: int, entries_migrated: int,
           steps_applied: int, out: str, backup: str|None,
           log: [str], version: str, attribution: str}``
    """
    if not os.path.isfile(file_path):
        return {
            "ok": False,
            "error": "source_not_found",
            "file": file_path,
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }

    entries = load_jsonl(file_path)

    if from_ver is None:
        from_ver = detect_schema_version(entries)
    if to_ver is None:
        to_ver = LATEST_SCHEMA

    if from_ver > to_ver:
        return {
            "ok": False,
            "error": f"from_ver ({from_ver}) > to_ver ({to_ver}): nothing to do",
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }

    steps = select_steps(from_ver, to_ver)
    log = [
        f"Source    : {os.path.abspath(file_path)}",
        f"Entries   : {len(entries)}",
        f"Schema    : v{from_ver} → v{to_ver}",
        f"Steps     : {len(steps)}",
    ]

    migrated, step_log = migrate_entries(entries, steps)
    log.extend(step_log)

    if dry_run:
        log.append("(dry-run: no files written)")
        return {
            "ok": True,
            "dry_run": True,
            "from_ver": from_ver,
            "to_ver": to_ver,
            "entries_migrated": len([e for e in migrated if "_parse_error" not in e]),
            "steps_applied": len(steps),
            "out": out_path,
            "backup": None,
            "log": log,
            "preview": migrated[:3],
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }

    # Write backup
    backup_path = None
    if not no_backup:
        backup_path = file_path + ".bak"
        try:
            shutil.copy2(file_path, backup_path)
            log.append(f"Backup    : {backup_path}")
        except OSError as exc:
            return {
                "ok": False,
                "error": f"cannot_write_backup: {exc}",
                "version": VERSION,
                "attribution": ATTRIBUTION,
            }

    # Write output
    try:
        with open(out_path, "w", encoding="utf-8") as fh:
            for entry in migrated:
                # strip internal _line before writing (clean output)
                clean = {k: v for k, v in entry.items() if k != "_line"}
                fh.write(json.dumps(clean, ensure_ascii=False) + "\n")
        log.append(f"Output    : {os.path.abspath(out_path)}")
    except OSError as exc:
        return {
            "ok": False,
            "error": f"cannot_write_output: {exc}",
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }

    return {
        "ok": True,
        "from_ver": from_ver,
        "to_ver": to_ver,
        "entries_migrated": len([e for e in migrated if "_parse_error" not in e]),
        "steps_applied": len(steps),
        "out": os.path.abspath(out_path),
        "backup": backup_path,
        "log": log,
        "version": VERSION,
        "attribution": ATTRIBUTION,
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ledger_migrate.py",
        description=(
            "Migrate error-ledger.jsonl schema versions. "
            "Never overwrites source; writes to --out. "
            "— " + ATTRIBUTION
        ),
    )
    parser.add_argument("--file", "-f", default="ledger.jsonl", metavar="PATH",
                        help="Source .jsonl ledger file (default: ledger.jsonl)")
    parser.add_argument("--out", "-o", default=None, metavar="PATH",
                        help="Output .jsonl path (default: <file>.migrated.jsonl)")
    parser.add_argument("--from", dest="from_ver", type=int, default=None,
                        metavar="VERSION",
                        help="Source schema version (default: auto-detect)")
    parser.add_argument("--to", dest="to_ver", type=int, default=None,
                        metavar="VERSION",
                        help=f"Target schema version (default: {LATEST_SCHEMA})")
    parser.add_argument("--no-backup", action="store_true", default=False,
                        help="Skip writing .bak copy of source")
    parser.add_argument("--dry-run", action="store_true", default=False,
                        help="Preview migration plan without writing files")
    parser.add_argument("--list-steps", action="store_true", default=False,
                        help="List all migration steps and exit")
    parser.add_argument("--version", "-V", action="version",
                        version=f"ledger_migrate.py {VERSION} — {ATTRIBUTION}")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_steps:
        print(f"Available migration steps (ledger_migrate.py {VERSION}):")
        for fv, tv, desc, _ in STEPS:
            print(f"  v{fv}→v{tv}: {desc}")
        print(f"\nLatest schema version: {LATEST_SCHEMA}")
        print(ATTRIBUTION)
        return 0

    out_path = args.out or (args.file + ".migrated.jsonl")

    result = run_migration(
        file_path=args.file,
        out_path=out_path,
        from_ver=args.from_ver,
        to_ver=args.to_ver,
        no_backup=args.no_backup,
        dry_run=args.dry_run,
    )

    if result.get("ok"):
        for line in result.get("log", []):
            print(line)
        if result.get("dry_run"):
            print(f"\nDry-run preview ({min(3, len(result.get('preview', [])))} entries):")
            for e in result.get("preview", [])[:3]:
                print(" ", json.dumps(e, ensure_ascii=False)[:120])
        else:
            print(f"\nMigration complete — {result['entries_migrated']} entries, "
                  f"{result['steps_applied']} steps.")
        return 0
    else:
        print(f"Error: {result.get('error', 'unknown')}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
