"""notifier.py — P1 alert notifier for KEC (v2.4.0).

Original stdlib-only implementation, no network; ideas in original wording,
no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — local-only notifier (مُنبّه محلي فقط):
No network calls, no data leaves the local machine.
On Linux, optionally calls `notify-send` if the binary is present on PATH.
Always appends a structured line to /tmp/kec-alerts.log.

Usage:
    python3 notifier.py --priority P1 --message "text" [--title "title"]
                        [--log PATH] [--dry-run]

Options:
    --priority LEVEL  P1 / P2 / P3 (default: P1)
    --message TEXT    Alert message body (required)
    --title TEXT      Notification title (default: KEC Alert [PRIORITY])
    --log PATH        Log file path (default: /tmp/kec-alerts.log)
    --dry-run         Print what would be sent; do not write log or notify

— KingDarkMN 🧛
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys

# ---------------------------------------------------------------------------
# Safety banner (بوابة الأمان)
# ---------------------------------------------------------------------------
SAFETY_BANNER = (
    "Safety note: stdlib-only, local-only notifier, no network, no secrets; "
    "nothing runs automatically. notify-send used only if present on PATH. "
    "— KingDarkMN \U0001f9db"
)

ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "2.4.0"
DEFAULT_LOG = "/tmp/kec-alerts.log"

# Priorities for which OS notification is dispatched
_NOTIFY_PRIORITIES = {"P1"}


# ---------------------------------------------------------------------------
# Core functions (importable, no side-effects at import time)
# ---------------------------------------------------------------------------

def _now_iso() -> str:
    return datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")


def _build_log_entry(priority: str, message: str, title: str, ts: str) -> str:
    """Return a JSON-serialised alert log line."""
    return json.dumps({
        "ts": ts,
        "priority": priority,
        "title": title,
        "message": message,
        "source": "notifier.py",
        "attribution": ATTRIBUTION,
    }, ensure_ascii=False)


def _notify_send_available() -> bool:
    """Return True if notify-send binary is on PATH."""
    return shutil.which("notify-send") is not None


def _send_desktop_notification(title: str, message: str, urgency: str = "normal") -> bool:
    """
    Attempt to call notify-send.
    Return True on success, False if unavailable or failed.
    Does NOT raise.
    """
    if not _notify_send_available():
        return False
    try:
        subprocess.run(
            ["notify-send", "--urgency", urgency, title, message],
            timeout=5,
            capture_output=True,
        )
        return True
    except (OSError, subprocess.TimeoutExpired, FileNotFoundError):
        return False


def _write_log(log_path: str, line: str) -> None:
    """Append *line* + newline to *log_path*; create file if absent."""
    with open(log_path, "a", encoding="utf-8") as fh:
        fh.write(line + "\n")


def _urgency_for_priority(priority: str) -> str:
    return {"P1": "critical", "P2": "normal", "P3": "low"}.get(priority, "normal")


def notify(
    priority: str,
    message: str,
    title: str | None = None,
    log_path: str = DEFAULT_LOG,
    dry_run: bool = False,
) -> dict:
    """
    Public API — notify about a KEC alert.

    Returns a result dict with keys:
      log_written (bool), desktop_sent (bool), dry_run (bool)
    """
    priority = priority.upper()
    if priority not in ("P1", "P2", "P3"):
        raise ValueError(f"Invalid priority: {priority!r}. Must be P1, P2, or P3.")
    if not message:
        raise ValueError("message must not be empty.")

    effective_title = title or f"KEC Alert [{priority}]"
    ts = _now_iso()
    log_line = _build_log_entry(priority, message, effective_title, ts)

    if dry_run:
        print(f"[dry-run] Would write to {log_path}:")
        print(f"  {log_line}")
        if priority in _NOTIFY_PRIORITIES:
            print(f"[dry-run] Would call notify-send: title={effective_title!r}")
        return {"log_written": False, "desktop_sent": False, "dry_run": True}

    # Always write to log
    _write_log(log_path, log_line)

    # Desktop notification for P1 only (if binary available)
    desktop_sent = False
    if priority in _NOTIFY_PRIORITIES:
        desktop_sent = _send_desktop_notification(
            effective_title, message, _urgency_for_priority(priority)
        )

    return {"log_written": True, "desktop_sent": desktop_sent, "dry_run": False}


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="KEC P1 alert notifier — KingDarkMN 🧛",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=SAFETY_BANNER,
    )
    p.add_argument("--priority", default="P1", choices=["P1", "P2", "P3"],
                   help="Alert priority (default: P1)")
    p.add_argument("--message", required=True, metavar="TEXT",
                   help="Alert message body")
    p.add_argument("--title", default=None, metavar="TEXT",
                   help="Notification title")
    p.add_argument("--log", default=DEFAULT_LOG, metavar="PATH",
                   help=f"Log file path (default: {DEFAULT_LOG})")
    p.add_argument("--dry-run", dest="dry_run", action="store_true",
                   help="Print what would happen; do not write or notify")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args   = parser.parse_args(argv)

    result = notify(
        priority=args.priority,
        message=args.message,
        title=args.title,
        log_path=args.log,
        dry_run=args.dry_run,
    )

    if result["dry_run"]:
        status = "dry-run mode — nothing written"
    else:
        status = (
            f"log={'written' if result['log_written'] else 'FAILED'} | "
            f"desktop={'sent' if result['desktop_sent'] else 'skipped (no notify-send or not P1)'}"
        )
    print(f"[notifier] priority={args.priority} | {status}")
    print(f"[notifier] {SAFETY_BANNER}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
