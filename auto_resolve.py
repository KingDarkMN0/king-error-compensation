"""auto_resolve.py — auto-mark stale P2/P3 errors as resolved (v2.4.0).
Original stdlib-only, no network. Attribution: KingDarkMN 🧛
Nothing installs or runs this automatically.
P1 entries are NEVER auto-resolved; they always require human review.
Usage: python3 auto_resolve.py --ledger PATH [--days 7] [--dry-run]
— KingDarkMN 🧛
"""
from __future__ import annotations
import argparse, copy, datetime, json, os, sys

SAFETY_BANNER = (
    "Safety note: stdlib-only, no network; P1 entries are NEVER auto-resolved; "
    "use --dry-run first; nothing runs automatically. — KingDarkMN \U0001f9db"
)
ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "2.4.0"

def _now_utc(): return datetime.datetime.utcnow()
def _parse_ts(s):
    if not s: return None
    for f in ("%Y-%m-%dT%H:%M:%SZ","%Y-%m-%dT%H:%M:%S","%Y-%m-%dT%H:%M:%S.%fZ","%Y-%m-%dT%H:%M:%S.%f"):
        try: return datetime.datetime.strptime(s,f)
        except ValueError: pass
    return None
def _load_ledger(path):
    rows=[]
    if not os.path.exists(path): return rows
    with open(path,encoding="utf-8") as fh:
        for line in fh:
            s=line.rstrip("\n")
            if not s.strip(): rows.append(("",None)); continue
            try:
                o=json.loads(s); rows.append((s,o if isinstance(o,dict) else None))
            except json.JSONDecodeError: rows.append((s,None))
    return rows
def _write_ledger(path,rows):
    tmp=path+".tmp"
    with open(tmp,"w",encoding="utf-8") as fh:
        for _,o in rows: fh.write("\n" if o is None else json.dumps(o,ensure_ascii=False)+"\n")
    os.replace(tmp,path)
def _is_eligible(entry,cutoff):
    if entry.get("priority")=="P1": return False
    if entry.get("priority") not in ("P2","P3"): return False
    if entry.get("resolved"): return False
    dt=_parse_ts(entry.get("ts",""))
    return dt is not None and dt<cutoff

def auto_resolve(ledger_path,days=7,dry_run=True):
    if days<0: raise ValueError("--days must be >= 0")
    cutoff=_now_utc()-datetime.timedelta(days=days)
    rows=_load_ledger(ledger_path)
    ei=[i for i,(_,o) in enumerate(rows) if o is not None and _is_eligible(o,cutoff)]
    ee=[rows[i][1] for i in ei]
    total=sum(1 for _,o in rows if isinstance(o,dict))
    result={"total":total,"eligible":len(ei),"resolved_count":0,"dry_run":dry_run,"entries":ee}
    if dry_run or not ei: return result
    rts=_now_utc().strftime("%Y-%m-%dT%H:%M:%SZ"); new_rows=list(rows)
    for idx in ei:
        raw,o=rows[idx]; u=copy.deepcopy(o)
        u["resolved"]=True; u["auto_resolved_ts"]=rts
        u["auto_resolved_by"]=f"auto_resolve.py v{VERSION} — KingDarkMN 🧛"
        new_rows[idx]=(raw,u)
    _write_ledger(ledger_path,new_rows); result["resolved_count"]=len(ei)
    return result

def _build_parser():
    p=argparse.ArgumentParser(description="KEC auto-resolver — KingDarkMN \U0001f9db",epilog=SAFETY_BANNER)
    p.add_argument("--ledger",required=True,metavar="PATH")
    p.add_argument("--days",type=int,default=7,metavar="N")
    p.add_argument("--dry-run",dest="dry_run",action="store_true")
    return p
def _print_result(r):
    mode="DRY-RUN" if r["dry_run"] else "APPLIED"
    print(f"[auto_resolve] mode={mode} | total={r['total']} | eligible={r['eligible']} | resolved={r['resolved_count']}")
    for e in r["entries"]:
        print(f"  → [{e.get('priority','?')}] {e.get('ts','unknown')[:19]} {e.get('category','?')}: {e.get('description','')[:60]}")
    if r["dry_run"] and r["eligible"]>0: print("[auto_resolve] Re-run without --dry-run to apply.")
    elif r["resolved_count"]>0: print(f"[auto_resolve] {r['resolved_count']} entr(ies) marked resolved.")
    elif r["eligible"]==0: print("[auto_resolve] No eligible entries found.")
    print(f"[auto_resolve] {SAFETY_BANNER}")
def main(argv=None):
    args=_build_parser().parse_args(argv)
    if args.days<0: _build_parser().error("--days must be >= 0")
    if not os.path.exists(args.ledger):
        print(f"[auto_resolve] ERROR: ledger not found: {args.ledger}",file=sys.stderr); return 1
    _print_result(auto_resolve(args.ledger,days=args.days,dry_run=args.dry_run)); return 0
if __name__=="__main__": sys.exit(main())
