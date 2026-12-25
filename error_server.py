"""Background log-monitoring server for king-error-compensation (v2.2.0).

Polls any plain-text log file on a configurable interval, calls
error_detector.detect_errors() on every new line batch, writes results to
ledger.jsonl, and prints an immediate P1 alert to stdout.

Accepts OS signals:
  SIGTERM — clean shutdown (finish current cycle, then exit 0).
  SIGUSR1 — print an immediate status report to stdout without stopping.

Usage:
    python3 error_server.py --log PATH [--ledger PATH] [--interval 30]

stdlib only: os, sys, time, signal, threading, json, datetime, argparse,
hashlib, re.  No network; no third-party deps.

IMPORTANT — pattern detection, not truth verification (كشف أنماط لا تحقق):
Detects error patterns using regex heuristics. Human review is essential
for P1 decisions. Nothing here runs automatically; it must be started
explicitly by the user.

— KingDarkMN 🧛
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import re
import signal
import sys
import threading
import time

# ---------------------------------------------------------------------------
# Safety banner (بوابة الأمان)
# ---------------------------------------------------------------------------
SAFETY_BANNER = (
    "Safety note: stdlib-only, no network; writes only to the ledger file "
    "you specify; must be started explicitly by the user. "
    "Human review required for P1 decisions. \u2014 KingDarkMN \U0001f9db"
)

ATTRIBUTION = "KingDarkMN \U0001f9db \u2014 https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "2.2.0"

# ---------------------------------------------------------------------------
# Import error_detector from the same directory (optional — built-in fallback)
# ---------------------------------------------------------------------------
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

try:
    from error_detector import detect_errors, PATTERNS as _EXT_PATTERNS
    _DETECTOR_AVAILABLE = True
except ImportError:
    _DETECTOR_AVAILABLE = False
    _EXT_PATTERNS = []

# ---------------------------------------------------------------------------
# Built-in fallback patterns (same categories as error_detector.py)
# ---------------------------------------------------------------------------
_BUILTIN_RAW = [
    ("P1", "db_corruption",
     r"(?i)(database\s+corrupt|db\s+corrupt|corruption\s+detected"
     r"|disk\s+I/O\s+error|sqlite.*malformed|PRAGMA\s+integrity_check.*FAIL)"),
    ("P1", "crash",
     r"(?i)(segfault|segmentation\s+fault|core\s+dump|fatal\s+error"
     r"|SIGKILL|SIGSEGV|kernel\s+panic|OOM\s+killer|out[\s-]of[\s-]memory[\s-]kill)"),
    ("P1", "unhandled_exception",
     r"(?i)(Traceback\s*\(most\s+recent\s+call\s+last\)|RuntimeError"
     r"|FATAL\s+EXCEPTION|unhandled\s+exception|uncaught\s+exception)"),
    ("P1", "data_loss",
     r"(?i)(data\s+loss|data\s+lost|records?\s+lost|dropped\s+table"
     r"|accidental\s+delete|permanently\s+deleted|irreversible\s+loss)"),
    ("P2", "rate_limit",
     r"(?i)(429|rate[\s_-]limit|too\s+many\s+requests|quota\s+exceeded"
     r"|cooling?\s+down|cooldown|retry[\s_-]after|throttl|backoff)"),
    ("P2", "auth_error",
     r"(?i)(401\s+unauthorized|403\s+forbidden|authentication\s+failed"
     r"|invalid\s+(api[\s_-]?key|token|credential)|no[\s_-]?key)"),
    ("P2", "timeout",
     r"(?i)(timed?\s+out|connection\s+timed?\s+out|deadline\s+exceeded"
     r"|ETIMEOUT|connect\s+timeout)"),
    ("P3", "warning",
     r"(?i)\b(warning|warn|WARN)\b(?!\s*:\s*0\s+warnings?)"),
    ("P3", "deprecation",
     r"(?i)(deprecated|deprecation|will\s+be\s+removed\s+in"
     r"|\bDeprecatedWarning\b|\bFutureWarning\b)"),
]
_BUILTIN_PATTERNS = [(p, n, re.compile(pat)) for p, n, pat in _BUILTIN_RAW]


def _get_patterns():
    if _DETECTOR_AVAILABLE and _EXT_PATTERNS:
        return _EXT_PATTERNS
    return _BUILTIN_PATTERNS


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _sha8(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()[:8]


def _utcnow() -> str:
    return datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z"


def _load_seen_fps(ledger_path: str) -> set:
    seen: set = set()
    if not os.path.isfile(ledger_path):
        return seen
    try:
        with open(ledger_path, "r", encoding="utf-8", errors="replace") as fh:
            for raw in fh:
                raw = raw.strip()
                if not raw:
                    continue
                try:
                    fp = json.loads(raw).get("fingerprint", "")
                    if fp:
                        seen.add(fp)
                except (json.JSONDecodeError, ValueError):
                    pass
    except OSError:
        pass
    return seen


def _append_to_ledger(ledger_path: str, entries: list) -> None:
    try:
        with open(ledger_path, "a", encoding="utf-8") as fh:
            for entry in entries:
                fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except OSError as exc:
        print(f"[error_server] WARNING: cannot write ledger: {exc}",
              file=sys.stderr, flush=True)


def _print_p1_alert(finding: dict) -> None:
    ts = finding.get("ts", _utcnow())
    pattern = finding.get("pattern", "unknown")
    lineno = finding.get("line_no", "?")
    excerpt = finding.get("excerpt", "")
    fp = finding.get("fingerprint", "")
    print(
        f"\n\U0001f6a8 [P1-ALERT] {ts}  pattern={pattern}  line={lineno}  fp={fp}\n"
        f"   excerpt: {excerpt[:160]}\n",
        flush=True,
    )


def _run_detect_with_custom_ledger(
    all_lines: list,
    prev_count: int,
    log_path: str,
    ledger_path: str,
) -> list:
    """Classify new lines (from prev_count onward) and write to ledger_path."""
    patterns = _get_patterns()
    seen = _load_seen_fps(ledger_path)
    findings = []
    new_lines = all_lines[prev_count:]

    for offset, line in enumerate(new_lines):
        lineno = prev_count + offset + 1
        for priority, name, regex in patterns:
            if regex.search(line):
                fp = _sha8(line.strip() + "\x00" + name)
                if fp in seen:
                    break
                seen.add(fp)
                entry = {
                    "ts": _utcnow(),
                    "priority": priority,
                    "pattern": name,
                    "line_no": lineno,
                    "excerpt": line.strip()[:200],
                    "fingerprint": fp,
                    "log_path": os.path.abspath(log_path),
                    "ledger_path": ledger_path,
                    "resolved": False,
                    "version": VERSION,
                    "attribution": ATTRIBUTION,
                }
                findings.append(entry)
                break

    if findings:
        _append_to_ledger(ledger_path, findings)

    return findings


# ---------------------------------------------------------------------------
# Core server class
# ---------------------------------------------------------------------------
class ErrorServer:
    """Background log-monitoring server.

    Parameters
    ----------
    log_path : str
        Path to the log file to monitor.
    ledger_path : str | None
        Path for ledger.jsonl. Defaults to <log_dir>/ledger.jsonl.
    interval : int
        Poll interval in seconds (default 30).
    """

    def __init__(self, log_path: str, ledger_path=None, interval: int = 30):
        self.log_path = os.path.abspath(log_path)
        self.interval = max(1, interval)
        if ledger_path:
            self.ledger_path = os.path.abspath(ledger_path)
        else:
            self.ledger_path = os.path.join(
                os.path.dirname(self.log_path), "ledger.jsonl"
            )
        self._stop_event = threading.Event()
        self._lock = threading.Lock()
        self._last_line_count: int = 0
        self._cycles: int = 0
        self._total_new: int = 0
        self._total_p1: int = 0
        self._start_ts: str = ""

    # ------------------------------------------------------------------
    # Signal handlers
    # ------------------------------------------------------------------
    def _handle_sigterm(self, signum, frame):
        print("\n[error_server] SIGTERM received \u2014 stopping\u2026", flush=True)
        self._stop_event.set()

    def _handle_sigusr1(self, signum, frame):
        self._print_report()

    def _register_signals(self):
        signal.signal(signal.SIGTERM, self._handle_sigterm)
        if hasattr(signal, "SIGUSR1"):
            signal.signal(signal.SIGUSR1, self._handle_sigusr1)

    # ------------------------------------------------------------------
    # Status report
    # ------------------------------------------------------------------
    def _print_report(self):
        now = _utcnow()
        with self._lock:
            report = {
                "event": "status_report",
                "ts": now,
                "server_version": VERSION,
                "log_path": self.log_path,
                "ledger_path": self.ledger_path,
                "interval_s": self.interval,
                "cycles_completed": self._cycles,
                "total_new_findings": self._total_new,
                "total_p1_alerts": self._total_p1,
                "lines_processed": self._last_line_count,
                "started_at": self._start_ts,
                "attribution": ATTRIBUTION,
            }
        print(json.dumps(report, ensure_ascii=False, indent=2), flush=True)

    # ------------------------------------------------------------------
    # Single poll cycle
    # ------------------------------------------------------------------
    def _poll_once(self) -> dict:
        summary = {
            "ts": _utcnow(),
            "new_lines": 0,
            "new_findings": 0,
            "p1_count": 0,
            "error": None,
        }

        if not os.path.isfile(self.log_path):
            summary["error"] = "log_file_not_found"
            return summary

        try:
            with open(self.log_path, "r", encoding="utf-8", errors="replace") as fh:
                all_lines = fh.readlines()
        except OSError as exc:
            summary["error"] = f"cannot_read_log: {exc}"
            return summary

        with self._lock:
            prev_count = self._last_line_count
            self._last_line_count = len(all_lines)

        new_lines = all_lines[prev_count:]
        if not new_lines:
            return summary

        summary["new_lines"] = len(new_lines)

        findings = _run_detect_with_custom_ledger(
            all_lines, prev_count, self.log_path, self.ledger_path
        )

        summary["new_findings"] = len(findings)
        p1_alerts = [f for f in findings if f.get("priority") == "P1"]
        summary["p1_count"] = len(p1_alerts)

        for alert in p1_alerts:
            _print_p1_alert(alert)

        with self._lock:
            self._total_new += len(findings)
            self._total_p1 += len(p1_alerts)

        return summary

    # ------------------------------------------------------------------
    # Main run loop
    # ------------------------------------------------------------------
    def run(self):
        """Start the monitoring loop (blocks until SIGTERM or stop())."""
        self._start_ts = _utcnow()
        self._register_signals()

        print(
            f"[error_server] v{VERSION} started \u2014 {SAFETY_BANNER}\n"
            f"  log     : {self.log_path}\n"
            f"  ledger  : {self.ledger_path}\n"
            f"  interval: {self.interval}s\n"
            f"  pid     : {os.getpid()}\n"
            f"  SIGTERM : clean stop\n"
            f"  SIGUSR1 : immediate report\n",
            flush=True,
        )

        while not self._stop_event.is_set():
            cycle_start = time.monotonic()
            summary = self._poll_once()
            with self._lock:
                self._cycles += 1
                cycle_num = self._cycles

            if summary.get("error"):
                print(
                    f"[error_server] cycle={cycle_num} ERROR: {summary['error']}",
                    file=sys.stderr, flush=True,
                )
            elif summary["new_lines"] > 0 or summary["new_findings"] > 0:
                print(
                    f"[error_server] cycle={cycle_num} "
                    f"new_lines={summary['new_lines']} "
                    f"new_findings={summary['new_findings']} "
                    f"p1={summary['p1_count']}",
                    flush=True,
                )

            elapsed = time.monotonic() - cycle_start
            remaining = self.interval - elapsed
            if remaining > 0 and not self._stop_event.is_set():
                self._stop_event.wait(timeout=remaining)

        print(
            f"[error_server] stopped after {self._cycles} cycle(s). "
            f"total_new={self._total_new} total_p1={self._total_p1}",
            flush=True,
        )

    def stop(self):
        """Signal the run loop to stop (thread-safe)."""
        self._stop_event.set()

    @property
    def stopped(self) -> bool:
        return self._stop_event.is_set()


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------
def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="error_server",
        description=(
            "Background log-monitoring server \u2014 king-error-compensation v2.2.0\n"
            "Polls a log file, detects errors (P1/P2/P3), writes ledger.jsonl,\n"
            "prints P1 alerts immediately.\n\n"
            "\u2014 KingDarkMN \U0001f9db"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--log", required=True, metavar="PATH",
                        help="Path to the log file to monitor (required).")
    parser.add_argument("--ledger", default=None, metavar="PATH",
                        help="Path for ledger.jsonl (default: beside the log file).")
    parser.add_argument("--interval", type=int, default=30, metavar="SECONDS",
                        help="Poll interval in seconds (default: 30, minimum: 1).")
    return parser


def main(argv=None) -> int:
    """CLI entry point for the error server.

    Parameters / \u0627\u0644\u0645\u0639\u0627\u0645\u0644\u0627\u062a:
        argv: list of args (None \u2192 sys.argv[1:]).

    Returns / \u0627\u0644\u0645\u062e\u0631\u062c\u0627\u062a:
        int: exit code (0 = clean stop).
    """
    if argv is None:
        argv = sys.argv[1:]
    parser = _build_parser()
    args = parser.parse_args(argv)
    server = ErrorServer(log_path=args.log, ledger_path=args.ledger, interval=args.interval)
    try:
        server.run()
    except KeyboardInterrupt:
        print("\n[error_server] KeyboardInterrupt \u2014 stopping.", flush=True)
        server.stop()
    return 0


if __name__ == "__main__":
    sys.exit(main())
