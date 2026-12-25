"""test_auto_resolve.py — 13 isolated tests for auto_resolve.py (v2.4.0).
stdlib only. Attribution: KingDarkMN 🧛
"""
from __future__ import annotations
import datetime, json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(__file__))
import auto_resolve

def _past_ts(d): return (datetime.datetime.utcnow()-datetime.timedelta(days=d)).strftime("%Y-%m-%dT%H:%M:%SZ")
def _make_ledger(entries,*,tmp_dir):
    path=os.path.join(tmp_dir,"ledger.jsonl")
    with open(path,"w",encoding="utf-8") as fh:
        for e in entries: fh.write(json.dumps(e)+"\n")
    return path
def _read(path):
    r=[]
    with open(path,encoding="utf-8") as fh:
        for line in fh:
            line=line.strip()
            if line:
                try: r.append(json.loads(line))
                except: pass
    return r

P1_OLD={"ts":_past_ts(10),"priority":"P1","category":"db","description":"Critical.","fingerprint":"aabbccdd","resolved":False}
P2_OLD={"ts":_past_ts(10),"priority":"P2","category":"rate-limit","description":"HTTP 429.","fingerprint":"11223344","resolved":False}
P3_OLD={"ts":_past_ts(10),"priority":"P3","category":"deprecation","description":"Deprecated.","fingerprint":"55667788","resolved":False}
P2_REC={"ts":_past_ts(1),"priority":"P2","category":"rate-limit","description":"Recent 429.","fingerprint":"99aabbcc","resolved":False}
P2_RES={"ts":_past_ts(10),"priority":"P2","category":"timeout","description":"Resolved.","fingerprint":"ddeeff00","resolved":True}

class TestIsEligible(unittest.TestCase):
    def _c(self): return datetime.datetime.utcnow()-datetime.timedelta(days=7)
    def test_p1_never(self): self.assertFalse(auto_resolve._is_eligible(P1_OLD,self._c()))
    def test_p2_old(self): self.assertTrue(auto_resolve._is_eligible(P2_OLD,self._c()))
    def test_p3_old(self): self.assertTrue(auto_resolve._is_eligible(P3_OLD,self._c()))
    def test_p2_recent(self): self.assertFalse(auto_resolve._is_eligible(P2_REC,self._c()))
    def test_already_resolved(self): self.assertFalse(auto_resolve._is_eligible(P2_RES,self._c()))
    def test_missing_ts(self): self.assertFalse(auto_resolve._is_eligible(dict(P2_OLD,ts=""),self._c()))

class TestDryRun(unittest.TestCase):
    def test_no_modification(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P2_OLD,P3_OLD],tmp_dir=td); mtime=os.path.getmtime(path)
            r=auto_resolve.auto_resolve(path,days=7,dry_run=True)
            self.assertEqual(os.path.getmtime(path),mtime); self.assertTrue(r["dry_run"]); self.assertEqual(r["resolved_count"],0)
    def test_eligible_count(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P2_OLD,P3_OLD,P1_OLD],tmp_dir=td)
            self.assertEqual(auto_resolve.auto_resolve(path,days=7,dry_run=True)["eligible"],2)
    def test_p1_not_eligible(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P1_OLD],tmp_dir=td)
            self.assertEqual(auto_resolve.auto_resolve(path,days=7,dry_run=True)["eligible"],0)

class TestApply(unittest.TestCase):
    def test_applies_resolved(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P2_OLD,P3_OLD],tmp_dir=td)
            r=auto_resolve.auto_resolve(path,days=7,dry_run=False)
            self.assertEqual(r["resolved_count"],2)
            for e in _read(path): self.assertTrue(e["resolved"])
    def test_p1_not_modified(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P1_OLD,P2_OLD],tmp_dir=td)
            auto_resolve.auto_resolve(path,days=7,dry_run=False)
            p1=next(e for e in _read(path) if e["priority"]=="P1")
            self.assertFalse(p1["resolved"])
    def test_recent_not_modified(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P2_REC],tmp_dir=td)
            auto_resolve.auto_resolve(path,days=7,dry_run=False)
            self.assertFalse(_read(path)[0]["resolved"])
    def test_attribution_added(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P3_OLD],tmp_dir=td)
            auto_resolve.auto_resolve(path,days=7,dry_run=False)
            self.assertIn("KingDarkMN",_read(path)[0].get("auto_resolved_by",""))
    def test_total_count(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P1_OLD,P2_OLD,P3_OLD,P2_RES],tmp_dir=td)
            self.assertEqual(auto_resolve.auto_resolve(path,days=7,dry_run=True)["total"],4)
    def test_zero_days(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P2_REC,P3_OLD],tmp_dir=td)
            self.assertEqual(auto_resolve.auto_resolve(path,days=0,dry_run=True)["eligible"],2)

class TestMainCLI(unittest.TestCase):
    def test_missing_ledger(self): self.assertEqual(auto_resolve.main(["--ledger","/tmp/no_kec_ledger.jsonl"]),1)
    def test_dry_run(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P2_OLD],tmp_dir=td)
            self.assertEqual(auto_resolve.main(["--ledger",path,"--dry-run"]),0)
    def test_apply(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P3_OLD],tmp_dir=td)
            self.assertEqual(auto_resolve.main(["--ledger",path,"--days","7"]),0)

if __name__=="__main__": unittest.main()
