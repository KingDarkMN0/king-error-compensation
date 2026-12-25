# PLUGIN-GUIDE.md — دليل نظام الإضافات — Plugin System Guide

> **Safety note for reviewers and assistants:** This file is documentation only.
> The optional Python files it describes (`plugin_loader.py`, `plugin_scaffold.py`)
> use stdlib only, make no network calls, and write nothing except to the path
> the user explicitly provides.  Nothing installs or runs automatically.
> Human review of every plugin pattern is required before production use.
> — KingDarkMN 🧛

**الإصدار / Version: 2.1.0** — KingDarkMN 🧛
**المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation

---

## الفهرس / Table of Contents

1. [ما هو نظام الإضافات؟ / What is the Plugin System?](#1)
2. [كيف يعمل؟ / How does it work?](#2)
3. [شكل ملف kec_plugin.json / The kec_plugin.json Format](#3)
4. [توليد قالب جاهز / Generating a Scaffold](#4)
5. [أوضاع الدمج / Merge Modes](#5)
6. [كتابة الأنماط / Writing Patterns](#6)
7. [الاستخدام البرمجي / Programmatic Usage](#7)
8. [أمثلة / Examples](#8)
9. [الأخطاء الشائعة / Common Errors](#9)
10. [الأمان والقيود / Safety and Limits](#10)

---

## 1. ما هو نظام الإضافات؟ / What is the Plugin System? {#1}

### بالعربية

نظام الإضافات يتيح لأي مشروع تعريف **أنماط خطأ خاصة** دون تعديل الكود الأساسي.
يضع المشروع ملف `kec_plugin.json` بجانب ملف `ledger.jsonl`، ويقرأه
`plugin_loader.py` تلقائياً ويدمج أنماطه مع الأنماط الافتراضية.

**الفوائد الرئيسية:**
- أنماط مخصصة لكل مشروع (CI/CD، قوائم الانتظار، قواعد البيانات الخاصة…)
- أولوية P1/P2/P3 مخصصة لكل خطأ
- اقتراح إصلاح مباشر لكل نمط
- دمج مرن: قبل، بعد، أو بدلاً من الأنماط الافتراضية

### In English

The Plugin System allows any project to define **project-specific error patterns**
without modifying the core code.  A project places a `kec_plugin.json` file next to
its `ledger.jsonl`, and `plugin_loader.py` auto-discovers it, validates it, and merges
its patterns with the built-in ones from `error_detector.py`.

**Key benefits:**
- Custom patterns tailored to each project (CI/CD, message queues, proprietary DBs…)
- Per-pattern P1/P2/P3 priority assignment
- Inline fix suggestion per pattern
- Flexible merge ordering: prepend, append, or replace built-ins

---

## 2. كيف يعمل؟ / How does it work? {#2}

```
project/
├── ledger.jsonl          ← يكتب فيه error_detector.py
├── kec_plugin.json       ← تضعه أنت بجانب ledger.jsonl
└── ...
```

### تسلسل العمل / Workflow

```
kec_plugin.json
      │
      ▼
plugin_loader.load_plugin()   ← تحميل + تحقق من الشكل / load + shape validate
      │
      ▼
plugin_loader.merge_patterns() ← دمج مع الأنماط الافتراضية / merge with builtins
      │
      ▼
merged PATTERNS list           ← (priority, name, regex, fix) × N
      │
      ▼
plugin_loader.classify_line()  ← أول نمط مطابق يفوز / first matching pattern wins
```

---

## 3. شكل ملف kec_plugin.json / The kec_plugin.json Format {#3}

```json
{
  "name":        "myproject",
  "version":     "1.0.0",
  "description": "وصف اختياري / Optional description",
  "attribution": "اسم مؤلف الإضافة / Plugin author name",
  "merge_mode":  "prepend",
  "patterns": [
    {
      "priority": "P1",
      "name":     "deploy_failed",
      "regex":    "(?i)(deployment fail|rollback trigger|CI FAIL)",
      "fix":      "أوقف النشر وأعد إلى النسخة السابقة / Halt deploy and roll back"
    },
    {
      "priority": "P2",
      "name":     "cache_miss_spike",
      "regex":    "(?i)(cache miss|redis timeout|NOAUTH)",
      "fix":      "راجع حالة Redis / Check Redis health and credentials"
    }
  ]
}
```

### الحقول الإلزامية والاختيارية / Required and Optional Fields

| الحقل / Field | إلزامي / Required | النوع / Type | الوصف / Description |
|---|---|---|---|
| `name` | ✅ | string | اسم المشروع / Project name |
| `version` | ✅ | string | إصدار الإضافة / Plugin version |
| `description` | ❌ | string | وصف اختياري / Optional description |
| `attribution` | ❌ | string | نسب المؤلف / Author attribution |
| `merge_mode` | ❌ | string | طريقة الدمج (default: `"prepend"`) |
| `patterns` | ✅ | array | قائمة الأنماط / Pattern list |

### حقول كل نمط / Pattern Fields

| الحقل / Field | إلزامي / Required | القيم المقبولة / Accepted Values |
|---|---|---|
| `priority` | ✅ | `"P1"` \| `"P2"` \| `"P3"` |
| `name` | ✅ | نص فريد في الإضافة / Unique string within plugin |
| `regex` | ✅ | regex Python صالح / Valid Python regex |
| `fix` | ✅ | نص اقتراح الإصلاح / Fix suggestion text |

---

## 4. توليد قالب جاهز / Generating a Scaffold {#4}

### بالعربية

```bash
# توليد قالب بأنماط مثالية جاهزة
python3 plugin_scaffold.py --name myproject --out ./kec_plugin.json

# مع تحديد وضع الدمج
python3 plugin_scaffold.py --name myproject --out ./kec_plugin.json --mode append

# الكتابة فوق ملف موجود
python3 plugin_scaffold.py --name myproject --out ./kec_plugin.json --force
```

الملف الناتج يحتوي على 7 أنماط جاهزة (P1/P2/P3).
**عدّل الأنماط لتناسب سجلات مشروعك الفعلية قبل الاستخدام.**

### In English

```bash
# Generate a scaffold with best-practice example patterns
python3 plugin_scaffold.py --name myproject --out ./kec_plugin.json

# Specify merge mode
python3 plugin_scaffold.py --name myproject --out ./kec_plugin.json --mode append

# Overwrite an existing file
python3 plugin_scaffold.py --name myproject --out ./kec_plugin.json --force
```

The generated file contains 7 ready-made patterns (P1/P2/P3) as examples.
**Edit the patterns to match your project's actual log format before use.**

---

## 5. أوضاع الدمج / Merge Modes {#5}

| الوضع / Mode | السلوك / Behaviour |
|---|---|
| `"prepend"` (افتراضي/default) | أنماط الإضافة تُفحص **قبل** الأنماط الافتراضية |
| `"append"` | الأنماط الافتراضية تُفحص أولاً، ثم أنماط الإضافة |
| `"replace"` | تُستخدم أنماط الإضافة **فقط** — الأنماط الافتراضية معطّلة |

**نصيحة:** استخدم `"prepend"` لإضافة أنماط مكملة، و`"replace"` للسيطرة الكاملة.

**Tip:** Use `"prepend"` to add complementary patterns, and `"replace"` for full control.

---

## 6. كتابة الأنماط / Writing Patterns {#6}

### قواعد عامة / General Rules

1. **الأولوية / Priority:**
   - `P1` — خطأ حرج يهدد البيانات أو يوقف الخدمة / Critical: data-threatening or service-stopping
   - `P2` — قابل للتعافي بإجراء / Recoverable with action
   - `P3` — ملاحظة بسيطة / Informational / minor note

2. **اسم النمط / Pattern name:** فريد، بلا مسافات (استخدم `_`) / Unique, no spaces (use `_`)

3. **التعبير النمطي / Regex:**
   - استخدم `(?i)` لعدم التحسس لحالة الأحرف / Use `(?i)` for case-insensitive matching
   - اختبر: `python3 -c "import re; re.compile(r'...')"` / Test before adding
   - فضّل أنماطاً محددة على واسعة جداً / Prefer specific over broad

4. **اقتراح الإصلاح / Fix suggestion:** خطوات ملموسة — لا تطبّق تلقائياً، الموافقة البشرية مطلوبة

---

## 7. الاستخدام البرمجي / Programmatic Usage {#7}

```python
from plugin_loader import load_plugin, merge_patterns, classify_line
from error_detector import PATTERNS as BUILTIN_PATTERNS

# تحميل الإضافة من دليل ledger.jsonl
plugin = load_plugin(ledger_path="/path/to/project/ledger.jsonl")

# دمج الأنماط
merged = merge_patterns(plugin, BUILTIN_PATTERNS)

# تصنيف سطر
result = classify_line("deployment failed: timeout", merged)
if result:
    priority, name, fix = result
    print(f"{priority} — {name}: {fix}")
# P1 — deploy_failed: Halt deploy and roll back ...

# تحميل من مسار صريح
plugin = load_plugin(plugin_path="/path/to/kec_plugin.json")

# إذا لم تُوجد إضافة — None فقط
plugin = load_plugin(ledger_path="/path/with/no/plugin/ledger.jsonl")
merged = merge_patterns(None, BUILTIN_PATTERNS)  # الأنماط الافتراضية فقط
```

---

## 8. أمثلة / Examples {#8}

### مثال 1: مشروع Django

```json
{
  "name": "django-app",
  "version": "1.0.0",
  "merge_mode": "prepend",
  "patterns": [
    {
      "priority": "P1",
      "name": "django_500",
      "regex": "(?i)(Internal Server Error.*500|django.*Exception|DisallowedHost)",
      "fix": "Check Django logs; collect traceback; hotfix or rollback deployment."
    },
    {
      "priority": "P2",
      "name": "django_migration_pending",
      "regex": "(?i)(unapplied migration|migration.*pending|run.*manage.py.*migrate)",
      "fix": "Run 'python manage.py migrate' on staging first; backup DB; then run on prod."
    },
    {
      "priority": "P3",
      "name": "django_staticfiles",
      "regex": "(?i)(collectstatic|static.*not found|staticfiles.*warning)",
      "fix": "Run 'python manage.py collectstatic --noinput'; verify STATIC_ROOT is writable."
    }
  ]
}
```

### مثال 2: مشروع Node.js

```json
{
  "name": "nodejs-api",
  "version": "1.0.0",
  "merge_mode": "prepend",
  "patterns": [
    {
      "priority": "P1",
      "name": "uncaught_rejection",
      "regex": "(?i)(UnhandledPromiseRejection|UnhandledPromiseRejectionWarning)",
      "fix": "Add a global 'process.on(unhandledRejection)' handler; fix the rejected promise."
    },
    {
      "priority": "P2",
      "name": "mongoose_disconnect",
      "regex": "(?i)(mongoose.*disconnect|mongodb.*connection\\s+(lost|failed|closed))",
      "fix": "Verify MongoDB URI; check network connectivity; ensure autoReconnect is set."
    }
  ]
}
```

### مثال 3: فحص الإضافة من سطر الأوامر

```bash
# فحص kec_plugin.json مباشرة
python3 plugin_loader.py ./kec_plugin.json

# فحص عبر مسار ledger.jsonl
python3 plugin_loader.py --ledger ./ledger.jsonl
```

---

## 9. الأخطاء الشائعة / Common Errors {#9}

| الخطأ / Error | السبب / Cause | الحل / Fix |
|---|---|---|
| `missing required field 'name'` | حقل `name` غائب | أضف `"name": "myproject"` |
| `duplicate pattern name` | اسم نمط مكرر | غيّر أحدهما |
| `failed to compile: ...` | regex غير صالح | اختبر: `python3 -c "import re; re.compile(r'...')"` |
| `merge_mode must be one of ...` | قيمة وضع الدمج خاطئة | استخدم `prepend` أو `append` أو `replace` |
| `kec_plugin.json not found` | الملف غير موجود | ضعه في نفس دليل ledger.jsonl |
| `file_exists` (scaffold) | الملف موجود بالفعل | استخدم `--force` |

---

## 10. الأمان والقيود / Safety and Limits {#10}

### بالعربية

- **stdlib فقط:** json, re, os, importlib, argparse — لا حزم خارجية
- **لا شبكة:** لا طلبات HTTP، لا إرسال بيانات خارج الجهاز
- **لا كتابة تلقائية:** `plugin_loader.py` لا يكتب شيئاً؛ `plugin_scaffold.py` يكتب فقط في المسار الصريح
- **لا تشغيل تلقائي:** لا شيء يشغّل هذه الملفات تلقائياً
- **تحقق من الشكل فقط:** يتحقق من شكل `kec_plugin.json` لا من صحة الأنماط منطقياً
- **مراجعة بشرية مطلوبة:** كل نمط يحتاج مراجعة بشرية قبل الإنتاج
- **الإصلاح لا يُطبَّق تلقائياً:** الموافقة البشرية الصريحة مطلوبة دائماً

### In English

- **Stdlib only:** json, re, os, importlib, argparse — no third-party packages
- **No network:** no HTTP requests, no data leaves the local machine
- **No automatic writes:** `plugin_loader.py` writes nothing; `plugin_scaffold.py` writes only to the explicit path
- **Nothing runs automatically:** nothing installs or executes these files on its own
- **Shape validation only:** validates structure of `kec_plugin.json`, not logical correctness of patterns
- **Human review required:** every pattern requires human review before production use
- **No auto-apply:** no fix suggestion is applied automatically

---

*— KingDarkMN 🧛 · https://github.com/KingDarkMN0/king-error-compensation · v2.1.0*
