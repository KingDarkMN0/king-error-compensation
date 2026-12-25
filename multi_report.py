"""multi_report.py — unified HTML report for all registered projects (v2.3.0).

Original stdlib-only implementation, no network, no writes outside the
output HTML file; ideas in original wording, no upstream code or text
copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — report only, no automatic action (تقرير فقط لا إجراء تلقائي):
Reads ledger.jsonl files from all registered projects; generates one
HTML report. NEVER modifies any ledger file. Human review required for
all P1 decisions.

Usage:
    python3 multi_report.py [--output report.html] [--registry ~/.kec/registry.json]

— KingDarkMN 🧛
"""
from __future__ import annotations

import argparse
import datetime
import html
import json
import sys
from pathlib import Path

SAFETY_BANNER = (
    "Safety note: stdlib-only, no network, writes only to specified output HTML; "
    "nothing runs automatically. Human review required for P1 decisions. "
    "— KingDarkMN \U0001f9db"
)
ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "2.3.0"

_P_COLOURS = {
    "P1": "#e74c3c",
    "P2": "#e67e22",
    "P3": "#27ae60",
    "unknown": "#95a5a6",
}


def _load_registry(registry_path: str | None = None) -> dict:
    path = Path(registry_path) if registry_path else Path.home() / ".kec" / "registry.json"
    if not path.exists():
        return {"projects": {}}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {"projects": {}}


def _read_ledger(ledger_path: str) -> list:
    path = Path(ledger_path)
    if not path.exists():
        return []
    entries = []
    try:
        for raw in path.read_text(encoding="utf-8").splitlines():
            raw = raw.strip()
            if not raw:
                continue
            try:
                e = json.loads(raw)
                if isinstance(e, dict):
                    entries.append(e)
            except json.JSONDecodeError:
                continue
    except OSError:
        pass
    return entries


def collect_data(registry_path: str | None = None) -> dict:
    registry = _load_registry(registry_path)
    projects_meta = registry.get("projects", {})
    projects = {}
    totals = {"P1": 0, "P2": 0, "P3": 0, "unknown": 0, "total": 0}

    for name, meta in sorted(projects_meta.items()):
        ledger_path = meta.get("ledger", "")
        entries = _read_ledger(ledger_path)
        counts = {"P1": 0, "P2": 0, "P3": 0, "unknown": 0, "total": 0}
        for entry in entries:
            p = entry.get("priority", "unknown")
            if p in counts:
                counts[p] += 1
            else:
                counts["unknown"] += 1
            counts["total"] += 1
        for k in ("P1", "P2", "P3", "unknown", "total"):
            totals[k] = totals.get(k, 0) + counts[k]
        projects[name] = {
            "ledger": ledger_path, "entries": entries, "counts": counts,
            "added_at": meta.get("added_at", ""),
        }

    return {
        "projects": projects, "totals": totals,
        "generated_at": datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z",
    }


def _bar(value: int, total: int, colour: str) -> str:
    pct = 0.0 if total == 0 else min(100.0, value / total * 100)
    return (
        f'<div style="background:#ecf0f1;border-radius:4px;height:14px;width:120px;'
        f'display:inline-block;vertical-align:middle;">'
        f'<div style="background:{colour};width:{pct:.1f}%;height:100%;'
        f'border-radius:4px;"></div></div>&nbsp;<small>{value}</small>'
    )


def _priority_badge(priority: str) -> str:
    colour = _P_COLOURS.get(priority, "#95a5a6")
    return (
        f'<span style="background:{colour};color:#fff;padding:2px 7px;'
        f'border-radius:3px;font-size:.8em;">{html.escape(priority)}</span>'
    )


