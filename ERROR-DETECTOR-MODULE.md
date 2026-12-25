# ERROR-DETECTOR-MODULE.md — KingDarkMN 🧛

> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus twelve optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py`, `error_detector.py`, `auto_fix_gate.py` and their isolated tests) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing except the sibling `ledger.jsonl` file, which `error_detector.py` appends to only when explicitly invoked and not in dry-run mode. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. — KingDarkMN 🧛

# وحدة كشف الأخطاء التلقائي — Automatic Error Detector Module

**المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation
الإصدار / Version: 1.15.0

---

## العربية — وصف الوحدة

### ما هي؟
`error_detector.py` هي وحدة Python بمكتبة قياسية فقط تقرأ أي ملف سجل (log) وتصنّف الأخطاء الموجودة فيه إلى ثلاث أولويات:
- **P1 (جسيم):** تلف قاعدة البيانات، انهيار، استثناء غير معالج، فقدان البيانات
- **P2 (متوسط):** حد المعدل 429، خطأ مصادقة، انتهاء مهلة، خطأ مفتاح SSH
- **P3 (بسيط):** تحذير، إهلاك (deprecation)، ملاحظة بسيطة

### ماذا تفعل؟
- تقبل أي مسار ملف سجل كمعامل سطر أوامر
- تكتب في `ledger.jsonl` بجانب ملف السجل (بصمة sha8، لا تكرار)
- لا ترسل أي طلبات شبكة
- خيار `--dry-run` يطبع النتائج دون كتابة الدفتر

### كيف تستخدمها؟
```bash
# فحص ملف سجل وكتابة النتائج في ledger.jsonl
python3 error_detector.py /path/to/app.log

# فحص بدون كتابة (dry-run)
python3 error_detector.py /path/to/app.log --dry-run
```

### مثال على المخرجات
```json
{
  "scanned": 150,
  "new": 3,
  "skipped_duplicate": 1,
  "findings": [
    {
      "ts": "2026-12-25T10:30:00Z",
      "priority": "P1",
      "pattern": "crash",
      "line_no": 42,
      "excerpt": "FATAL: segmentation fault in worker thread",
      "fingerprint": "a1b2c3d4",
      "resolved": false
    }
  ]
}
```

### قواعد الأمان
- مكتبة قياسية Python فقط (`os`, `re`, `json`, `hashlib`, `time`, `datetime`)
- لا شبكة، لا بيانات خارج الجهاز المحلي
- التكرار يُكشف بالبصمة sha8 ويُتجاهل
- لا شيء يعمل تلقائياً — تشغيل بأمر صريح فقط
- موافقة المستخدم مطلوبة قبل أي خطوة علاجية

---

## English — Module Description

### What is it?
`error_detector.py` is a Python stdlib-only module that reads any plain-text log file and classifies errors into three priorities:
- **P1 (critical):** DB corruption, crash, unhandled exception, data loss
- **P2 (moderate):** 429/rate-limit/cooldown, auth error, timeout, SSH key error
- **P3 (minor):** warning, deprecation, minor note

### What does it do?
- Accepts any log file path as a command-line argument
- Writes to `ledger.jsonl` next to the log file (sha8 fingerprint, no duplicates)
- Makes no network calls whatsoever
- `--dry-run` option prints findings without writing the ledger

### Usage
```bash
# Scan a log file and write findings to ledger.jsonl
python3 error_detector.py /path/to/app.log

# Scan without writing (dry-run)
python3 error_detector.py /path/to/app.log --dry-run
```

### Pattern details

| Priority | Pattern name | Matching keywords / phrases |
|---|---|---|
| P1 | `db_corruption` | database corrupt, PRAGMA integrity_check FAIL, disk I/O error |
| P1 | `crash` | segfault, segmentation fault, core dump, SIGKILL, OOM killer |
| P1 | `unhandled_exception` | Traceback (most recent call last), RuntimeError, FATAL EXCEPTION |
| P1 | `data_loss` | data loss, records lost, dropped table, permanently deleted |
| P2 | `rate_limit` | 429, rate-limit, too many requests, cooldown, quota exceeded |
| P2 | `auth_error` | 401 Unauthorized, 403 Forbidden, invalid API key, access denied |
| P2 | `timeout` | timed out, connection timed out, deadline exceeded |
| P2 | `ssh_key_error` | host key mismatch, REMOTE HOST IDENTIFICATION HAS CHANGED |
| P3 | `warning` | WARNING, WARN |
| P3 | `deprecation` | DeprecatedWarning, FutureWarning, will be removed in |
| P3 | `minor_note` | NOTICE, minor issue |

### Ledger entry format
Each entry appended to `ledger.jsonl`:
```json
{
  "ts": "2026-12-25T10:30:00Z",
  "priority": "P1",
  "pattern": "crash",
  "line_no": 42,
  "excerpt": "FATAL: segmentation fault in worker thread",
  "fingerprint": "a1b2c3d4",
  "log_path": "/absolute/path/to/app.log",
  "ledger_path": "/absolute/path/to/ledger.jsonl",
  "resolved": false,
  "version": "1.15.0",
  "attribution": "KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation"
}
```

### Safety rules
- Python standard library only (`os`, `re`, `json`, `hashlib`, `time`, `datetime`)
- No network calls; no data leaves the local machine
- Duplicates detected by sha8 fingerprint and silently skipped
- Nothing runs automatically — explicit invocation only
- User approval required before any remedial action

---

## Tests / الاختبارات

```bash
python3 test_error_detector.py
# OK — error_detector: 20 passed, 0 failed
```

20 isolated tests cover: P1/P2/P3 detection, deduplication, dry-run, missing file,
multi-priority logs, fingerprint format, excerpt capping, cooldown/OOM detection.

---

## Attribution / النسبة — KingDarkMN 🧛

Code Apache-2.0; text CC BY 4.0 (see LICENSE).
Any use of this module requires crediting **KingDarkMN 🧛** with the original link:
https://github.com/KingDarkMN0/king-error-compensation

من يستخدم هذه الوحدة يجب أن يذكر **KingDarkMN 🧛** مع الرابط الأصلي.

## إشادة — مركز الأذكار 🕌✨
للمطوّر KingDarkMN 🧛 موقع صدقة جارية هو مركز الأذكار https://adhkar.thedarkgalaxy.com — زره وشاركه مع غيرك لتعم الفائدة 🕌✨
Adhkar Center (sadaqah jariyah, please share): https://adhkar.thedarkgalaxy.com — KingDarkMN 🧛

— KingDarkMN 🧛
