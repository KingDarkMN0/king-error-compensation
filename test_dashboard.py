"""test_dashboard.py — 12 isolated tests for dashboard.py (v2.4.0).
stdlib only. Attribution: KingDarkMN 🧛
"""
from __future__ import annotations
import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(__file__))
import dashboard

def _make_ledger(entries, *, tmp_dir):
    path = os.path.join(tmp_dir, "ledger.jsonl")
    with open(path, "w", encoding="utf-8") as fh:
        for e in entries: fh.write(json.dumps(e) + "\n")
    return path

P1 = {"ts":"2026-12-01T10:00:00Z","priority":"P1","category":"db-error",
      "description":"DB corruption detected.","fingerprint":"aabbccdd","resolved":False}
P2 = {"ts":"2026-12-01T11:00:00Z","priority":"P2","category":"rate-limit",
      "description":"HTTP 429 from provider.","fingerprint":"11223344","resolved":False}
P3R = {"ts":"2026-12-01T12:00:00Z","priority":"P3","category":"deprecation",
       "description":"Deprecated API endpoint.","fingerprint":"55667788","resolved":True}

class TestLoadEntries(unittest.TestCase):
    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td,"e.jsonl"); open(path,"w").close()
            self.assertEqual(dashboard._load_entries(path),[])
    def test_missing_file(self): self.assertEqual(dashboard._load_entries("/tmp/no_kec.jsonl"),[])
    def test_loads_valid(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P1,P2],tmp_dir=td)
            self.assertEqual(len(dashboard._load_entries(path)),2)
    def test_tolerates_malformed(self):
        with tempfile.TemporaryDirectory() as td:
            path=os.path.join(td,"bad.jsonl")
            with open(path,"w") as fh: fh.write("not json\n"); fh.write(json.dumps(P1)+"\n")
            self.assertEqual(len(dashboard._load_entries(path)),1)
    def test_tolerates_blank_lines(self):
        with tempfile.TemporaryDirectory() as td:
            path=os.path.join(td,"blank.jsonl")
            with open(path,"w") as fh: fh.write("\n"); fh.write(json.dumps(P2)+"\n"); fh.write("   \n")
            self.assertEqual(len(dashboard._load_entries(path)),1)

class TestParseTs(unittest.TestCase):
    def test_z_suffix(self): dt=dashboard._parse_ts("2026-12-01T10:00:00Z"); self.assertIsNotNone(dt); self.assertEqual(dt.year,2026)
    def test_no_suffix(self): self.assertIsNotNone(dashboard._parse_ts("2026-12-01T10:00:00"))
    def test_garbage(self): self.assertIsNone(dashboard._parse_ts("not-a-date"))
    def test_empty(self): self.assertIsNone(dashboard._parse_ts(""))

class TestComputeStats(unittest.TestCase):
    def test_priority_counts(self):
        s=dashboard._compute_stats([P1,P2,P3R])
        self.assertEqual(s["counts"]["P1"],1); self.assertEqual(s["counts"]["total"],3)
    def test_resolution_counts(self):
        s=dashboard._compute_stats([P1,P2,P3R])
        self.assertEqual(s["counts"]["resolved"],1); self.assertEqual(s["counts"]["unresolved"],2)
    def test_last5_excludes_resolved(self): self.assertEqual(len(dashboard._compute_stats([P1,P2,P3R])["last5"]),2)
    def test_last5_max_five(self):
        entries=[{"ts":f"2026-12-01T0{i}:00:00Z","priority":"P3","category":"t","description":f"e{i}","fingerprint":f"0000000{i}","resolved":False} for i in range(7)]
        self.assertLessEqual(len(dashboard._compute_stats(entries)["last5"]),5)
    def test_empty_entries(self): s=dashboard._compute_stats([]); self.assertEqual(s["counts"]["total"],0)
    def test_res_rate_100(self): self.assertAlmostEqual(dashboard._compute_stats([dict(P3R)])["res_rate"],100.0)

class TestRender(unittest.TestCase):
    def test_contains_p1_p2_p3(self):
        o=dashboard.render(dashboard._compute_stats([P1,P2,P3R]),"t.jsonl",uc=False)
        for p in ("P1","P2","P3"): self.assertIn(p,o)
    def test_no_unresolved_message(self): self.assertIn("No unresolved",dashboard.render(dashboard._compute_stats([P3R]),"t.jsonl",uc=False))
    def test_contains_attribution(self): self.assertIn("KingDarkMN",dashboard.render(dashboard._compute_stats([]),"t.jsonl",uc=False))
    def test_contains_safety_banner(self): self.assertIn("Safety note",dashboard.render(dashboard._compute_stats([]),"t.jsonl",uc=False))
    def test_colour_enabled(self): self.assertIn("\033[",dashboard.render(dashboard._compute_stats([P1]),"t.jsonl",uc=True))

class TestMainOnce(unittest.TestCase):
    def test_once_exit_zero(self):
        with tempfile.TemporaryDirectory() as td:
            path=_make_ledger([P1,P2],tmp_dir=td)
            self.assertEqual(dashboard.main(["--ledger",path,"--once","--no-color"]),0)
    def test_missing_ledger_exit_zero(self): self.assertEqual(dashboard.main(["--ledger","/tmp/no_kec.jsonl","--once","--no-color"]),0)

if __name__=="__main__": unittest.main()
