"""project_registry.py — multi-project ledger registry (v2.3.0).

Original stdlib-only implementation, no network, no writes outside
~/.kec/registry.json and existing ledger.jsonl files; ideas in
original wording, no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — registry only, no automatic scanning (سجل فقط لا مسح تلقائي):
This module registers ledger.jsonl paths for multiple projects. It does
NOT scan or modify those ledgers automatically. Human invocation required
for every action. ``audit`` only reads ledgers, never writes.

Usage:
    python3 project_registry.py add --name myapp --ledger /path/to/ledger.jsonl
    python3 project_registry.py list
    python3 project_registry.py remove --name myapp
    python3 project_registry.py audit

Output:
    ``add``    — prints confirmation JSON
    ``list``   — prints JSON array of registered projects
    ``remove`` — prints confirmation JSON
    ``audit``  — prints JSON report with P1/P2/P3 counts per project

No network calls; no data leaves the local machine.

— KingDarkMN 🧛
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Safety banner (بوابة الأمان)
# ---------------------------------------------------------------------------
SAFETY_BANNER = (
    "Safety note: stdlib-only, no network, writes only to ~/.kec/registry.json; "
    "nothing runs automatically. Human invocation required. "
    "— KingDarkMN \U0001f9db"
)

ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "2.3.0"

# ---------------------------------------------------------------------------
# Registry path
# ---------------------------------------------------------------------------
_DEFAULT_REGISTRY = Path.home() / ".kec" / "registry.json"


def _registry_path(override: str | None = None) -> Path:
    if override:
        return Path(override)
    return _DEFAULT_REGISTRY


# ---------------------------------------------------------------------------
# Low-level I/O
# ---------------------------------------------------------------------------
def _load_registry(path: Path) -> dict:
    if not path.exists():
        return {"version": VERSION, "projects": {}}
    try:
        text = path.read_text(encoding="utf-8")
        data = json.loads(text)
        if not isinstance(data, dict) or "projects" not in data:
            return {"version": VERSION, "projects": {}}
        return data
    except (json.JSONDecodeError, OSError):
        return {"version": VERSION, "projects": {}}


def _save_registry(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".json.tmp")
    try:
        tmp.write_text(
            json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True),
            encoding="utf-8",
        )
        tmp.replace(path)
    except OSError as exc:
        raise RuntimeError(f"Cannot write registry: {exc}") from exc


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

def cmd_add(name: str, ledger: str, *, registry_override: str | None = None) -> dict:
    """Register a project. Raises ValueError for invalid inputs."""
    name = name.strip()
    if not name:
        raise ValueError("Project name must not be empty.")
    if len(name) > 128:
        raise ValueError("Project name must be <= 128 characters.")
    ledger = ledger.strip()
    if not ledger:
        raise ValueError("Ledger path must not be empty.")

    ledger_path = Path(ledger).expanduser().resolve()
    reg_path = _registry_path(registry_override)
    data = _load_registry(reg_path)
    projects = data.setdefault("projects", {})
    now = datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z"

    if name in projects:
        projects[name]["ledger"] = str(ledger_path)
        projects[name]["updated_at"] = now
        status = "updated"
    else:
        projects[name] = {"name": name, "ledger": str(ledger_path),
                          "added_at": now, "updated_at": now}
        status = "added"

    _save_registry(reg_path, data)
    return {"status": status, "project": projects[name]}


def cmd_list(*, registry_override: str | None = None) -> list:
    reg_path = _registry_path(registry_override)
    data = _load_registry(reg_path)
    return sorted(data.get("projects", {}).values(), key=lambda p: p["name"])


def cmd_remove(name: str, *, registry_override: str | None = None) -> dict:
    name = name.strip()
    reg_path = _registry_path(registry_override)
    data = _load_registry(reg_path)
    projects = data.get("projects", {})
    if name not in projects:
        return {"status": "not_found", "name": name}
    del projects[name]
    _save_registry(reg_path, data)
    return {"status": "removed", "name": name}


def _read_ledger_summary(ledger_path: str) -> dict:
    counts: dict[str, int] = {"P1": 0, "P2": 0, "P3": 0, "unknown": 0, "total": 0}
    unresolved = 0
    path = Path(ledger_path)
    if not path.exists():
        return {"error": f"ledger not found: {ledger_path}", "counts": counts, "unresolved": 0}
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        return {"error": f"cannot read ledger: {exc}", "counts": counts, "unresolved": 0}

    for raw in lines:
        raw = raw.strip()
        if not raw:
            continue
        try:
            entry = json.loads(raw)
        except json.JSONDecodeError:
            continue
        if not isinstance(entry, dict):
            continue
        priority = entry.get("priority", "unknown")
        if priority in counts:
            counts[priority] += 1
        else:
            counts["unknown"] += 1
        counts["total"] += 1
        if not entry.get("resolved", True):
            unresolved += 1

    return {"counts": counts, "unresolved": unresolved}


def cmd_audit(*, registry_override: str | None = None) -> dict:
    reg_path = _registry_path(registry_override)
    data = _load_registry(reg_path)
    projects = data.get("projects", {})
    results: dict[str, dict] = {}
    total: dict[str, int] = {"P1": 0, "P2": 0, "P3": 0, "unknown": 0, "total": 0}

    for name, proj in sorted(projects.items()):
        summary = _read_ledger_summary(proj["ledger"])
        results[name] = {"ledger": proj["ledger"], **summary}
        if "counts" in summary:
            for k, v in summary["counts"].items():
                total[k] = total.get(k, 0) + v

    return {
        "projects": results,
        "totals": total,
        "audited_at": datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z",
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="project_registry.py",
        description="Multi-project ledger registry — KingDarkMN \U0001f9db",
    )
    parser.add_argument("--registry", metavar="PATH",
                        help="Override default registry path (~/.kec/registry.json)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Register a project")
    p_add.add_argument("--name", required=True, help="Project name")
    p_add.add_argument("--ledger", required=True, help="Path to the project's ledger.jsonl")

    sub.add_parser("list", help="List all registered projects")

    p_rm = sub.add_parser("remove", help="Remove a project from the registry")
    p_rm.add_argument("--name", required=True, help="Project name to remove")

    sub.add_parser("audit", help="Run quick audit on every registered project")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    override = getattr(args, "registry", None)

    if args.command == "add":
        try:
            result = cmd_add(args.name, args.ledger, registry_override=override)
        except (ValueError, RuntimeError) as exc:
            print(json.dumps({"error": str(exc)}, ensure_ascii=False))
            return 1
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif args.command == "list":
        print(json.dumps(cmd_list(registry_override=override), ensure_ascii=False, indent=2))
    elif args.command == "remove":
        print(json.dumps(cmd_remove(args.name, registry_override=override), ensure_ascii=False, indent=2))
    elif args.command == "audit":
        print(json.dumps(cmd_audit(registry_override=override), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
