"""dashboard.py — live terminal status dashboard for error-ledger.jsonl (v2.4.0).
Original stdlib-only, no network, no writes.
Attribution: KingDarkMN 🧛 — required when reusing.
Nothing installs or runs this automatically.
Usage: python3 dashboard.py [--ledger PATH] [--refresh N] [--once] [--no-color]
— KingDarkMN 🧛
"""
from __future__ import annotations
import argparse, datetime, json, os, sys, time

SAFETY_BANNER = (
    "Safety note: stdlib-only, read-only dashboard, no network, no writes; "
    "nothing runs automatically. Human review required for P1 decisions. "
    "— KingDarkMN \U0001f9db"
)
ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "2.4.0"

_RESET="\033[0m";_BOLD="\033[1m";_DIM="\033[2m"
_RED="\033[91m";_YELLOW="\033[93m";_GREEN="\033[92m";_CYAN="\033[96m";_WHITE="\033[97m"
_PRIORITY_COLOUR={"P1":_RED,"P2":_YELLOW,"P3":_GREEN};_CLEAR="\033[2J\033[H"

def _c(text, code, uc=True): return f"{code}{text}{_RESET}" if uc else text
def _supports_colour():
    if os.environ.get("NO_COLOR"): return False
    return hasattr(sys.stdout,"isatty") and sys.stdout.isatty()
def _load_entries(p):
    if not os.path.exists(p): return []
    result=[]
    with open(p,encoding="utf-8") as fh:
        for line in fh:
            line=line.strip()
            if not line: continue
            try:
                o=json.loads(line)
                if isinstance(o,dict): result.append(o)
            except json.JSONDecodeError: pass
    return result
def _parse_ts(s):
    if not s: return None
    for f in ("%Y-%m-%dT%H:%M:%SZ","%Y-%m-%dT%H:%M:%S",
              "%Y-%m-%dT%H:%M:%S.%fZ","%Y-%m-%dT%H:%M:%S.%f"):
        try: return datetime.datetime.strptime(s,f)
        except ValueError: pass
    return None
def _compute_stats(entries):
    counts={"P1":0,"P2":0,"P3":0,"total":0,"resolved":0,"unresolved":0}
    for e in entries:
        p=e.get("priority","P3"); counts[p]=counts.get(p,0)+1; counts["total"]+=1
        if e.get("resolved"): counts["resolved"]+=1
        else: counts["unresolved"]+=1
    now=datetime.datetime.utcnow(); h1=now-datetime.timedelta(hours=1)
    rh=sum(1 for e in entries if (_parse_ts(e.get("ts","")) or datetime.datetime.min)>=h1)
    t=counts["total"]; rr=(counts["resolved"]/t*100) if t else 0.0
    ts=[(_parse_ts(e.get("ts","")) or datetime.datetime.min,e) for e in entries]
    ts.sort(key=lambda x:x[0],reverse=True)
    l5=[e for _,e in ts if not e.get("resolved")][:5]
    return {"counts":counts,"rate_hour":rh,"res_rate":rr,"last5":l5,
            "as_of":now.strftime("%Y-%m-%d %H:%M:%S UTC")}
def _bar(v,t,w=20,uc=True):
    f=0 if t==0 else max(0,min(w,int(v/t*w)))
    return _c("\u2588"*f+"\u2591"*(w-f),_CYAN,uc)
def render(stats,ledger_path,uc=True):
    c=stats["counts"]; l5=stats["last5"]; rh=stats["rate_hour"]
    rr=stats["res_rate"]; ao=stats["as_of"]; tot=c["total"]; W=60
    sep=_c("\u2500"*W,_DIM,uc)
    _brand="KingDarkMN \U0001f9db"
    lines=[sep,_c(f"{'KEC Dashboard':^{W}}",_BOLD+_WHITE,uc),
           _c(f"{_brand:^{W}}",_DIM,uc),sep,
           _c(f" Ledger : {ledger_path}",_DIM,uc),_c(f" As of  : {ao}",_DIM,uc),sep,
           _c(" PRIORITY COUNTS",_BOLD,uc)]
    for p,pc,lbl in [("P1",_RED,"P1 (Critical)"),("P2",_YELLOW,"P2 (Moderate)"),("P3",_GREEN,"P3 (Minor)   ")]:
        lines.append(f"  {_c(lbl,pc,uc)} : {_c(str(c[p]).rjust(5),pc,uc)}  "+_bar(c[p],tot,uc=uc))
    lines+=[f"  {'Total':<14}  {tot:>5}",sep,_c(" RESOLUTION STATUS",_BOLD,uc),
            f"  {_c('Resolved  ',_GREEN,uc)} : {c['resolved']:>5}  ({rr:5.1f}%)",
            f"  {_c('Unresolved',_RED,uc)}: {c['unresolved']:>5}",sep,
            _c(" ERROR RATE / HOUR",_BOLD,uc)]
    rc2=_RED if rh>=10 else (_YELLOW if rh>=3 else _GREEN)
    lines+=[f"  {_c(str(rh),rc2,uc)} new entries in the last 60 minutes",sep,
            _c(" LAST 5 UNRESOLVED ERRORS",_BOLD,uc)]
    if not l5: lines.append(_c("  \u2713 No unresolved errors",_GREEN,uc))
    else:
        for i,e in enumerate(l5,1):
            p=e.get("priority","?"); ts2=e.get("ts","unknown")[:19]; cat=e.get("category","?")
            desc=e.get("description",""); pc=_PRIORITY_COLOUR.get(p,"")
            lines.append(f"  {i}. {_c(f'[{p}]',pc,uc)} {_c(ts2,_DIM,uc)} {cat}")
            lines.append(f"     {_c((desc[:40]+'...') if len(desc)>40 else desc,_DIM,uc)}")
    lines+=[sep,_c(f" {SAFETY_BANNER}",_DIM,uc),sep,""]
    return "\n".join(lines)
def _run(lp,refresh,once,uc):
    while True:
        frame=render(_compute_stats(_load_entries(lp)),lp,uc=uc)
        if not once: sys.stdout.write(_CLEAR); sys.stdout.flush()
        sys.stdout.write(frame); sys.stdout.flush()
        if once: break
        try: time.sleep(refresh)
        except KeyboardInterrupt: print("\nStopped. — KingDarkMN \U0001f9db"); break
def _build_parser():
    p=argparse.ArgumentParser(description="KEC dashboard — KingDarkMN \U0001f9db",epilog=SAFETY_BANNER)
    p.add_argument("--ledger",default="ledger.jsonl",metavar="PATH")
    p.add_argument("--refresh",type=int,default=5,metavar="N")
    p.add_argument("--once",action="store_true")
    p.add_argument("--no-color",dest="no_color",action="store_true")
    return p
def main(argv=None):
    args=_build_parser().parse_args(argv)
    if args.refresh<1: _build_parser().error("--refresh must be >= 1")
    try: _run(args.ledger,args.refresh,args.once,not args.no_color and _supports_colour())
    except KeyboardInterrupt: pass
    return 0
if __name__=="__main__": sys.exit(main())
