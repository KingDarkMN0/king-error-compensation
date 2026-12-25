"""notifier.py — P1 alert notifier for KEC (v2.4.0).
Original stdlib-only, no network. Attribution: KingDarkMN 🧛
Nothing installs or runs this automatically.
Usage: python3 notifier.py --priority P1 --message TEXT [--title T] [--log P] [--dry-run]
— KingDarkMN 🧛
"""
from __future__ import annotations
import argparse, datetime, json, os, shutil, subprocess, sys

SAFETY_BANNER = (
    "Safety note: stdlib-only, local-only notifier, no network, no secrets; "
    "nothing runs automatically. notify-send used only if present on PATH. "
    "— KingDarkMN \U0001f9db"
)
ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "2.4.0"
DEFAULT_LOG = "/tmp/kec-alerts.log"
_NOTIFY_PRIORITIES = {"P1"}

def _now_iso(): return datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
def _build_log_entry(priority, message, title, ts):
    return json.dumps({"ts":ts,"priority":priority,"title":title,"message":message,
                        "source":"notifier.py","attribution":ATTRIBUTION},ensure_ascii=False)
def _notify_send_available(): return shutil.which("notify-send") is not None
def _send_desktop_notification(title, message, urgency="normal"):
    if not _notify_send_available(): return False
    try:
        subprocess.run(["notify-send","--urgency",urgency,title,message],timeout=5,capture_output=True)
        return True
    except (OSError, subprocess.TimeoutExpired, FileNotFoundError): return False
def _write_log(log_path, line):
    with open(log_path,"a",encoding="utf-8") as fh: fh.write(line+"\n")
def _urgency_for_priority(p): return {"P1":"critical","P2":"normal","P3":"low"}.get(p,"normal")

def notify(priority, message, title=None, log_path=DEFAULT_LOG, dry_run=False):
    priority=priority.upper()
    if priority not in ("P1","P2","P3"): raise ValueError(f"Invalid priority: {priority!r}. Must be P1, P2, or P3.")
    if not message: raise ValueError("message must not be empty.")
    effective_title=title or f"KEC Alert [{priority}]"
    ts=_now_iso(); log_line=_build_log_entry(priority,message,effective_title,ts)
    if dry_run:
        print(f"[dry-run] Would write to {log_path}:\n  {log_line}")
        if priority in _NOTIFY_PRIORITIES: print(f"[dry-run] Would call notify-send: title={effective_title!r}")
        return {"log_written":False,"desktop_sent":False,"dry_run":True}
    _write_log(log_path,log_line)
    desktop_sent=False
    if priority in _NOTIFY_PRIORITIES:
        desktop_sent=_send_desktop_notification(effective_title,message,_urgency_for_priority(priority))
    return {"log_written":True,"desktop_sent":desktop_sent,"dry_run":False}

def _build_parser():
    p=argparse.ArgumentParser(description="KEC P1 notifier — KingDarkMN \U0001f9db",epilog=SAFETY_BANNER)
    p.add_argument("--priority",default="P1",choices=["P1","P2","P3"])
    p.add_argument("--message",required=True,metavar="TEXT")
    p.add_argument("--title",default=None,metavar="TEXT")
    p.add_argument("--log",default=DEFAULT_LOG,metavar="PATH")
    p.add_argument("--dry-run",dest="dry_run",action="store_true")
    return p

def main(argv=None):
    args=_build_parser().parse_args(argv)
    result=notify(priority=args.priority,message=args.message,title=args.title,log_path=args.log,dry_run=args.dry_run)
    if result["dry_run"]: status="dry-run mode — nothing written"
    else: status=f"log={'written' if result['log_written'] else 'FAILED'} | desktop={'sent' if result['desktop_sent'] else 'skipped'}"
    print(f"[notifier] priority={args.priority} | {status}\n[notifier] {SAFETY_BANNER}")
    return 0
if __name__=="__main__": sys.exit(main())
