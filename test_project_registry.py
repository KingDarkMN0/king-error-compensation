# test_project_registry.py — isolated tests, KingDarkMN 🧛
# Dummy data only. No network, no writes outside temp directories.
# Run: python3 test_project_registry.py
from __future__ import annotations
import json, os, sys, tempfile
import project_registry as pr

passed = failed = 0

def check(name, condition):
    global passed, failed
    if condition: passed += 1
    else: failed += 1; print(f"FAIL  {name}")

def _tmp_reg(tmp): return os.path.join(tmp, "registry.json")
def _tmp_ledger(tmp, name="ledger.jsonl", entries=None):
    path = os.path.join(tmp, name)
    if entries is not None:
        with open(path, "w", encoding="utf-8") as fh:
            for e in entries: fh.write(json.dumps(e) + "\n")
    return path

# T01 add
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp); l = _tmp_ledger(tmp)
    res = pr.cmd_add("myapp", l, registry_override=r)
    check("T01 add status=added", res.get("status") == "added")
    check("T01 add name stored", res["project"]["name"] == "myapp")

# T02 list sorted
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp); l = _tmp_ledger(tmp)
    pr.cmd_add("alpha", l, registry_override=r)
    pr.cmd_add("beta", l, registry_override=r)
    names = [p["name"] for p in pr.cmd_list(registry_override=r)]
    check("T02 list both", "alpha" in names and "beta" in names)
    check("T02 list sorted", names == sorted(names))

# T03 update existing
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp); l1 = _tmp_ledger(tmp, "l1.jsonl"); l2 = _tmp_ledger(tmp, "l2.jsonl")
    pr.cmd_add("myapp", l1, registry_override=r)
    res = pr.cmd_add("myapp", l2, registry_override=r)
    check("T03 re-add=updated", res.get("status") == "updated")
    check("T03 only 1 entry", len(pr.cmd_list(registry_override=r)) == 1)

# T04 remove
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp); l = _tmp_ledger(tmp)
    pr.cmd_add("del", l, registry_override=r)
    res = pr.cmd_remove("del", registry_override=r)
    check("T04 remove=removed", res["status"] == "removed")
    check("T04 list empty", len(pr.cmd_list(registry_override=r)) == 0)

# T05 remove missing
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp)
    check("T05 not_found", pr.cmd_remove("ghost", registry_override=r)["status"] == "not_found")

# T06 empty name
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp); l = _tmp_ledger(tmp)
    try: pr.cmd_add("", l, registry_override=r); check("T06 empty name", False)
    except ValueError: check("T06 empty name", True)

# T07 long name
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp); l = _tmp_ledger(tmp)
    try: pr.cmd_add("x"*200, l, registry_override=r); check("T07 long name", False)
    except ValueError: check("T07 long name", True)

# T08 empty ledger
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp)
    try: pr.cmd_add("myapp", "", registry_override=r); check("T08 empty ledger", False)
    except ValueError: check("T08 empty ledger", True)

# T09 audit empty
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp)
    res = pr.cmd_audit(registry_override=r)
    check("T09 audit is dict", isinstance(res, dict))
    check("T09 all zero", all(v == 0 for v in res["totals"].values()))

# T10 audit counts
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp)
    entries = [{"priority":"P1","resolved":False},{"priority":"P1","resolved":False},
               {"priority":"P2","resolved":True},{"priority":"P3","resolved":True}]
    l = _tmp_ledger(tmp, entries=entries)
    pr.cmd_add("proj", l, registry_override=r)
    c = pr.cmd_audit(registry_override=r)["projects"]["proj"]["counts"]
    check("T10 P1==2", c["P1"] == 2)
    check("T10 P2==1", c["P2"] == 1)
    check("T10 P3==1", c["P3"] == 1)
    check("T10 total==4", c["total"] == 4)

# T11 unresolved
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp)
    entries = [{"priority":"P1","resolved":False},{"priority":"P2","resolved":False},{"priority":"P3","resolved":True}]
    l = _tmp_ledger(tmp, entries=entries)
    pr.cmd_add("p", l, registry_override=r)
    check("T11 unresolved==2", pr.cmd_audit(registry_override=r)["projects"]["p"]["unresolved"] == 2)

# T12 missing ledger error
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp)
    pr.cmd_add("ghost", "/nonexistent/ledger.jsonl", registry_override=r)
    check("T12 error key", "error" in pr.cmd_audit(registry_override=r)["projects"]["ghost"])

# T13 multi-project totals
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp)
    la = _tmp_ledger(tmp, "a.jsonl", entries=[{"priority":"P1"},{"priority":"P2"}])
    lb = _tmp_ledger(tmp, "b.jsonl", entries=[{"priority":"P1"},{"priority":"P3"}])
    pr.cmd_add("a", la, registry_override=r); pr.cmd_add("b", lb, registry_override=r)
    t = pr.cmd_audit(registry_override=r)["totals"]
    check("T13 P1==2", t["P1"] == 2); check("T13 total==4", t["total"] == 4)

# T14 corrupt registry
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp)
    os.makedirs(os.path.dirname(r), exist_ok=True)
    open(r, "w").write("{{not valid")
    check("T14 corrupt->empty", pr.cmd_list(registry_override=r) == [])

# T15 malformed ledger lines
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp); lp = os.path.join(tmp, "l.jsonl")
    with open(lp, "w") as fh:
        fh.write('{"priority":"P1","resolved":false}\nnot json\n{"priority":"P2"}\n')
    pr.cmd_add("t", lp, registry_override=r)
    check("T15 tolerate bad lines",
          pr.cmd_audit(registry_override=r)["projects"]["t"]["counts"]["total"] == 2)

# T16 persistence
with tempfile.TemporaryDirectory() as tmp:
    r = _tmp_reg(tmp); l = _tmp_ledger(tmp)
    pr.cmd_add("persist", l, registry_override=r)
    data = pr._load_registry(pr._registry_path(r))
    check("T16 persisted", "persist" in data["projects"])

# T17 banner
check("T17 banner KingDarkMN", "KingDarkMN" in pr.SAFETY_BANNER)
check("T17 attribution github", "github.com" in pr.ATTRIBUTION)

# T18 VERSION
check("T18 VERSION==2.3.0", pr.VERSION == "2.3.0")

total = passed + failed
print(f"\n{'='*50}")
print(f"test_project_registry.py \u2014 {passed}/{total} passed")
sys.exit(0 if not failed else 1)