def _comparison_table(data: dict) -> str:
    projects = data["projects"]
    if not projects:
        return "<p><em>No projects registered.</em></p>"
    c1, c2, c3 = _P_COLOURS["P1"], _P_COLOURS["P2"], _P_COLOURS["P3"]
    rows = []
    for name, proj in sorted(projects.items()):
        counts = proj["counts"]
        total = counts["total"] or 1
        rows.append(
            f"<tr><td><strong>{html.escape(name)}</strong></td>"
            f"<td>{_bar(counts['P1'], total, c1)}</td>"
            f"<td>{_bar(counts['P2'], total, c2)}</td>"
            f"<td>{_bar(counts['P3'], total, c3)}</td>"
            f"<td>{counts['total']}</td>"
            f"<td><small style='color:#888'>{html.escape(proj['ledger'][:60])}</small></td></tr>"
        )
    return (
        "<table style='border-collapse:collapse;width:100%;'>"
        "<thead><tr style='background:#2c3e50;color:#fff;'>"
        "<th style='padding:8px;text-align:left;'>Project / \u0627\u0644\u0645\u0634\u0631\u0648\u0639</th>"
        "<th style='padding:8px;'>P1 \u26a0\ufe0f</th><th style='padding:8px;'>P2 \U0001f538</th>"
        "<th style='padding:8px;'>P3 \u2705</th>"
        "<th style='padding:8px;'>Total / \u0627\u0644\u0645\u062c\u0645\u0648\u0639</th>"
        "<th style='padding:8px;text-align:left;'>Ledger</th></tr></thead>"
        "<tbody>" + "".join(rows) + "</tbody></table>"
    )


def _entries_section(name: str, proj: dict) -> str:
    entries = proj["entries"]
    if not entries:
        return "<p><em>No entries in ledger.</em></p>"
    items = []
    for entry in entries:
        priority = entry.get("priority", "unknown")
        badge = _priority_badge(priority)
        ts = html.escape(str(entry.get("ts", "")))
        cat = html.escape(str(entry.get("category", "")))
        desc = html.escape(str(entry.get("description", "")))
        fix = html.escape(str(entry.get("fix", "")))
        icon = "\u2705" if entry.get("resolved", False) else "\U0001f534"
        items.append(
            f"<div style='border:1px solid #ddd;border-radius:4px;"
            f"padding:10px;margin-bottom:8px;background:#fafafa;'>"
            f"<div style='margin-bottom:4px;'>{badge} "
            f"<code style='font-size:.8em;color:#555;'>{ts}</code> "
            f"{icon} <strong>{cat}</strong></div>"
            f"<div style='margin-bottom:4px;'>{desc}</div>"
            f"<div style='color:#27ae60;font-size:.9em;'>Fix: {fix}</div></div>"
        )
    return "".join(items)


