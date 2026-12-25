# test_multi_report.py — isolated tests, KingDarkMN 🧛
# Dummy data only. No network, writes only to temp directories.
# Run: python3 test_multi_report.py
from __future__ import annotations
import json, os, sys, tempfile
import multi_report as mr

passed = failed = 0

def check(name, condition):
    global passed, failed
    if condition: passed += 1
    else: failed += 1; print(f"FAIL  {name}")

def _make_registry(tmp, projects):
    reg_path = os.path.join(tmp, "registry.json")
    data = {"version":"2.3.0","projects":{
        name: {"name":name,"ledger":meta["ledger"],
               "added_at":"2026-12-25T00:00:00Z","updated_at":"2026-12-25T00:00:00Z"}
        for name, meta in projects.items()}}
    with open(reg_path,"w") as fh: json.dump(data, fh)
    return reg_path

def _make_ledger(tmp, name, entries):
    path = os.path.join(tmp, name)
    with open(path,"w") as fh:
        for e in entries: fh.write(json.dumps(e)+"\n")
    return path

# T01 empty registry
with tempfile.TemporaryDirectory() as tmp:
    reg = os.path.join(tmp,"empty.json")
    with open(reg,"w") as fh: json.dump({"projects":{}}, fh)
    data = mr.collect_data(registry_path=reg)
    check("T01 empty projects", data["projects"] == {})
    check("T01 totals zero", all(v==0 for v in data["totals"].values()))

# T02 aggregate P1/P2/P3
with tempfile.TemporaryDirectory() as tmp:
    la = _make_ledger(tmp,"a.jsonl",[{"priority":"P1"},{"priority":"P2"}])
    lb = _make_ledger(tmp,"b.jsonl",[{"priority":"P1"},{"priority":"P3"},{"priority":"P3"}])
    reg = _make_registry(tmp,{"alpha":{"ledger":la},"beta":{"ledger":lb}})
    data = mr.collect_data(registry_path=reg)
    check("T02 P1==2",data["totals"]["P1"]==2)
    check("T02 P2==1",data["totals"]["P2"]==1)
    check("T02 P3==2",data["totals"]["P3"]==2)
    check("T02 total==5",data["totals"]["total"]==5)

# T03 per-project counts
with tempfile.TemporaryDirectory() as tmp:
    la = _make_ledger(tmp,"a.jsonl",[{"priority":"P1"},{"priority":"P1"},{"priority":"P2"}])
    reg = _make_registry(tmp,{"myapp":{"ledger":la}})
    data = mr.collect_data(registry_path=reg)
    c = data["projects"]["myapp"]["counts"]
    check("T03 P1==2",c["P1"]==2); check("T03 total==3",c["total"]==3)

# T04 build_html
with tempfile.TemporaryDirectory() as tmp:
    la = _make_ledger(tmp,"a.jsonl",[{"priority":"P1","description":"crash"}])
    reg = _make_registry(tmp,{"htmltest":{"ledger":la}})
    data = mr.collect_data(registry_path=reg)
    h = mr.build_html(data)
    check("T04 is str", isinstance(h, str))
    check("T04 DOCTYPE", "<!DOCTYPE html>" in h)
    check("T04 project name", "htmltest" in h)

# T05 safety banner
with tempfile.TemporaryDirectory() as tmp:
    reg = _make_registry(tmp, {})
    h = mr.build_html(mr.collect_data(registry_path=reg))
    check("T05 safety note", "Safety note" in h)
    check("T05 KingDarkMN", "KingDarkMN" in h)

# T06 HTML escaping
with tempfile.TemporaryDirectory() as tmp:
    la = _make_ledger(tmp,"a.jsonl",[])
    reg = _make_registry(tmp,{"<evil>":{"ledger":la}})
    h = mr.build_html(mr.collect_data(registry_path=reg))
    check("T06 raw not in", "<evil>" not in h)
    check("T06 escaped in", "&lt;evil&gt;" in h)

# T07 no projects placeholder
with tempfile.TemporaryDirectory() as tmp:
    reg = _make_registry(tmp, {})
    h = mr.build_html(mr.collect_data(registry_path=reg))
    check("T07 placeholder", "No projects" in h)

# T08 missing ledger
with tempfile.TemporaryDirectory() as tmp:
    reg = _make_registry(tmp,{"ghost":{"ledger":"/nonexistent/l.jsonl"}})
    data = mr.collect_data(registry_path=reg)
    check("T08 ghost exists", "ghost" in data["projects"])
    check("T08 ghost total==0", data["projects"]["ghost"]["counts"]["total"]==0)

# T09 comparison table
with tempfile.TemporaryDirectory() as tmp:
    la = _make_ledger(tmp,"a.jsonl",[{"priority":"P2"}])
    reg = _make_registry(tmp,{"alpha":{"ledger":la}})
    table = mr._comparison_table(mr.collect_data(registry_path=reg))
    check("T09 thead", "<thead>" in table)
    check("T09 alpha", "alpha" in table)

# T10 entries section no entries
proj = {"entries":[],"counts":{"P1":0,"P2":0,"P3":0,"total":0}}
sec = mr._entries_section("e",proj)
check("T10 is str", isinstance(sec, str))
check("T10 no entries msg", "No entries" in sec)

# T11 entries section P1 badge
proj = {"entries":[{"priority":"P1","ts":"2026-12-25T00:00:00Z","category":"crash",
                    "description":"boom","fix":"restart","resolved":False}],
        "counts":{"P1":1,"P2":0,"P3":0,"total":1}}
sec = mr._entries_section("t",proj)
check("T11 P1 in sec", "P1" in sec)
check("T11 desc in sec", "boom" in sec)

# T12 _bar zero total
bar = mr._bar(0, 0, "#e74c3c")
check("T12 bar non-empty", isinstance(bar,str) and len(bar)>0)

# T13 _priority_badge colours
check("T13 P1 red", "#e74c3c" in mr._priority_badge("P1"))
check("T13 P3 green", "#27ae60" in mr._priority_badge("P3"))

# T14 generated_at
with tempfile.TemporaryDirectory() as tmp:
    reg = _make_registry(tmp, {})
    data = mr.collect_data(registry_path=reg)
    h = mr.build_html(data)
    check("T14 gen_at in data", "generated_at" in data)
    check("T14 timestamp in html", data["generated_at"][:10] in h)

# T15 main writes file
with tempfile.TemporaryDirectory() as tmp:
    reg = _make_registry(tmp, {})
    out = os.path.join(tmp,"out.html")
    rc = mr.main(["--output",out,"--registry",reg])
    check("T15 rc==0", rc==0)
    check("T15 file created", os.path.exists(out))
    check("T15 is html", "<!DOCTYPE html>" in open(out,encoding="utf-8").read())

# T16 banner and version
check("T16 banner KingDarkMN", "KingDarkMN" in mr.SAFETY_BANNER)
check("T16 VERSION==2.3.0", mr.VERSION == "2.3.0")

total = passed + failed
print(f"\n{'='*50}")
print(f"test_multi_report.py \u2014 {passed}/{total} passed")
sys.exit(0 if not failed else 1)
