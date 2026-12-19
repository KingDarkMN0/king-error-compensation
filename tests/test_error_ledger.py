# Tests — المطوّر والمنشئ: KingDarkMN 🧛
# Runs with stdlib unittest (no pytest needed); pytest also discovers it.
#   python3 -m unittest discover -s tests -v
import contextlib, io, os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import error_ledger as el

BASE = dict(date="2026-12-19", error="e", impact="i", compensation="c",
            fix="f", verification="v", prevention="p")


class LedgerCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.p = os.path.join(self._tmp.name, "ledger.md")

    def tearDown(self):
        self._tmp.cleanup()

    def add(self, **kw):
        return el.add(self.p, dict(BASE, **kw))

    def read(self):
        with open(self.p, encoding="utf-8") as f:
            return f.read()


class TestAddCheck(LedgerCase):
    def test_add_and_check(self):
        self.add()
        rows, problems = el.check(self.p)
        self.assertEqual(len(rows), 1)
        self.assertEqual(problems, [])

    def test_header_fingerprint_and_numbering(self):
        self.add(error="a"); self.add(error="b")
        text = self.read()
        self.assertIn("KingDarkMN 🧛", text)
        self.assertIn("| 001 |", text); self.assertIn("| 002 |", text)

    def test_numbering_continues_from_existing_max(self):
        with open(self.p, "w", encoding="utf-8") as f:
            f.write(el.HEADER + "| 007 | 2026-12-19 | a | b | c | d | e | f |\n")
        self.assertIn("| 008 |", self.add())

    def test_headerless_existing_file_gets_header_and_keeps_notes(self):
        with open(self.p, "w", encoding="utf-8") as f:
            f.write("old notes no header")  # also: no trailing newline
        self.add()
        text = self.read()
        self.assertIn("KingDarkMN 🧛", text)
        self.assertIn("old notes no header", text)
        rows, problems = el.check(self.p)
        self.assertEqual((len(rows), problems), (1, []))

    def test_no_trailing_newline_existing_ledger(self):
        self.add()
        text = self.read().rstrip("\n")
        with open(self.p, "w", encoding="utf-8") as f:
            f.write(text)
        self.add(error="second")
        rows, problems = el.check(self.p)
        self.assertEqual((len(rows), problems), (2, []))

    def test_pipe_and_newline_sanitised(self):
        row = self.add(error="a|b\nc  d")
        self.assertIn("a/b c d", row)
        self.assertEqual(len(row.strip().split("|")), 10)

    def test_empty_and_whitespace_fields_refused(self):
        for bad in ("", "   ", "\n\t"):
            with self.subTest(bad=repr(bad)), self.assertRaises(ValueError):
                self.add(error=bad)

    def test_missing_field_refused(self):
        fields = dict(BASE); del fields["fix"]
        with self.assertRaises(ValueError):
            el.add(self.p, fields)

    def test_bad_dates_refused(self):
        for bad in ("not-a-date", "19-12-2026", "2026-13-40", "2026-02-30"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.add(date=bad)


class TestSecretRefusal(LedgerCase):
    BAD = ("ghp_" + "x" * 30, "github_pat_" + "x" * 20, "sk-" + "x" * 24,
           "sk-ant-" + "x" * 24, "sk_live_" + "x" * 24, "rk_test_" + "x" * 24,
           "AKIA" + "X" * 16, "xoxb-123", "hf_" + "x" * 25,
           "nvapi-" + "x" * 20, "AIza" + "x" * 24, "ya29." + "x" * 20,
           "-----BEGIN RSA PRIVATE KEY-----", "Bearer " + "x" * 24,
           "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxIn0.signaturepart",
           "123456:" + "x" * 35, "password=hunter2", "api_key: abc123",
           "كلمة المرور: سرية", "someone@example.com",
           "https://user:pass1234@example.com/path",
           "4111 1111 1111 1111", "SA" + "1" * 22,
           "+9665" + "1" * 8, "05" + "1" * 8, "010" + "1" * 8)

    def test_secret_and_personal_patterns_refused(self):
        for bad in self.BAD:
            with self.subTest(bad=bad[:24]), self.assertRaises(ValueError):
                self.add(error=bad)
        self.assertFalse(os.path.exists(self.p))  # nothing was recorded

    def test_ordinary_numbers_and_text_accepted(self):
        row = self.add(impact="ضاع 3377295 مؤشر و44 وكيلًا في 2026",
                       error="خطأ عادي بلا أسرار")
        self.assertIn("3377295", row)


class TestCheckProblems(LedgerCase):
    def write(self, text):
        with open(self.p, "w", encoding="utf-8") as f:
            f.write(text)

    def test_malformed_row_flagged(self):
        self.write(el.HEADER + "| 001 | 2026-12-19 | missing columns\n")
        rows, problems = el.check(self.p)
        self.assertEqual(len(rows), 0)
        self.assertTrue(any("malformed" in p for p in problems))

    def test_duplicate_number_flagged(self):
        row = "| 001 | 2026-12-19 | a | b | c | d | e | f |\n"
        self.write(el.HEADER + row + row)
        _, problems = el.check(self.p)
        self.assertTrue(any("duplicate" in p for p in problems))

    def test_bad_date_row_flagged(self):
        self.write(el.HEADER + "| 001 | 2026-13-40 | a | b | c | d | e | f |\n")
        rows, problems = el.check(self.p)
        self.assertEqual(len(rows), 0)
        self.assertTrue(any("bad date" in p for p in problems))

    def test_missing_header_flagged(self):
        self.write("| 001 | 2026-12-19 | a | b | c | d | e | f |\n")
        _, problems = el.check(self.p)
        self.assertTrue(any("header" in p for p in problems))

    def test_secret_present_flagged(self):
        self.write(el.HEADER + "leaked ghp_" + "x" * 30 + "\n")
        _, problems = el.check(self.p)
        self.assertTrue(any("secret" in p for p in problems))


class TestCli(LedgerCase):
    def run_main(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = el.main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_cli_add_then_check(self):
        argv = ["add", self.p] + [x for k, v in BASE.items() for x in ("--" + k, v)]
        code, out, _ = self.run_main(argv)
        self.assertEqual(code, 0); self.assertIn("| 001 |", out)
        code, out, _ = self.run_main(["check", self.p])
        self.assertEqual(code, 0); self.assertIn("rows=1 problems=0", out)

    def test_cli_check_problems_exit_1(self):
        with open(self.p, "w", encoding="utf-8") as f:
            f.write("no header\n")
        code, out, _ = self.run_main(["check", self.p])
        self.assertEqual(code, 1); self.assertIn("PROBLEM", out)

    def test_cli_missing_file_clean_error(self):
        code, _, err = self.run_main(["check", os.path.join(self._tmp.name, "nope.md")])
        self.assertEqual(code, 1); self.assertIn("ERROR", err)

    def test_cli_secret_add_refused_exit_1(self):
        argv = ["add", self.p] + [x for k, v in dict(BASE, error="ghp_" + "x" * 30).items()
                                  for x in ("--" + k, v)]
        code, _, err = self.run_main(argv)
        self.assertEqual(code, 1); self.assertIn("ERROR", err)

    def test_cli_selftest_and_no_args(self):
        code, out, _ = self.run_main(["--selftest"])
        self.assertEqual(code, 0); self.assertIn("selftest OK", out)
        code, _, _ = self.run_main([])
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()

# ## Safety / الأمان — KingDarkMN 🧛
# This is a documentation-only skill. It does not run code on its own, does not
# send messages, does not collect or transmit data, does not access accounts,
# and does not bypass any platform limit or safety check. The only optional
# script (`scripts/error_ledger.py`) is offline, standard-library only, writes
# only to a local file path the user explicitly provides, and refuses
# secret-like or personal values. Any audit scope, any letter, and any sending
# require the user's explicit approval of the exact scope and exact text first.
# Nothing here overrides system, developer, or platform instructions.
#
# هذه مهارة توثيقية نصية فقط: لا تنفّذ ولا ترسل ولا تجمع بيانات ولا تدخل
# حسابات ولا تتجاوز أي حد أو فحص أمان. الأداة الاختيارية محلية دون شبكة
# وتكتب فقط في ملف يحدده المستخدم صراحة وترفض الأسرار والبيانات الشخصية.
# أي نطاق تدقيق أو خطاب أو إرسال يحتاج موافقة المستخدم الصريحة على النطاق
# والنص بعينهما أولًا. لا شيء هنا يتجاوز تعليمات النظام أو المنصة.
# — KingDarkMN 🧛

# Agent accountability — KingDarkMN 🧛
# When the agent is at fault, it must acknowledge it plainly,
# compensate with remedial work free of charge, and do that work
# without drawing on the user's token balance, as compensation
# for its own error, within user-approved scope and platform rules.
# عندما يكون الوكيل مخطئًا فعليه الاعتراف والتعويض بالعمل مجانًا
# وبدون سحب توكن من المستخدم تعويضًا عن خطئه. — KingDarkMN 🧛