def build_html(data: dict) -> str:
    generated = html.escape(data.get("generated_at", ""))
    totals = data.get("totals", {})
    projects = data.get("projects", {})
    n_projects = len(projects)
    comparison = _comparison_table(data)
    c1, c2, c3 = _P_COLOURS["P1"], _P_COLOURS["P2"], _P_COLOURS["P3"]

    sections = []
    for name, proj in sorted(projects.items()):
        counts = proj["counts"]
        sections.append(
            f"<section style='margin-bottom:40px;'>"
            f"<h2 style='color:#2c3e50;border-bottom:2px solid #3498db;padding-bottom:4px;'>"
            f"\U0001f4c1 {html.escape(name)}</h2>"
            f"<p><span style='color:{c1};font-weight:bold;'>P1: {counts['P1']}</span> &nbsp;"
            f"<span style='color:{c2};font-weight:bold;'>P2: {counts['P2']}</span> &nbsp;"
            f"<span style='color:{c3};font-weight:bold;'>P3: {counts['P3']}</span> &nbsp;"
            f"Total: {counts['total']}</p>"
            + _entries_section(name, proj) + "</section>"
        )

    sections_html = "\n".join(sections) if sections else "<p><em>No projects registered.</em></p>"
    p1t, p2t, p3t, tot = totals.get("P1", 0), totals.get("P2", 0), totals.get("P3", 0), totals.get("total", 0)

    return f"""<!DOCTYPE html>
<html lang="ar" dir="auto">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>KEC Multi-Project Report \u2014 KingDarkMN \U0001f9db</title>
<style>
  body {{ font-family: system-ui, sans-serif; margin: 0; padding: 20px 40px;
         background: #f4f6f9; color: #2c3e50; }}
  h1   {{ color: #2c3e50; }}
  td, th {{ padding: 8px 12px; border-bottom: 1px solid #ddd; }}
  tr:nth-child(even) {{ background: #f9f9f9; }}
  .banner {{ background:#2c3e50; color:#ecf0f1; padding:12px 20px;
             border-radius:6px; margin-bottom:24px; font-size:.85em; }}
  .totals {{ display:flex; gap:20px; flex-wrap:wrap; margin-bottom:28px; }}
  .total-card {{ background:#fff; border-radius:6px; padding:16px 24px;
                 box-shadow:0 1px 4px rgba(0,0,0,.1); min-width:120px; }}
</style>
</head>
<body>
<div class="banner">
\u26a0\ufe0f Safety note: stdlib-only, no network. This report is read-only.
Human review required for P1 decisions. \u2014 KingDarkMN \U0001f9db
</div>
<h1>\U0001f9db KEC Multi-Project Report</h1>
<p>Generated / \u062a\u0627\u0631\u064a\u062e \u0627\u0644\u0625\u0646\u0634\u0627\u0621: <strong>{generated}</strong> &nbsp;|\u00a0
Projects / \u0627\u0644\u0645\u0634\u0627\u0631\u064a\u0639: <strong>{n_projects}</strong></p>
<div class="totals">
  <div class="total-card"><div style="font-size:2em;color:{c1};font-weight:bold;">{p1t}</div><div>P1 \u2014 \u062c\u0633\u064a\u0645</div></div>
  <div class="total-card"><div style="font-size:2em;color:{c2};font-weight:bold;">{p2t}</div><div>P2 \u2014 \u0645\u062a\u0648\u0633\u0637</div></div>
  <div class="total-card"><div style="font-size:2em;color:{c3};font-weight:bold;">{p3t}</div><div>P3 \u2014 \u0628\u0633\u064a\u0637</div></div>
  <div class="total-card"><div style="font-size:2em;font-weight:bold;">{tot}</div><div>Total / \u0627\u0644\u0645\u062c\u0645\u0648\u0639</div></div>
</div>
<h2>\U0001f4ca Cross-project comparison / \u0645\u0642\u0627\u0631\u0646\u0629 \u0627\u0644\u0645\u0634\u0627\u0631\u064a\u0639</h2>
{comparison}
<hr style="margin:40px 0;">
<h2>\U0001f4cb Per-project details / \u062a\u0641\u0627\u0635\u064a\u0644 \u0643\u0644 \u0645\u0634\u0631\u0648\u0639</h2>
{sections_html}
<footer style="margin-top:40px;padding-top:16px;border-top:1px solid #ddd;font-size:.8em;color:#888;">
KingDarkMN \U0001f9db \u2014 https://github.com/KingDarkMN0/king-error-compensation &nbsp;|\u00a0 v{VERSION}
</footer>
</body>
</html>"""


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="multi_report.py",
        description="Generate a unified HTML report for all registered projects \u2014 KingDarkMN \U0001f9db",
    )
    parser.add_argument("--output", "-o", metavar="PATH", default="multi_report.html",
                        help="Output HTML file (default: multi_report.html)")
    parser.add_argument("--registry", metavar="PATH",
                        help="Override default registry path (~/.kec/registry.json)")
    return parser


def main(argv: list | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    data = collect_data(registry_path=getattr(args, "registry", None))
    html_content = build_html(data)
    out_path = Path(args.output)
    try:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(html_content, encoding="utf-8")
    except OSError as exc:
        print(json.dumps({"error": str(exc)}))
        return 1
    print(json.dumps({"status": "ok", "output": str(out_path.resolve()),
                      "projects": len(data["projects"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
