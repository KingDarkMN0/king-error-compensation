"""ledger_export.py — export error-ledger.jsonl to CSV or Markdown (v1.18.0).

Original stdlib-only implementation, no network, no external libraries;
ideas in original wording, no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — read-only exporter (مُصدِّر للقراءة فقط):
Reads ledger.jsonl and writes a new CSV or Markdown file. Never modifies
the ledger. No network calls; no data leaves the local machine.

Usage:
    python3 ledger_export.py [--file PATH] [--out PATH]
                             [--format csv|md] [--priority P1|P2|P3]
                             [--unresolved]

Options:
    --file     PATH     Source .jsonl ledger (default: ledger.jsonl)
    --out      PATH     Output file path
                        (default: ledger_export.csv or ledger_export.md)
    --format   csv|md   Output format: csv or md/markdown (default: csv)
    --priority LEVEL    Filter by priority P1/P2/P3 (default: all)
    --unresolved        Include only unresolved entries

CSV columns (in order):
  ts, priority, category, description, fix, prevention, fingerprint, resolved

Markdown:
  Front-matter header + one section per entry with all fields.
  RTL-aware: right-to-left entries get a dir="rtl" note.

— KingDarkMN 🧛
"""
import argparse
import csv
import io
import json
import os
import sys

ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "1.18.0"

SAFETY_BANNER = (
    "Safety note: stdlib-only, read-only exporter, no network; "
    "writes only to the --out path. "
    "— KingDarkMN \U0001f9db"
)

CSV_FIELDS = [
    "ts", "priority", "category", "description",
    "fix", "prevention", "fingerprint", "resolved",
]


# ---------------------------------------------------------------------------
# Ledger loading + filtering (mirrors ledger_view.py)
# ---------------------------------------------------------------------------
def load_ledger(file_path: str) -> list:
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
    result = []
    for entry in entries:
        if "_parse_error" in entry:
            continue   # skip malformed lines in export
        if priority and entry.get("priority") != priority:
            continue
        if unresolved_only and entry.get("resolved", False):
            continue
        result.append(entry)
    return result


# ---------------------------------------------------------------------------
# CSV export
# ---------------------------------------------------------------------------
def _entry_to_csv_row(entry: dict) -> dict:
    """Flatten an entry dict to the CSV column set."""
    category = entry.get("category") or entry.get("pattern") or ""
    description = entry.get("description") or entry.get("excerpt", "")
    return {
        "ts":          entry.get("ts", ""),
        "priority":    entry.get("priority", ""),
        "category":    category,
        "description": description,
        "fix":         entry.get("fix", ""),
        "prevention":  entry.get("prevention", ""),
        "fingerprint": entry.get("fingerprint", ""),
        "resolved":    str(entry.get("resolved", False)).lower(),
    }


def export_csv(entries: list, out_path: str) -> dict:
    """Write *entries* as CSV to *out_path*.

    Returns
    -------
    dict  ``{ok, out, rows, version, attribution}``
    """
    rows = [_entry_to_csv_row(e) for e in entries]
    try:
        with open(out_path, "w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=CSV_FIELDS,
                                    extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
    except OSError as exc:
        return {
            "ok": False,
            "error": f"cannot_write_csv: {exc}",
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }
    return {
        "ok": True,
        "out": os.path.abspath(out_path),
        "rows": len(rows),
        "version": VERSION,
        "attribution": ATTRIBUTION,
    }


def render_csv_string(entries: list) -> str:
    """Return CSV text as a string (for testing without file I/O)."""
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=CSV_FIELDS, extrasaction="ignore")
    writer.writeheader()
    for entry in entries:
        writer.writerow(_entry_to_csv_row(entry))
    return buf.getvalue()


# ---------------------------------------------------------------------------
# Markdown export
# ---------------------------------------------------------------------------
def _is_rtl(text: str) -> bool:
    """Heuristic: >30% Arabic/Hebrew characters → RTL."""
    if not text:
        return False
    rtl_chars = sum(1 for c in text if "\u0590" <= c <= "\u08ff")
    return rtl_chars / len(text) > 0.3


def _md_escape(text: str) -> str:
    """Minimal Markdown escape (pipe chars break tables)."""
    return str(text).replace("|", "\\|").replace("\n", " ")


