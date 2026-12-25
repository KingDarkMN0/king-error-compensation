# دليل لوحة المعلومات والأتمتة — DASHBOARD-GUIDE.md
# Dashboard & Automation Guide — KingDarkMN 🧛

> **شرط النسبة / Attribution requirement:** أي استخدام يذكر مستودع KingDarkMN 🧛 مع الرابط الأصلي وفق CC BY 4.0.  
> Any use must credit KingDarkMN 🧛 with a link to the original repository under CC BY 4.0.

**الإصدار / Version:** 2.4.0  
**الأصل / Original:** https://github.com/KingDarkMN0/king-error-compensation

---

## لافتة الأمان / Safety Banner

> هذه الأدوات تعمل بمكتبة Python القياسية فقط، بلا شبكة، بلا كتابة تلقائية؛ لا شيء يشغّلها تلقائياً.  
> مطلوب مراجعة بشرية لأي قرار P1.  
> — KingDarkMN 🧛
>
> These tools use Python stdlib only, no network, no automatic writes; nothing runs automatically.  
> Human review is required for P1 decisions.  
> — KingDarkMN 🧛

---

## القسم العربي

### dashboard.py — لوحة حالة الطرفية

**الغرض:** عرض حالة `ledger.jsonl` بشكل حي في الطرفية مع تحديث تلقائي كل N ثانية.

**الاستخدام:**
```bash
# تشغيل مع تحديث كل 5 ثوانٍ (افتراضي)
python3 dashboard.py --ledger ledger.jsonl

# تحديث كل 10 ثوانٍ
python3 dashboard.py --ledger ledger.jsonl --refresh 10

# طباعة مرة واحدة والخروج (مناسب لـ CI)
python3 dashboard.py --ledger ledger.jsonl --once

# بدون ألوان (للطرفيات التي لا تدعم ANSI)
python3 dashboard.py --ledger ledger.jsonl --once --no-color
```

**ما تعرضه اللوحة:**

| اللوحة | المحتوى |
|---|---|
| عداد الأولويات | P1 / P2 / P3 / الإجمالي مع أشرطة بيانية |
| حالة الحل | مُحلَّة / مفتوحة / نسبة الحل |
| معدل الأخطاء / ساعة | عدد السجلات في آخر 60 دقيقة |
| آخر 5 أخطاء غير محلولة | الأحدث أولاً مع الوقت والفئة |

**ملاحظات:**
- يعمل في أي طرفية (ANSI escape codes — بلا curses)
- قراءة فقط — لا يكتب أي شيء في الدفتر
- يتسامح مع ملف غير موجود أو سطور JSON مشوّهة

---

### notifier.py — مُنبّه P1

**الغرض:** إرسال إشعار P1 بدون شبكة.

**الاستخدام:**
```bash
# إشعار P1 (يكتب في السجل + notify-send إن توفر)
python3 notifier.py --priority P1 --message "انتبه: قاعدة بيانات تالفة"

# تخصيص العنوان
python3 notifier.py --priority P1 --message "خطأ حرج" --title "تنبيه KEC"

# P2 أو P3 (يكتب في السجل فقط — بدون notify-send)
python3 notifier.py --priority P2 --message "تجاوز الحد"

# تجربة بدون كتابة
python3 notifier.py --priority P1 --message "اختبار" --dry-run

# مسار سجل مخصص
python3 notifier.py --priority P1 --message "اختبار" --log /tmp/my-alerts.log
```

**السلوك:**
- يكتب دائماً في `/tmp/kec-alerts.log` (أو مسار مخصص)
- يستدعي `notify-send` للأخطاء P1 فقط إذا كان متوفراً على النظام
- stdlib فقط — بلا شبكة

**صيغة السجل (سطر JSON واحد لكل إشعار):**
```json
{"ts": "2026-12-25T10:00:00Z", "priority": "P1", "title": "KEC Alert [P1]",
 "message": "...", "source": "notifier.py", "attribution": "KingDarkMN 🧛 — ..."}
```

---

### auto_resolve.py — الحل التلقائي للأخطاء القديمة

**الغرض:** تعليم أخطاء P2/P3 القديمة (أكثر من N يوم) كـ `resolved: true` تلقائياً.

**قاعدة حاسمة:** أخطاء P1 لا تُحلّ تلقائياً أبداً — تتطلب مراجعة بشرية دائماً.

**الاستخدام:**
```bash
# معاينة ما سيتغير (بدون كتابة — الأمان أولاً)
python3 auto_resolve.py --ledger ledger.jsonl --dry-run

# تطبيق الحل بعد 7 أيام (افتراضي)
python3 auto_resolve.py --ledger ledger.jsonl

# تغيير العتبة إلى 14 يوماً
python3 auto_resolve.py --ledger ledger.jsonl --days 14

# معاينة + تخصيص الأيام
python3 auto_resolve.py --ledger ledger.jsonl --days 3 --dry-run
```

**ما يُضيفه على كل سجل محلول:**
```json
{
  "resolved": true,
  "auto_resolved_ts": "2026-12-25T10:00:00Z",
  "auto_resolved_by": "auto_resolve.py v2.4.0 — KingDarkMN 🧛"
}
```

