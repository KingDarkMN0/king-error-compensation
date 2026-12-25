"""ledger_report.py — HTML report generator for error-ledger.jsonl (v1.18.0).

Original stdlib-only implementation, no network, no external libraries;
ideas in original wording, no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — report generator only (مولّد تقارير فقط):
This tool reads ledger.jsonl and produces a standalone HTML report file.
It NEVER modifies the ledger or sends data over the network.

Usage:
    python3 ledger_report.py [--file PATH] [--out PATH]

Options:
    --file PATH   Path to the input .jsonl ledger file
                  (default: ledger.jsonl in the current directory)
    --out  PATH   Output HTML file path
                  (default: ledger_report.html in the current directory)

Output: a self-contained HTML file with:
  • RTL-aware Arabic / mixed-language text
  • A styled table of all ledger entries (colour-coded P1/P2/P3)
  • A pure-CSS bar chart for P1/P2/P3 distribution
  • No external dependencies — a single .html file you can open offline

— KingDarkMN 🧛
"""
import argparse
import json
import os
import sys
from datetime import datetime

ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "1.18.0"

SAFETY_BANNER = (
    "Safety note: stdlib-only, no network, read ledger → write HTML only; "
    "nothing runs automatically. Human review required for P1 decisions. "
    "— KingDarkMN \U0001f9db"
)

# ---------------------------------------------------------------------------
# Priority colours (HTML)
# ---------------------------------------------------------------------------
_P_COLOUR = {
    "P1": "#e74c3c",   # red
    "P2": "#f39c12",   # amber
    "P3": "#27ae60",   # green
}
_P_BG = {
    "P1": "#fdf2f2",
    "P2": "#fefae0",
    "P3": "#f0faf4",
}


def _esc(text: str) -> str:
    """Minimal HTML-entity escaping (no external deps)."""
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


# ---------------------------------------------------------------------------
# Ledger loading (mirrors ledger_view.py)
# ---------------------------------------------------------------------------
def load_ledger(file_path: str) -> list:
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
                entry.setdefault("_line", lineno)
            except (json.JSONDecodeError, ValueError):
                entry = {"_parse_error": raw, "_line": lineno}
            entries.append(entry)
    return entries


def compute_stats(entries: list) -> dict:
    """Compute summary statistics over *entries*."""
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
    }


# ---------------------------------------------------------------------------
# HTML builders
# ---------------------------------------------------------------------------
def _css() -> str:
    return """
    <style>
      /* Base reset & RTL-aware typography */
      *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
      body {
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 14px;
        background: #f5f7fa;
        color: #2c3e50;
        padding: 24px;
        direction: ltr;          /* default LTR; Arabic cells switch locally */
      }
      h1 { font-size: 1.6rem; margin-bottom: 4px; }
      h2 { font-size: 1.1rem; margin: 24px 0 10px; color: #34495e; }
      .subtitle { color: #7f8c8d; font-size: 0.85rem; margin-bottom: 20px; }
      .attribution { font-size: 0.8rem; color: #95a5a6; margin-top: 32px; }

      /* ── Summary cards ── */
      .cards { display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 24px; }
      .card {
        background: #fff; border-radius: 8px; padding: 16px 20px;
        box-shadow: 0 1px 4px rgba(0,0,0,.08);
        min-width: 120px; text-align: center;
      }
      .card .num  { font-size: 2rem; font-weight: 700; }
      .card .label{ font-size: 0.75rem; color: #7f8c8d; margin-top: 2px; }
      .card.p1 .num { color: #e74c3c; }
      .card.p2 .num { color: #f39c12; }
      .card.p3 .num { color: #27ae60; }
      .card.total .num { color: #2980b9; }
      .card.resolved .num { color: #27ae60; }
      .card.unresolved .num { color: #e74c3c; }

      /* ── Bar chart ── */
      .chart { background: #fff; border-radius: 8px; padding: 20px;
               box-shadow: 0 1px 4px rgba(0,0,0,.08); margin-bottom: 24px; }
      .bar-row { display: flex; align-items: center; gap: 10px; margin: 6px 0; }
      .bar-label { width: 32px; font-weight: 700; font-size: 0.85rem; }
      .bar-track { flex: 1; background: #ecf0f1; border-radius: 4px; height: 22px;
                   overflow: hidden; }
      .bar-fill  { height: 100%; border-radius: 4px; transition: width .4s; }
      .bar-count { width: 32px; text-align: right; font-size: 0.85rem;
                   color: #7f8c8d; }

      /* ── Entry table ── */
      table { width: 100%; border-collapse: collapse; background: #fff;
              border-radius: 8px; overflow: hidden;
              box-shadow: 0 1px 4px rgba(0,0,0,.08); }
      thead tr { background: #34495e; color: #fff; }
      thead th { padding: 10px 12px; text-align: left; font-size: 0.8rem;
                 text-transform: uppercase; letter-spacing: .04em; }
      tbody tr:nth-child(even) { background: #f9f9fb; }
      tbody tr:hover { background: #eef2f7; }
      td { padding: 8px 12px; vertical-align: top; font-size: 0.85rem;
           border-bottom: 1px solid #ecf0f1; }
      .badge {
        display: inline-block; padding: 2px 8px; border-radius: 12px;
        font-size: 0.75rem; font-weight: 700; color: #fff;
      }
      .badge-P1 { background: #e74c3c; }
      .badge-P2 { background: #f39c12; }
      .badge-P3 { background: #27ae60; }
      .badge-unknown { background: #95a5a6; }
      .resolved-yes { color: #27ae60; font-weight: 700; }
      .resolved-no  { color: #e74c3c; }
      .ts { color: #7f8c8d; font-size: 0.75rem; white-space: nowrap; }
      .fp { font-family: monospace; color: #95a5a6; font-size: 0.75rem; }
      .description { max-width: 320px; word-break: break-word; }
      .rtl-cell { direction: rtl; text-align: right; unicode-bidi: embed; }
      /* parse-error row */
      .parse-error { background: #fff3cd !important; color: #856404;
                     font-family: monospace; font-size: 0.75rem; }
    </style>
"""


