"""test_notifier.py — 12 isolated tests for notifier.py (v2.4.0).
stdlib only. Attribution: KingDarkMN 🧛
"""
from __future__ import annotations
import json, os, sys, tempfile, unittest
from unittest.mock import patch
sys.path.insert(0, os.path.dirname(__file__))
import notifier

class TestBuildLogEntry(unittest.TestCase):
    def test_valid_json(self):
        obj=json.loads(notifier._build_log_entry("P1","DB crash","KEC Alert [P1]","2026-12-25T00:00:00Z"))
        self.assertEqual(obj["priority"],"P1"); self.assertEqual(obj["message"],"DB crash")
    def test_attribution(self): self.assertIn("KingDarkMN",notifier._build_log_entry("P2","x","KEC","2026-12-25T00:00:00Z"))
    def test_timestamp(self):
        ts="2026-12-25T10:30:00Z"
        self.assertEqual(json.loads(notifier._build_log_entry("P1","m","t",ts))["ts"],ts)

class TestWriteLog(unittest.TestCase):
    def test_creates_and_appends(self):
        with tempfile.TemporaryDirectory() as td:
            path=os.path.join(td,"a.log")
            notifier._write_log(path,"line1"); notifier._write_log(path,"line2")
            self.assertEqual(len(open(path).readlines()),2)
    def test_appends_newline(self):
        with tempfile.TemporaryDirectory() as td:
            path=os.path.join(td,"a.log"); notifier._write_log(path,"hello")
            self.assertTrue(open(path).read().endswith("\n"))

class TestNotifyDryRun(unittest.TestCase):
    def test_no_file(self):
        with tempfile.TemporaryDirectory() as td:
            path=os.path.join(td,"d.log")
            r=notifier.notify("P1","msg",log_path=path,dry_run=True)
            self.assertFalse(r["log_written"]); self.assertFalse(os.path.exists(path))
    def test_flag(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertTrue(notifier.notify("P1","m",log_path=os.path.join(td,"d.log"),dry_run=True)["dry_run"])

class TestNotifyReal(unittest.TestCase):
    def test_p1_writes(self):
        with tempfile.TemporaryDirectory() as td:
            path=os.path.join(td,"r.log")
            with patch("notifier._send_desktop_notification",return_value=False):
                r=notifier.notify("P1","critical!",log_path=path)
            self.assertTrue(r["log_written"]); self.assertTrue(os.path.exists(path))
    def test_p2_no_desktop(self):
        with tempfile.TemporaryDirectory() as td:
            path=os.path.join(td,"p2.log")
            r=notifier.notify("P2","rate limit",log_path=path)
            self.assertTrue(r["log_written"]); self.assertFalse(r["desktop_sent"])
    def test_p3_no_desktop(self):
        with tempfile.TemporaryDirectory() as td:
            path=os.path.join(td,"p3.log")
            self.assertFalse(notifier.notify("P3","minor",log_path=path)["desktop_sent"])
    def test_valid_json(self):
        with tempfile.TemporaryDirectory() as td:
            path=os.path.join(td,"j.log")
            with patch("notifier._send_desktop_notification",return_value=False):
                notifier.notify("P1","json test",log_path=path)
            obj=json.loads(open(path).readline())
            self.assertEqual(obj["priority"],"P1"); self.assertEqual(obj["message"],"json test")
    def test_p1_calls_desktop(self):
        with tempfile.TemporaryDirectory() as td:
            path=os.path.join(td,"d.log")
            with patch("notifier._send_desktop_notification",return_value=True) as m:
                r=notifier.notify("P1","critical!",log_path=path)
            m.assert_called_once(); self.assertTrue(r["desktop_sent"])

class TestValidation(unittest.TestCase):
    def test_invalid_priority(self):
        with self.assertRaises(ValueError): notifier.notify("P9","msg",log_path="/tmp/x.log")
    def test_empty_message(self):
        with self.assertRaises(ValueError): notifier.notify("P1","",log_path="/tmp/x.log")
    def test_default_title(self):
        with tempfile.TemporaryDirectory() as td:
            path=os.path.join(td,"t.log")
            with patch("notifier._send_desktop_notification",return_value=False):
                notifier.notify("P1","test",log_path=path)
            self.assertIn("P1",json.loads(open(path).readline())["title"])

class TestMainCLI(unittest.TestCase):
    def test_dry_run(self): self.assertEqual(notifier.main(["--priority","P1","--message","test","--dry-run"]),0)
    def test_real_write(self):
        with tempfile.TemporaryDirectory() as td:
            path=os.path.join(td,"cli.log")
            with patch("notifier._send_desktop_notification",return_value=False):
                self.assertEqual(notifier.main(["--priority","P2","--message","cli","--log",path]),0)

if __name__=="__main__": unittest.main()