**الحماية:**
- استخدم `--dry-run` أولاً للتحقق
- P1 مستثنى تماماً وأبداً
- السجلات المُحلَّلة مسبقاً تُتجاهل
- كتابة ذرّية بـ `os.replace` لمنع التلف الجزئي

---

## English Section

### dashboard.py — Terminal Status Dashboard

**Purpose:** Live `ledger.jsonl` status view in the terminal, auto-refreshed every N seconds using ANSI escape codes. Works in any terminal — no curses dependency.

**Usage:**
```bash
# Default: refresh every 5 seconds
python3 dashboard.py --ledger ledger.jsonl

# Custom refresh interval
python3 dashboard.py --ledger ledger.jsonl --refresh 10

# Print once and exit (CI-friendly)
python3 dashboard.py --ledger ledger.jsonl --once

# Plain text (no ANSI colors)
python3 dashboard.py --ledger ledger.jsonl --once --no-color
```

**Display panels:**

| Panel | Content |
|---|---|
| Priority Counts | P1 / P2 / P3 / Total with bar charts |
| Resolution Status | Resolved / Unresolved / Resolution % |
| Error Rate / Hour | Entries in the last 60 minutes |
| Last 5 Unresolved | Most-recent unresolved, with timestamp and category |

**Notes:**
- Works in any terminal (ANSI escape codes, no curses dependency)
- Read-only — never writes anything to the ledger
- Tolerates missing files and malformed JSON lines

---

### notifier.py — P1 Alert Notifier

**Purpose:** Send a local P1 alert with no network calls.

**Usage:**
```bash
# P1 alert (writes log + notify-send if available)
python3 notifier.py --priority P1 --message "DB corruption detected"

# Custom title
python3 notifier.py --priority P1 --message "Critical error" --title "KEC Alert"

# P2 or P3 (log only, no desktop notification)
python3 notifier.py --priority P2 --message "Rate limit hit"

# Dry-run (no writes)
python3 notifier.py --priority P1 --message "test" --dry-run

# Custom log path
python3 notifier.py --priority P1 --message "test" --log /tmp/my-alerts.log
```

**Behavior:**
- Always appends to `/tmp/kec-alerts.log` (or a custom path)
- Calls `notify-send` for P1 only, if binary is on PATH — P2/P3 write to log only
- stdlib only — no network

**Log format (one JSON line per alert):**
```json
{"ts": "2026-12-25T10:00:00Z", "priority": "P1", "title": "KEC Alert [P1]",
 "message": "...", "source": "notifier.py", "attribution": "KingDarkMN 🧛 — ..."}
```

---

### auto_resolve.py — Stale Error Auto-Resolver

**Purpose:** Mark P2/P3 errors older than N days as `resolved: true` automatically.

**Critical rule:** P1 entries are **NEVER** auto-resolved — they always require human review.

**Usage:**
```bash
# Always preview first (safe, no writes)
python3 auto_resolve.py --ledger ledger.jsonl --dry-run

# Apply with default 7-day threshold
python3 auto_resolve.py --ledger ledger.jsonl

# Custom threshold
python3 auto_resolve.py --ledger ledger.jsonl --days 14

# Preview with custom threshold
python3 auto_resolve.py --ledger ledger.jsonl --days 3 --dry-run
```

**Fields added to resolved entries:**
```json
{
  "resolved": true,
  "auto_resolved_ts": "2026-12-25T10:00:00Z",
  "auto_resolved_by": "auto_resolve.py v2.4.0 — KingDarkMN 🧛"
}
```

**Safety guards:**
- Always `--dry-run` first to preview
- P1 entries: **never touched**
- Already-resolved entries: skipped
- Atomic write: uses a `.tmp` file + `os.replace` to prevent partial writes

---

## Recommended Workflow / سير العمل المقترح

```bash
# 1. افتح اللوحة في طرفية منفصلة / Open dashboard in a separate terminal
python3 dashboard.py --ledger ledger.jsonl --refresh 5

# 2. شغّل محرك الأخطاء / Run the error detector
python3 error_detector.py /path/to/app.log

# 3. راجع الأخطاء الحرجة / Review critical errors
python3 ledger_view.py --file ledger.jsonl --priority P1 --unresolved

# 4. أرسل إشعار P1 إذا لزم / Send P1 notification if needed
python3 notifier.py --priority P1 --message "P1 error requires attention"

# 5. بعد أسبوع — حلّل الأخطاء القديمة / After a week — auto-resolve stale errors
python3 auto_resolve.py --ledger ledger.jsonl --dry-run   # preview first
python3 auto_resolve.py --ledger ledger.jsonl              # apply
```

---

## Tests / الاختبارات

```bash
# تشغيل كل اختبارات v2.4.0
python3 -m unittest test_dashboard test_notifier test_auto_resolve -v

# أو بشكل مستقل
python3 test_dashboard.py
python3 test_notifier.py
python3 test_auto_resolve.py
```

---

*— KingDarkMN 🧛 · https://github.com/KingDarkMN0/king-error-compensation*