def _stat_cards_html(stats: dict) -> str:
    bp = stats["by_priority"]
    cards = [
        ("total",     stats["total"],       "Total"),
        ("resolved",  stats["resolved"],    "Resolved"),
        ("unresolved",stats["unresolved"],  "Unresolved"),
        ("p1",        bp.get("P1", 0),      "P1"),
        ("p2",        bp.get("P2", 0),      "P2"),
        ("p3",        bp.get("P3", 0),      "P3"),
    ]
    html = '<div class="cards">\n'
    for cls, num, label in cards:
        html += (
            f'  <div class="card {cls}">'
            f'<div class="num">{num}</div>'
            f'<div class="label">{_esc(label)}</div></div>\n'
        )
    html += "</div>\n"
    return html


def _bar_chart_html(stats: dict) -> str:
    bp = stats["by_priority"]
    max_val = max(bp.values(), default=1) or 1
    html = '<div class="chart">\n<h2>Priority Distribution</h2>\n'
    for p, colour in [("P1", "#e74c3c"), ("P2", "#f39c12"), ("P3", "#27ae60")]:
        count = bp.get(p, 0)
        pct = int(count / max_val * 100) if max_val else 0
        html += (
            f'<div class="bar-row">'
            f'<span class="bar-label" style="color:{colour}">{_esc(p)}</span>'
            f'<div class="bar-track">'
            f'<div class="bar-fill" style="width:{pct}%;background:{colour}"></div>'
            f'</div>'
            f'<span class="bar-count">{count}</span>'
            f'</div>\n'
        )
    html += "</div>\n"
    return html


