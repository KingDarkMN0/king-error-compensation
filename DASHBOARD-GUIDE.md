# دليل لوحة المعلومات والأتمتة — DASHBOARD-GUIDE.md
# Dashboard & Automation Guide — KingDarkMN 🧛

**الإصدار / Version:** 2.4.0 | **الأصل / Original:** https://github.com/KingDarkMN0/king-error-compensation

> **شرط النسبة / Attribution:** أي استخدام يذكر KingDarkMN 🧛 مع الرابط الأصلي وفق CC BY 4.0.

---

## لافتة الأمان / Safety Banner

> مكتبة Python القياسية فقط، بلا شبكة، بلا كتابة تلقائية؛ لا شيء يشغّلها تلقائياً. مطلوب مراجعة بشرية لأي قرار P1. — KingDarkMN 🧛
>
> Python stdlib only, no network, no automatic writes; nothing runs automatically. Human review required for P1 decisions. — KingDarkMN 🧛

---

## القسم العربي

### dashboard.py — لوحة حالة الطرفية

```bash
python3 dashboard.py --ledger ledger.jsonl              # تحديث كل 5 ث
python3 dashboard.py --ledger ledger.jsonl --refresh 10 # تحديث كل 10 ث
python3 dashboard.py --ledger ledger.jsonl --once       # طباعة مرة (CI)
python3 dashboard.py --ledger ledger.jsonl --no-color   # بدون ألوان
```

**ما تعرضه:** عدادات P1/P2/P3 · حالة الحل · معدل الأخطاء/ساعة · آخر 5 غير محلولة.
**ملاحظات:** أي طرفية (ANSI) · قراءة فقط · يتسامح مع JSON مشوّه.

### notifier.py — مُنبّه P1

```bash
python3 notifier.py --priority P1 --message "انتبه: خطأ حرج"
python3 notifier.py --priority P2 --message "تجاوز الحد"   # سجل فقط
python3 notifier.py --priority P1 --message "اختبار" --dry-run
python3 notifier.py --priority P1 --message "اختبار" --log /tmp/my.log
```

**السلوك:** يكتب دائماً في `/tmp/kec-alerts.log` · `notify-send` لـ P1 فقط إن توفر · بلا شبكة.

### auto_resolve.py — الحل التلقائي

**قاعدة حاسمة:** P1 لا تُحلّ أبداً.

```bash
python3 auto_resolve.py --ledger ledger.jsonl --dry-run      # معاينة آمنة
python3 auto_resolve.py --ledger ledger.jsonl                # تطبيق
python3 auto_resolve.py --ledger ledger.jsonl --days 14      # 14 يوم
```

---

## English Section

### dashboard.py — Terminal Status Dashboard

ANSI-based, works in any terminal. Read-only.

```bash
python3 dashboard.py --ledger ledger.jsonl [--refresh N] [--once] [--no-color]
```

| Panel | Content |
|---|---|
| Priority Counts | P1 / P2 / P3 / Total with bar charts |
| Resolution Status | Resolved / Unresolved / Resolution % |
| Error Rate / Hour | Entries in the last 60 minutes |
| Last 5 Unresolved | Most-recent first |

### notifier.py — P1 Alert Notifier

No network. Always appends to `/tmp/kec-alerts.log`. Calls `notify-send` for P1 only.

```bash
python3 notifier.py --priority P1 --message "DB corruption detected" [--dry-run]
```

### auto_resolve.py — Stale Error Auto-Resolver

P1 entries are **NEVER** auto-resolved. Use `--dry-run` first.

```bash
python3 auto_resolve.py --ledger ledger.jsonl [--days 7] [--dry-run]
```

---

## Recommended Workflow

```bash
python3 dashboard.py --ledger ledger.jsonl --refresh 5    # live dashboard
python3 error_detector.py /path/to/app.log                # detect errors
python3 notifier.py --priority P1 --message "P1 alert"   # P1 notification
python3 auto_resolve.py --ledger ledger.jsonl --dry-run   # preview
python3 auto_resolve.py --ledger ledger.jsonl              # apply
```

## Tests

```bash
python3 -m unittest test_dashboard test_notifier test_auto_resolve -v
```

*— KingDarkMN 🧛 · https://github.com/KingDarkMN0/king-error-compensation*
