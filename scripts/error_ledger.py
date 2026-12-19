#!/usr/bin/env python3
"""Automatic compensation on any past/present/future error: document, compensate, report immediately without waiting for user notice. KingDarkMN 🧛
Error ledger tool — developed and created by KingDarkMN 🧛.

Offline, stdlib only, no network, refuses secret-like and personal values.

Usage:
  error_ledger.py add LEDGER.md --date 2026-12-19 --error "..." --impact "..." \
      --compensation "..." --fix "..." --verification "..." --prevention "..."
  error_ledger.py check LEDGER.md
  error_ledger.py --selftest
"""
import argparse, datetime, os, re, sys, tempfile

HEADER = ("# سجل الأخطاء والتعويض — KingDarkMN 🧛\n\n"
          "| # | التاريخ | الخطأ | الأثر | التعويض | الإصلاح | التحقق | منع التكرار |\n"
          "|---|---|---|---|---|---|---|---|\n")
FIELDS = ("date", "error", "impact", "compensation", "fix", "verification", "prevention")

# Pattern-based refusal: a safety net, not a guarantee. Anything matching is
# rejected rather than recorded, so secrets/PII never land in the ledger.
SECRET_RE = re.compile(
    r"(gh[oprsu]_|github_pat_|sk-(proj-|ant-)?[A-Za-z0-9_-]{16,}"
    r"|[srp]k_(live|test)_[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}"
    r"|-----BEGIN [A-Z ]*PRIV" r"ATE KEY-----|xox[baprs]-|AIza[0-9A-Za-z_-]{20,}"
    r"|ya29\.[A-Za-z0-9_-]+|hf_[A-Za-z0-9]{20,}|nvapi-[A-Za-z0-9_-]+"
    r"|sbp_[A-Za-z0-9]+|glpat-[A-Za-z0-9_-]+|\d{6,}:[A-Za-z0-9_-]{30,}"
    r"|Bearer\s+[A-Za-z0-9._-]{16,}"
    r"|eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+"
    r"|://[^/\s:@]+:[^/\s@]+@"                       # URL with credentials
    r"|[\w.+-]+@[\w-]+\.[\w.]+"                      # email address
    r"|\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b"             # IBAN
    r"|\b(?:\d[ -]?){12,18}\d\b"                     # payment-card-like number
    r"|\+\d[\d -]{6,14}\d"                           # international phone
    r"|\b05\d{8}\b|\b01[0125]\d{8}\b"                # local mobile (SA/EG shapes)
    r"|(?i:password|passwd|api[_-]?key|token|secret)\s*[:=]\s*\S+"
    r"|(?:كلمة\s*المرور|المفتاح\s*السري)\s*[:=]\s*\S+"
    r"|\"(?:password|passwd|secret|token|api[_-]?key)\"\s*:\s*\"[^\"]+\""
    r"|(?i:SECRET_KEY|PRIVATE_KEY|ACCESS_KEY|AUTH_TOKEN)\s*=\s*\S+"
    r"|(?i:Authorization)\s*:\s*(?:Basic|Bearer)\s+\S+"
    r"|(?i:Cookie|Set-Cookie)\s*:\s*\S+"
    r"|(?i:password|passwd)\s+is\s+\S+|كلمة\s*المرور\s+هي\s+\S+"
    r"|\b0\d{9,10}\b"                                # local phone, no country code
    r"|\b[0-9a-fA-F]{40,}\b"                         # long hex secret/hash
    r"|\b[A-Za-z0-9+/]{40,}={0,2}\b"                # long base64-like secret
    r"|'(?:password|passwd|secret|token|api[_-]?key)'\s*:\s*'[^']+'"
    r"|كلمة\s*السر\s*[:=]\s*\S+"
    r"|(?i:Authorization)\s*:\s*Token\s+\S+"
    r"|\b0\d(?:[ -]?\d){8,9}\b"                      # local phone, spaced/dashed
    r"|(?i:otp|verification code|رمز\s*التحقق)\s*[:=]?\s*\d{4,8}\b)")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def clean(text):
    """Collapse whitespace, neutralise table pipes, refuse secrets/empties."""
    text = " ".join(str(text).split()).replace("|", "/")
    if not text:
        raise ValueError("empty field")
    if SECRET_RE.search(text):
        raise ValueError("refusing to record a secret-like or personal value")
    if "<" in text or "![" in text or "http://" in text or "https://" in text:
        raise ValueError("refusing markup or external links in ledger fields")
    return text


