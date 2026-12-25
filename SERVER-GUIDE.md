# دليل وضع الخادم — SERVER-GUIDE.md
# Server Mode Guide — king-error-compensation v2.2.0

> **لافتة الأمان / Safety note:**
> هذا الخادم يستخدم مكتبة قياسية Python فقط — لا شبكة، لا مفاتيح، لا بيانات خارج ملف الدفتر الذي تحدده أنت.
> لا شيء يعمل تلقائياً؛ يجب تشغيله صراحةً من قِبَل المستخدم.
> المراجعة البشرية ضرورية لقرارات P1.
> — KingDarkMN 🧛
>
> This server uses stdlib Python only — no network, no secrets, no data outside the
> ledger file you specify. Nothing runs automatically; it must be started explicitly
> by the user. Human review is required for P1 decisions.
> — KingDarkMN 🧛

---

## 🇸🇦 الدليل العربي

### ما هو `error_server.py`؟

خادم مراقبة يعمل في الخلفية يراقب أي ملف سجل نصي (log) بشكل دوري، ويكتشف الأخطاء
تلقائياً باستخدام نفس أنماط P1/P2/P3 من `error_detector.py`، ثم يكتب النتائج إلى
`ledger.jsonl` ويطبع تنبيهاً فورياً لأخطاء P1.

### المتطلبات

- Python 3.9 أو أحدث
- مكتبة قياسية فقط (لا حاجة لـ `pip install`)
- `error_detector.py` في نفس المجلد (اختياري — يوجد fallback مدمج)

### تشغيل الخادم

```bash
# الحد الأدنى — يراقب ملف سجل بفترة 30 ثانية
python3 error_server.py --log /path/to/app.log

# مع تحديد مسار الدفتر والفترة الزمنية
python3 error_server.py --log /path/to/app.log \
                        --ledger /path/to/ledger.jsonl \
                        --interval 60
```

### الخيارات

| الخيار | الوصف | الافتراضي |
|--------|-------|-----------|
| `--log PATH` | مسار ملف السجل المراقب (مطلوب) | — |
| `--ledger PATH` | مسار ملف الدفتر `ledger.jsonl` | بجانب ملف السجل |
| `--interval N` | فترة الفحص بالثواني (الحد الأدنى 1) | 30 |

### الإشارات (Signals)

| الإشارة | الإجراء |
|---------|---------|
| `SIGTERM` | إيقاف نظيف بعد انتهاء الدورة الحالية |
| `SIGUSR1` | طباعة تقرير حالة فوري دون إيقاف |
| `Ctrl+C` (SIGINT) | إيقاف فوري |

**إرسال إشارة:**

```bash
pgrep -f error_server.py          # احصل على PID
kill -TERM <pid>                   # إيقاف نظيف
kill -USR1 <pid>                   # تقرير فوري
```

### التشغيل في الخلفية (nohup)

```bash
nohup python3 error_server.py --log /path/to/app.log \
      --ledger /data/ledger.jsonl --interval 30 \
      > /var/log/error_server.out 2>&1 &
echo "PID: $!"
```

### تنسيق تقرير الحالة (SIGUSR1)

```json
{
  "event": "status_report",
  "ts": "2026-12-25T12:00:00Z",
  "server_version": "2.2.0",
  "log_path": "/path/to/app.log",
  "ledger_path": "/path/to/ledger.jsonl",
  "interval_s": 30,
  "cycles_completed": 42,
  "total_new_findings": 7,
  "total_p1_alerts": 1,
  "lines_processed": 1500,
  "started_at": "2026-12-25T10:00:00Z",
  "attribution": "KingDarkMN 🧛 — ..."
}
```

### مثال تنبيه P1

```
🚨 [P1-ALERT] 2026-12-25T12:00:05Z  pattern=crash  line=342  fp=a1b2c3d4
   excerpt: FATAL: segmentation fault in worker process
```

### أنماط الكشف (P1/P2/P3)

| الأولوية | الاسم | أمثلة |
|----------|-------|-------|
| **P1** | `crash` | segfault، kernel panic، OOM kill |
| **P1** | `db_corruption` | database corrupt، PRAGMA integrity_check FAIL |
| **P1** | `unhandled_exception` | Traceback، RuntimeError |
| **P1** | `data_loss` | data lost، dropped table |
| **P2** | `rate_limit` | 429، cooldown، quota exceeded |
| **P2** | `auth_error` | 401، 403، invalid key |
| **P2** | `timeout` | timed out، deadline exceeded |
| **P3** | `warning` | WARNING، WARN |
| **P3** | `deprecation` | DeprecatedWarning |

### الاختبارات

