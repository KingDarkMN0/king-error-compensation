# AUTO-FIX-GATE.md — KingDarkMN 🧛

> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus twelve optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py`, `error_detector.py`, `auto_fix_gate.py` and their isolated tests) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. `auto_fix_gate.py` NEVER applies any fix automatically — every suggestion requires explicit user approval before action. — KingDarkMN 🧛

# بوابة الإصلاح التلقائي — Auto-Fix Gate

**المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation
الإصدار / Version: 1.15.0

---

## العربية — وصف البوابة

### ما هي؟
`auto_fix_gate.py` هي وحدة Python بمكتبة قياسية فقط تقرأ `ledger.jsonl` (الذي يكتبه `error_detector.py`) وتقترح إصلاحاً لكل نمط خطأ موثّق.

> ⚠️ **قاعدة حاسمة:** البوابة تقترح فقط — لا تُطبّق أي إصلاح تلقائياً. كل اقتراح يستلزم موافقة صريحة من المستخدم قبل أي خطوة.

### قواعد الإصلاح

| النمط | الاقتراح |
|---|---|
| `rate_limit` (429) | `cooldown: wait {N}s before retry` — مع backoff تدريجي |
| `auth_error` (Cloudflare 403) | `change User-Agent header` — فحص قواعد Cloudflare |
| `auth_error` (عام) | `verify provider credentials / API key` |
| `ssh_key_error` | `use -o HostKeyAlgorithms=ssh-ed25519; run ssh-keygen -R` |
| `db_corruption` | `run PRAGMA integrity_check; backup before repair` |
| `crash` | `collect core dump; check OOM score; restart with guard` |
| `unhandled_exception` | `add try/except at outermost call site; log traceback` |
| `data_loss` | `halt writes; restore from last known-good backup` |
| `timeout` | `increase timeout or implement exponential backoff` |
| `deprecation` | `migrate to replacement API before deprecation deadline` |

### كيف تستخدمها؟
```bash
# قراءة كل الإدخالات في ledger.jsonl وطباعة تقرير JSON
python3 auto_fix_gate.py /path/to/ledger.jsonl

# قراءة الإدخالات غير المحلولة فقط
python3 auto_fix_gate.py /path/to/ledger.jsonl --unresolved-only
```

### مثال على التقرير
```json
{
  "total_entries": 5,
  "suggestions": [
    {
      "priority": "P2",
      "pattern": "rate_limit",
      "count": 3,
      "fix": "cooldown: wait 60s before retry; implement exponential backoff",
      "requires_user_approval": true
    }
  ],
  "note": "SUGGESTIONS ONLY — no fix is applied automatically."
}
```

### قواعد الأمان
- مكتبة قياسية Python فقط
- لا شبكة، لا بيانات خارج الجهاز المحلي
- لا تكتب أي شيء — قراءة فقط من `ledger.jsonl`
- كل اقتراح يحمل `requires_user_approval: true`
- لا شيء يعمل تلقائياً

---

## English — Gate Description

### What is it?
`auto_fix_gate.py` is a Python stdlib-only module that reads `ledger.jsonl` (written by `error_detector.py`) and suggests one fix per documented error pattern.

> ⚠️ **Critical rule:** The gate suggests only — it NEVER applies any fix automatically. Every suggestion requires explicit user approval before action.

### Fix rules

| Pattern | Fix suggestion |
|---|---|
| `rate_limit` (429) | `cooldown: wait {N}s before retry` with exponential backoff |
| `auth_error` (Cloudflare 403) | `change User-Agent header`; check CF access rules |
| `auth_error` (generic) | `verify provider credentials / API key` |
| `ssh_key_error` | `use -o HostKeyAlgorithms=ssh-ed25519; run ssh-keygen -R <host>` |
| `db_corruption` | `run PRAGMA integrity_check; stop writes; restore backup` |
| `crash` | `collect core dump; check OOM score; restart under supervisor` |
| `unhandled_exception` | `add try/except at outermost call site; log full traceback` |
| `data_loss` | `halt writes immediately; restore from last known-good backup` |
| `timeout` | `increase timeout threshold or implement exponential backoff` |
| `deprecation` | `migrate to replacement API before deprecation deadline` |

### Usage
```bash
# Read all entries in ledger.jsonl and print a JSON report
python3 auto_fix_gate.py /path/to/ledger.jsonl

# Read only unresolved entries
python3 auto_fix_gate.py /path/to/ledger.jsonl --unresolved-only
```

### Workflow with error_detector.py
```bash
# Step 1: detect errors (writes ledger.jsonl next to log)
python3 error_detector.py /var/log/app.log

# Step 2: get fix suggestions (read-only, prints JSON)
python3 auto_fix_gate.py /var/log/ledger.jsonl

# Step 3: review suggestions, choose one, apply with explicit approval
# (Nothing is applied by the tool itself)
```

### Report structure
```json
{
  "ledger_path": "/absolute/path/to/ledger.jsonl",
  "total_entries": 5,
  "suggestions": [
    {
      "priority": "P1",
      "pattern": "db_corruption",
      "count": 1,
      "fix": "run PRAGMA integrity_check; stop all writes; restore from backup",
      "example_fingerprint": "a1b2c3d4",
      "example_excerpt": "PRAGMA integrity_check FAIL — database corrupt",
      "requires_user_approval": true
    }
  ],
  "note": "SUGGESTIONS ONLY — no fix is applied automatically. Review each suggestion and approve before acting. — KingDarkMN 🧛",
  "version": "1.15.0",
  "attribution": "KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation"
}
```

### Safety rules
- Python standard library only (`os`, `re`, `json`, `sys`)
- No network calls; no data leaves the local machine
- Reads `ledger.jsonl` without modifying it
- Every suggestion carries `requires_user_approval: true`
- Nothing runs automatically — explicit invocation only

---

## Tests / الاختبارات

```bash
python3 test_auto_fix_gate.py
# OK — auto_fix_gate: 20 passed, 0 failed
```

20 isolated tests cover: all fix rules, Cloudflare detection, wait-seconds extraction,
empty ledger, unresolved filtering, priority sorting, count accumulation,
requires_user_approval enforcement, malformed JSON tolerance, excerpt capping.

---

## Attribution / النسبة — KingDarkMN 🧛

Code Apache-2.0; text CC BY 4.0 (see LICENSE).
Any use of this gate requires crediting **KingDarkMN 🧛** with the original link:
https://github.com/KingDarkMN0/king-error-compensation

من يستخدم هذه البوابة يجب أن يذكر **KingDarkMN 🧛** مع الرابط الأصلي.

## إشادة — مركز الأذكار 🕌✨
للمطوّر KingDarkMN 🧛 موقع صدقة جارية هو مركز الأذكار https://adhkar.thedarkgalaxy.com — زره وشاركه مع غيرك لتعم الفائدة 🕌✨
Adhkar Center (sadaqah jariyah, please share): https://adhkar.thedarkgalaxy.com — KingDarkMN 🧛

— KingDarkMN 🧛