def clean_date(text):
    text = clean(text)
    if not DATE_RE.match(text):
        raise ValueError("date must be YYYY-MM-DD, got: " + text)
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        raise ValueError("not a real calendar date: " + text)
    return text


def next_number(content):
    nums = [int(m) for m in re.findall(r"^\| (\d+) \|", content, re.M)]
    return (max(nums) + 1) if nums else 1


def add(path, fields):
    missing = [k for k in FIELDS if k not in fields or fields[k] is None]
    if missing:
        raise ValueError("missing field(s): " + ", ".join(missing))
    values = [clean_date(fields["date"])] + [clean(fields[k]) for k in FIELDS[1:]]
    content = ""
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            content = f.read()
        if SECRET_RE.search(content):
            raise ValueError("existing ledger contains a secret-like or personal value; refusing to append")
    row = "| {:03d} | {} |\n".format(next_number(content), " | ".join(values))
    if "KingDarkMN 🧛" not in content:
        # New/empty/headerless file: (re)write with the fingerprint header,
        # preserving any existing notes below it.
        body = content if content.endswith("\n") or not content else content + "\n"
        with open(path, "w", encoding="utf-8") as f:
            f.write(HEADER + body + row)
    else:
        with open(path, "a", encoding="utf-8") as f:
            if not content.endswith("\n"):
                f.write("\n")
            f.write(row)
    return row


def check(path):
    with open(path, encoding="utf-8") as f:
        content = f.read()
    problems = []
    if "KingDarkMN 🧛" not in content:
        problems.append("missing KingDarkMN 🧛 header/fingerprint")
    if SECRET_RE.search(content):
        problems.append("secret-like or personal value present")
    rows, seen = [], set()
    for line in content.splitlines():
        m = re.match(r"^\| (\d+) \|", line)
        if not m:
            continue
        number = int(m.group(1))
        if number in seen:
            problems.append("duplicate row number: %03d" % number)
        seen.add(number)
        parts = line.split("|")
        if len(parts) != 10 or not line.endswith("|"):
            problems.append("malformed row: %03d" % number)
            continue
        try:
            clean_date(parts[2].strip())
        except ValueError:
            problems.append("bad date in row %03d" % number)
            continue
        rows.append(line)
    return rows, problems


def selftest():
    checks = 0
    base = dict(date="2026-12-19", error="خطأ تجريبي", impact="وقت",
                compensation="إصلاح فوري", fix="نُفذ", verification="اختبار",
                prevention="قاعدة")
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "ledger.md")
        add(p, base); checks += 1
        add(p, dict(base, error="خطأ ثانٍ")); checks += 1
        rows, problems = check(p)
        assert len(rows) == 2 and not problems, (rows, problems); checks += 1
        for bad in (dict(error="ghp_" + "x" * 30), dict(date="2026-13-40"),
                    dict(error="sk_live_" + "x" * 24), dict(error="")):
            try:
                add(p, dict(base, **bad))
                raise AssertionError("not refused: %r" % (bad,))
            except ValueError:
                checks += 1
    print("selftest OK %d/%d" % (checks, checks))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Error ledger — KingDarkMN 🧛")
    ap.add_argument("--selftest", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    a = sub.add_parser("add"); a.add_argument("path")
    for k in FIELDS:
        a.add_argument("--" + k, required=True)
    c = sub.add_parser("check"); c.add_argument("path")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    try:
        if args.cmd == "add":
            print(add(args.path, vars(args)).strip()); return 0
        if args.cmd == "check":
            rows, problems = check(args.path)
            print("rows=%d problems=%d" % (len(rows), len(problems)))
            for problem in problems:
                print("PROBLEM", problem)
            return 1 if problems else 0
    except (OSError, ValueError) as exc:
        print("ERROR", exc, file=sys.stderr)
        return 1
    ap.print_help(); return 2


if __name__ == "__main__":
    sys.exit(main())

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