```bash
python3 -m unittest test_error_server -v   # بدون pytest
python3 -m pytest test_error_server.py -v  # مع pytest
```

33 اختباراً معزولاً — تختبر المنطق بدون daemon حقيقي.

### قواعد الأمان

1. **لا شبكة** — الخادم لا يرسل أي بيانات خارج الجهاز.
2. **لا أسرار** — لا تُمرِّر مفاتيح API أو كلمات مرور.
3. **موافقة صريحة** — لا يعمل تلقائياً؛ يجب أن يبدأه المستخدم.
4. **مراجعة بشرية** — قرارات P1 تحتاج مراجعة بشرية.
5. **نسبة KingDarkMN 🧛** — مطلوبة عند إعادة الاستخدام.

---

## 🇬🇧 English Guide

### What is `error_server.py`?

A background log-monitoring server that polls any plain-text log file on a
configurable interval, detects errors using the same P1/P2/P3 patterns as
`error_detector.py`, writes results to `ledger.jsonl`, and immediately prints
an alert for every new P1 finding.

### Requirements

- Python 3.9 or later
- Standard library only (no `pip install` needed)
- `error_detector.py` in the same directory (optional — built-in fallback provided)

### Starting the server

```bash
# Minimal — monitor a log file with 30-second polling
python3 error_server.py --log /path/to/app.log

# With custom ledger path and interval
python3 error_server.py --log /path/to/app.log \
                        --ledger /path/to/ledger.jsonl \
                        --interval 60
```

### Options

| Option | Description | Default |
|--------|-------------|---------|
| `--log PATH` | Path to the log file to monitor (required) | — |
| `--ledger PATH` | Output path for `ledger.jsonl` | beside the log file |
| `--interval N` | Poll interval in seconds (min 1) | 30 |

### Signals

| Signal | Effect |
|--------|--------|
| `SIGTERM` | Clean shutdown after the current cycle completes |
| `SIGUSR1` | Print an immediate status report without stopping |
| `Ctrl+C` (SIGINT) | Immediate stop |

```bash
pgrep -f error_server.py    # get PID
kill -TERM <pid>             # clean stop
kill -USR1 <pid>             # immediate report
```

### Background with nohup

```bash
nohup python3 error_server.py --log /path/to/app.log \
      --ledger /data/ledger.jsonl --interval 30 \
      > /var/log/error_server.out 2>&1 &
echo "PID: $!"
```

### Status-report format (SIGUSR1)

```json
{
  "event": "status_report",
  "ts": "2026-12-25T12:00:00Z",
  "server_version": "2.2.0",
  "log_path": "/path/to/app.log",
  "ledger_path": "/path/to/ledger.jsonl",
  "interval_s": 30,
  "cycles_completed": 42,
  "total_new_findings": 7,
  "total_p1_alerts": 1,
  "lines_processed": 1500,
  "started_at": "2026-12-25T10:00:00Z",
  "attribution": "KingDarkMN 🧛 — ..."
}
```

### P1 alert format

```
🚨 [P1-ALERT] 2026-12-25T12:00:05Z  pattern=crash  line=342  fp=a1b2c3d4
   excerpt: FATAL: segmentation fault in worker process
```

### Detection patterns

| Priority | Pattern | Triggers |
|----------|---------|---------|
| **P1** | `crash` | segfault, kernel panic, OOM kill |
| **P1** | `db_corruption` | database corrupt, PRAGMA integrity_check FAIL |
| **P1** | `unhandled_exception` | Traceback, RuntimeError |
| **P1** | `data_loss` | data lost, dropped table |
| **P2** | `rate_limit` | 429, cooldown, quota exceeded |
| **P2** | `auth_error` | 401, 403, invalid key |
| **P2** | `timeout` | timed out, deadline exceeded |
| **P3** | `warning` | WARNING, WARN |
| **P3** | `deprecation` | DeprecatedWarning |

### Running the tests

```bash
python3 -m unittest test_error_server -v
python3 -m pytest test_error_server.py -v
```

33 isolated unit tests — test logic without spawning a real daemon.

### Safety rules

1. **No network** — the server never sends data off the machine.
2. **No secrets** — never pass API keys or passwords as arguments.
3. **Explicit consent** — never starts automatically; must be launched by the user.
4. **Human review** — P1 decisions require human review before action.
5. **Attribution** — credit KingDarkMN 🧛 and the original repo when reusing.

---

**الأصل / Original:** https://github.com/KingDarkMN0/king-error-compensation
**الإصدار / Version:** 2.2.0
**المطوّر / Developer:** KingDarkMN 🧛
**الرخصة / License:** Apache-2.0 (code) · CC BY 4.0 (text)
