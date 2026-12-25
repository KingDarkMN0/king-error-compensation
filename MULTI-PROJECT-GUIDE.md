# دليل دعم مشاريع متعددة — Multi-Project Support Guide
## king-error-compensation v2.3.0 — KingDarkMN 🧛

> **ملاحظة الأمان / Safety note:** لا يُشغَّل شيء تلقائياً. الاستخدام باختيار المستخدم فقط، بلا شبكة، بلا كتابة خارج `~/.kec/registry.json` وملفات HTML المحدَّدة. مكتبة قياسية Python فقط. Nothing runs automatically; stdlib only, no network, no writes outside `~/.kec/registry.json` and designated HTML output files.
> — KingDarkMN 🧛

---

## العربية — Arabic

### نظرة عامة

تُتيح ميزة **Multi-Project Support** تسجيل ملفات `ledger.jsonl` لعدة مشاريع في سجل مركزي `~/.kec/registry.json`، ثم تدقيق الأخطاء وتوليد تقرير HTML موحَّد مقارِن بين المشاريع.

### الملفات الجديدة

| الملف | الغرض |
|---|---|
| `project_registry.py` | سجل المشاريع — إضافة/عرض/حذف/تدقيق |
| `multi_report.py` | توليد تقرير HTML موحَّد |
| `test_project_registry.py` | اختبارات معزولة (28/28) |
| `test_multi_report.py` | اختبارات معزولة (34/34) |

### متطلبات التشغيل

- Python 3.9 أو أحدث — مكتبة قياسية فقط

### البدء السريع

#### 1. تسجيل مشروع

```bash
python3 project_registry.py add --name myapp --ledger /path/to/ledger.jsonl
```

**المخرج:**
```json
{"status": "added", "project": {"name": "myapp", "ledger": "/path/to/ledger.jsonl", "added_at": "2026-12-25T00:00:00Z"}}
```

#### 2. عرض المشاريع

```bash
python3 project_registry.py list
```

#### 3. تدقيق كل المشاريع

```bash
python3 project_registry.py audit
```

```json
{"projects": {"myapp": {"counts": {"P1": 2, "P2": 1, "P3": 0, "total": 3}, "unresolved": 2}}, "totals": {"P1": 2, "P2": 1, "P3": 0, "total": 3}}
```

#### 4. تقرير HTML موحَّد

```bash
python3 multi_report.py --output report.html
```

افتح `report.html` في المتصفح:
- جدول مقارنة P1/P2/P3 مع أشرطة تقدم
- تفاصيل كل إدخال (الفئة، الوصف، الإصلاح، حالة الحل)
- أعداد إجمالية مجمَّعة

#### 5. حذف مشروع

```bash
python3 project_registry.py remove --name myapp
```

#### 6. تخصيص مسار السجل

```bash
python3 project_registry.py --registry /custom/registry.json list
python3 multi_report.py --registry /custom/registry.json --output out.html
```

### تصنيف الأخطاء

| الأولوية | المعنى | الإجراء |
|---|---|---|
| **P1** | جسيم — يوقف الإنجاز | يُعالَج فوراً |
| **P2** | متوسط — قد يتكرر | يُعالَج بعد P1 |
| **P3** | بسيط | يُجدوَل |

### تشغيل الاختبارات

```bash
python3 test_project_registry.py   # 28/28
python3 test_multi_report.py       # 34/34
```

### بنية registry.json

```json
{
  "version": "2.3.0",
  "projects": {
    "myapp": {
      "name": "myapp",
      "ledger": "/absolute/path/to/ledger.jsonl",
      "added_at": "2026-12-25T00:00:00Z",
      "updated_at": "2026-12-25T00:00:00Z"
    }
  }
}
```

### ملاحظات الأمان

- لا اتصال شبكي. لا كتابة تلقائية. `audit` يقرأ فقط. مراجعة بشرية مطلوبة لأي قرار P1.

---

## English

### Overview

**Multi-Project Support** registers `ledger.jsonl` files from multiple projects in `~/.kec/registry.json`, then audits errors and generates a unified HTML comparison report across all projects.

### New Files

| File | Purpose |
|---|---|
| `project_registry.py` | Project registry — add / list / remove / audit |
| `multi_report.py` | Unified HTML report generator |
| `test_project_registry.py` | Isolated tests (28/28) |
| `test_multi_report.py` | Isolated tests (34/34) |

### Requirements

Python 3.9+, standard library only — no extra installs.

### Quick Start

```bash
# Register a project
python3 project_registry.py add --name myapp --ledger /path/to/ledger.jsonl

# List registered projects
python3 project_registry.py list

# Audit all projects (P1/P2/P3 counts per project + totals)
python3 project_registry.py audit

# Generate unified HTML report
python3 multi_report.py --output report.html

# Remove a project
python3 project_registry.py remove --name myapp

# Custom registry path
python3 project_registry.py --registry /custom/registry.json list
python3 multi_report.py --registry /custom/registry.json --output out.html
```

### Priority Classification

| Priority | Meaning | Action |
|---|---|---|
| **P1** | Critical — blocks delivery | Fix immediately |
| **P2** | Medium — may recur | Fix after P1 |
| **P3** | Low | Schedule |

### Running Tests

```bash
python3 test_project_registry.py   # 28/28 expected
python3 test_multi_report.py       # 34/34 expected
```

### registry.json Structure

```json
{
  "version": "2.3.0",
  "projects": {
    "myapp": {
      "name": "myapp",
      "ledger": "/absolute/path/to/ledger.jsonl",
      "added_at": "2026-12-25T00:00:00Z",
      "updated_at": "2026-12-25T00:00:00Z"
    }
  }
}
```

### Safety Notes

- No network calls at any step.
- No automatic writes outside `registry.json` and the specified HTML output file.
- `audit` is read-only — never modifies `ledger.jsonl`.
- Human review required for any P1 decision.
- Python standard library only. Nothing runs automatically.

---

**KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation**