def _entries_table_html(entries: list) -> str:
    html = (
        '<table>\n'
        '<thead><tr>'
        '<th>#</th><th>Priority</th><th>Timestamp</th>'
        '<th>Category / Pattern</th><th>Description</th>'
        '<th>Fix</th><th>Resolved</th><th>Fingerprint</th>'
        '</tr></thead>\n'
        '<tbody>\n'
    )
    for i, entry in enumerate(entries, start=1):
        if "_parse_error" in entry:
            html += (
                f'<tr class="parse-error">'
                f'<td>{i}</td>'
                f'<td colspan="7">PARSE ERROR (line {entry.get("_line","?")}): '
                f'{_esc(entry["_parse_error"][:200])}</td>'
                f'</tr>\n'
            )
            continue

        priority = entry.get("priority", "")
        badge_cls = f"badge-{priority}" if priority in ("P1", "P2", "P3") else "badge-unknown"
        ts = _esc(entry.get("ts", ""))
        category = _esc(entry.get("category") or entry.get("pattern") or "—")
        description = _esc((entry.get("description") or entry.get("excerpt", ""))[:300])
        fix = _esc(entry.get("fix", "")[:200])
        prevention = _esc(entry.get("prevention", "")[:200])
        fp = _esc(entry.get("fingerprint", ""))
        resolved = entry.get("resolved", False)
        res_html = (
            '<span class="resolved-yes">✓</span>'
            if resolved
            else '<span class="resolved-no">✗</span>'
        )
        # Detect Arabic / RTL content heuristic: >30% chars in Arabic range
        def _is_rtl(s: str) -> bool:
            ar = sum(1 for c in s if "\u0600" <= c <= "\u06ff")
            return bool(s) and ar / len(s) > 0.3

        desc_cls = "description rtl-cell" if _is_rtl(description) else "description"
        fix_note = fix
        if prevention:
            fix_note = fix + (f"<br><small><em>Prevention: {prevention}</em></small>" if fix else prevention)

        html += (
            f'<tr>'
            f'<td>{i}</td>'
            f'<td><span class="badge {badge_cls}">{_esc(priority)}</span></td>'
            f'<td class="ts">{ts}</td>'
            f'<td>{category}</td>'
            f'<td class="{desc_cls}">{description}</td>'
            f'<td>{fix_note}</td>'
            f'<td>{res_html}</td>'
            f'<td class="fp">{fp}</td>'
            f'</tr>\n'
        )
    html += "</tbody>\n</table>\n"
    return html


def render_html(entries: list, stats: dict, source_path: str) -> str:
    """Build the complete HTML document string."""
    generated_at = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    title = "Error Ledger Report"
    html = f"""<!DOCTYPE html>
<html lang="ar-x-mixed" dir="ltr">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width,initial-scale=1"/>
  <title>{_esc(title)}</title>
  {_css()}
</head>
<body>
  <h1>{_esc(title)}</h1>
  <div class="subtitle">
    Source: {_esc(os.path.abspath(source_path))} &nbsp;|&nbsp;
    Generated: {_esc(generated_at)} &nbsp;|&nbsp;
    {_esc(ATTRIBUTION)}
  </div>

  {_stat_cards_html(stats)}
  {_bar_chart_html(stats)}

  <h2>All Entries ({stats['total']})</h2>
  {_entries_table_html(entries)}

  <div class="attribution">
    Generated by ledger_report.py v{_esc(VERSION)} — {_esc(ATTRIBUTION)}<br/>
    {_esc(SAFETY_BANNER)}
  </div>
</body>
</html>
"""
    return html


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ledger_report.py",
        description=(
            "Generate an HTML report from error-ledger.jsonl. "
            "No external dependencies, no network. "
            "— " + ATTRIBUTION
        ),
    )
    parser.add_argument(
        "--file", "-f",
        default="ledger.jsonl",
        metavar="PATH",
        help="Path to the input .jsonl ledger file (default: ledger.jsonl)",
    )
    parser.add_argument(
        "--out", "-o",
        default="ledger_report.html",
        metavar="PATH",
        help="Output HTML file path (default: ledger_report.html)",
    )
    parser.add_argument(
        "--version", "-V",
        action="version",
        version=f"ledger_report.py {VERSION} — {ATTRIBUTION}",
    )
    return parser


def generate_report(file_path: str, out_path: str) -> dict:
    """Main generation function — usable from Python directly.

    Returns
    -------
    dict
        ``{ok: bool, out: str, total: int, version: str, attribution: str}``
        or ``{ok: False, error: str, ...}``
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
    stats = compute_stats(entries)
    html_content = render_html(entries, stats, file_path)
    try:
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(html_content)
    except OSError as exc:
        return {
            "ok": False,
            "error": f"cannot_write_output: {exc}",
            "out": out_path,
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }
    return {
        "ok": True,
        "out": os.path.abspath(out_path),
        "total": stats["total"],
        "stats": stats,
        "version": VERSION,
        "attribution": ATTRIBUTION,
    }


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    result = generate_report(args.file, args.out)
    if result.get("ok"):
        total = result.get("total", 0)
        print(
            f"Report written: {result['out']}  "
            f"({total} entries)  "
            f"— {ATTRIBUTION}"
        )
        return 0
    else:
        print(
            f"Error: {result.get('error', 'unknown')}  "
            f"file={result.get('file', args.file)}",
            file=sys.stderr,
        )
        return 1


if __name__ == "__main__":
    sys.exit(main())