def render_markdown(entries: list, source_path: str) -> str:
    """Build a Markdown document string for *entries*."""
    lines = [
        f"# Error Ledger Export",
        f"",
        f"**Source:** `{os.path.abspath(source_path)}`  ",
        f"**Entries:** {len(entries)}  ",
        f"**Generated by:** ledger_export.py v{VERSION} — {ATTRIBUTION}  ",
        f"",
        f"> {SAFETY_BANNER}",
        f"",
    ]

    if not entries:
        lines.append("*(no entries)*")
        return "\n".join(lines)

    # Summary table
    lines += [
        "## Summary",
        "",
        "| # | Priority | Timestamp | Category | Resolved | Fingerprint |",
        "|---|----------|-----------|----------|----------|-------------|",
    ]
    for i, entry in enumerate(entries, start=1):
        priority = entry.get("priority", "?")
        ts       = entry.get("ts", "")
        category = entry.get("category") or entry.get("pattern") or "—"
        resolved = "✓" if entry.get("resolved", False) else "✗"
        fp       = entry.get("fingerprint", "")
        lines.append(
            f"| {i} | {_md_escape(priority)} | {_md_escape(ts)} | "
            f"{_md_escape(category)} | {resolved} | `{_md_escape(fp)}` |"
        )

    lines += ["", "---", ""]

    # Detail sections
    lines.append("## Entries (detail)")
    lines.append("")
    for i, entry in enumerate(entries, start=1):
        priority   = entry.get("priority", "?")
        ts         = entry.get("ts", "")
        category   = entry.get("category") or entry.get("pattern") or "—"
        description = (entry.get("description") or
                       entry.get("excerpt", ""))
        fix        = entry.get("fix", "")
        prevention = entry.get("prevention", "")
        fp         = entry.get("fingerprint", "")
        resolved   = entry.get("resolved", False)
        rtl_note   = "  *(RTL text)*" if _is_rtl(description) else ""

        emoji = {"P1": "🔴", "P2": "🟡", "P3": "🟢"}.get(priority, "⚪")
        res_str = "✓ resolved" if resolved else "✗ unresolved"

        lines += [
            f"### {emoji} #{i}  {priority}  `{fp}`",
            f"",
            f"**Timestamp:** {ts}  ",
            f"**Category:** {_md_escape(category)}  ",
            f"**Status:** {res_str}  ",
            f"",
        ]
        if description:
            lines += [
                f"**Description:**{rtl_note}  ",
                f"{description}",
                f"",
            ]
        if fix:
            lines += [f"**Fix:**  ", f"{fix}", ""]
        if prevention:
            lines += [f"**Prevention:**  ", f"{prevention}", ""]
        lines += ["---", ""]

    return "\n".join(lines)


def export_markdown(entries: list, out_path: str, source_path: str) -> dict:
    """Write *entries* as Markdown to *out_path*.

    Returns
    -------
    dict  ``{ok, out, rows, version, attribution}``
    """
    content = render_markdown(entries, source_path)
    try:
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(content)
    except OSError as exc:
        return {
            "ok": False,
            "error": f"cannot_write_markdown: {exc}",
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }
    return {
        "ok": True,
        "out": os.path.abspath(out_path),
        "rows": len(entries),
        "version": VERSION,
        "attribution": ATTRIBUTION,
    }


# ---------------------------------------------------------------------------
# Main export dispatcher
# ---------------------------------------------------------------------------
def run_export(
    file_path: str,
    out_path: str,
    fmt: str = "csv",
    priority: str = None,
    unresolved_only: bool = False,
) -> dict:
    """Full export pipeline.

    Returns
    -------
    dict  ``{ok, format, out, rows, version, attribution}``  or error dict.
    """
    if not os.path.isfile(file_path):
        return {
            "ok": False,
            "error": "ledger_not_found",
            "file": file_path,
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }

    entries = load_ledger(file_path)
    visible = filter_entries(entries, priority=priority,
                             unresolved_only=unresolved_only)

    fmt = fmt.lower().strip()
    if fmt in ("md", "markdown"):
        result = export_markdown(visible, out_path, file_path)
        result["format"] = "markdown"
    elif fmt == "csv":
        result = export_csv(visible, out_path)
        result["format"] = "csv"
    else:
        return {
            "ok": False,
            "error": f"unknown_format: {fmt!r} (use 'csv' or 'md')",
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }

    result.setdefault("ok", False)
    return result


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ledger_export.py",
        description=(
            "Export error-ledger.jsonl to CSV or Markdown. "
            "Read-only. No network. "
            "— " + ATTRIBUTION
        ),
    )
    parser.add_argument("--file", "-f", default="ledger.jsonl", metavar="PATH",
                        help="Source .jsonl ledger (default: ledger.jsonl)")
    parser.add_argument("--out", "-o", default=None, metavar="PATH",
                        help="Output file (default: ledger_export.csv or .md)")
    parser.add_argument("--format", "-F", dest="fmt",
                        choices=["csv", "md", "markdown"], default="csv",
                        help="Output format: csv or md/markdown (default: csv)")
    parser.add_argument("--priority", "-p",
                        choices=["P1", "P2", "P3"], default=None,
                        help="Filter by priority")
    parser.add_argument("--unresolved", "-u", action="store_true", default=False,
                        help="Include only unresolved entries")
    parser.add_argument("--version", "-V", action="version",
                        version=f"ledger_export.py {VERSION} — {ATTRIBUTION}")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    fmt = args.fmt.lower()
    if args.out is None:
        ext = ".md" if fmt in ("md", "markdown") else ".csv"
        args.out = "ledger_export" + ext

    result = run_export(
        file_path=args.file,
        out_path=args.out,
        fmt=fmt,
        priority=args.priority,
        unresolved_only=args.unresolved,
    )

    if result.get("ok"):
        rows = result.get("rows", 0)
        fmt_label = result.get("format", fmt)
        print(
            f"Export OK [{fmt_label}] — {rows} entries → {result['out']}  "
            f"— {ATTRIBUTION}"
        )
        return 0
    else:
        print(f"Error: {result.get('error', 'unknown')}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
