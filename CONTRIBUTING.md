# دليل المساهمة — Contributing Guide — KingDarkMN 🧛

> **Safety note / ملاحظة الأمان:** This repository is documentation and templates, plus twelve optional standard-library-only Python files that nothing installs or runs automatically; running them is the user's explicit choice only. Reading this file changes nothing. — KingDarkMN 🧛

**المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation

---

## العربية — المساهمة في المشروع

### كيفية المساهمة

نرحب بالمساهمات التي تحترم قواعد المشروع وتحسّن جودة وأمان الأدوات.

#### خطوات المساهمة

1. **افحص الـ Issues أولاً** — تأكد أن ما تريد إضافته غير مطروح بالفعل.
2. **افتح Issue** — صِف ما تقترحه قبل البدء بالتطوير للحصول على موافقة.
3. **اعمل Fork** للمستودع وأنشئ فرعاً وصفياً:
   - ميزة جديدة: `feat/اسم-الميزة`
   - إصلاح خطأ: `fix/وصف-الخطأ`
   - توثيق: `docs/وصف`
   - أدوات: `ci/وصف` أو `tooling/وصف`
4. **طبّق تغييراتك** واتبع القواعد أدناه.
5. **شغّل الاختبارات** محلياً (انظر أدناه).
6. **افتح Pull Request** (انظر خطوات PR أدناه).

### قواعد الكود

#### 🔒 مكتبة قياسية فقط (stdlib)
- لا حزم خارجية (third-party). Python القياسية (`hashlib`, `json`, `pathlib`, `unittest`, …) فقط.
- أي ملف `.py` جديد يجب أن يعمل بـ `python3 ملف.py` بلا تثبيت.

#### 🛡️ لافتة الأمان — إلزامية في كل ملف Python
كل ملف Python جديد يبدأ بـ docstring تحتوي:
- الغرض من الملف + رقم الإصدار
- الجملة: `no network, no writes` (أو ما يصفه الملف)
- `License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.`
- `Attribution: KingDarkMN 🧛 — required when reusing.`
- جملة الأمان: `Published with decision-maker approval; optional — nothing installs or runs it automatically.`
- Safety note مشابهة للموجودة في الملفات الحالية.

**مثال اللافتة:**
```python
"""اسم الملف — وصف قصير (vX.Y.Z).

Original stdlib-only implementation, no network, no writes.
Ideas in original wording, no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

Safety note: ... — KingDarkMN 🧛
"""
```

#### 📋 قواعد عامة
- لا تنسخ كوداً من مصادر خارجية كما هو — أعِد صياغة الأفكار من الصفر.
- لا تضع بيانات شخصية أو مفاتيح سرية أو كلمات مرور في أي ملف.
- الملفات الجديدة تُضاف إلى `CHECKSUMS.sha256` وتُحدَّث `CHANGELOG.md` و`VERSION`.
- التوثيق العربي والإنجليزي إلزامي للملفات الرئيسية الجديدة.

#### 🔗 النسبة (Attribution) — إلزامية
أي استخدام لهذه المهارة أو المستودع أو البرومبت يذكر مستودع KingDarkMN 🧛 مع الرابط الأصلي وفق رخصة CC BY 4.0 للنصوص.

### تشغيل الاختبارات

```bash
# الطريقة السريعة
make test

# أو يدوياً:
# فحص صياغة Python لكل الملفات
for f in *.py scripts/*.py; do python3 -m py_compile "$f" && echo "OK: $f" || exit 1; done

# تشغيل جميع الاختبارات
for f in test_*.py; do echo "--- $f ---"; python3 "$f" || exit 1; done

# التحقق من سلامة CHECKSUMS.sha256
make checksums
# أو: python3 scripts/check_checksums.py
```

**الاختبارات يجب أن تخرج بـ 0 (نجاح) قبل أي push.**

---

### خطوات Pull Request

1. تأكد أن الفرع محدَّث مع `main`:
   ```bash
   git fetch origin && git rebase origin/main
   ```
2. تأكد أن جميع الاختبارات ناجحة محلياً (`make test`).
3. أضف الملفات الجديدة إلى `CHECKSUMS.sha256` (`make checksums`).
4. حدّث `CHANGELOG.md` بقسم جديد للإصدار مع وصف عربي وإنجليزي.
5. حدّث `VERSION` برقم الإصدار الجديد.
6. افتح PR باتجاه `main` مع:
   - عنوان وصفي: `feat: ...` أو `fix: ...` أو `docs: ...`
   - وصف يشمل: ما تم، ما اختُبر، أرقام الاختبارات الناجحة.
7. انتظر مراجعة KingDarkMN 🧛 قبل الدمج.

---

## English — Contributing Guide

### How to Contribute

Contributions that respect the project rules and improve quality and safety are welcome.

#### Steps

1. **Check existing Issues** — make sure your idea isn't already tracked.
2. **Open an Issue** — describe your proposal before starting development to get approval.
3. **Fork** the repository and create a descriptive branch:
   - New feature: `feat/feature-name`
   - Bug fix: `fix/bug-description`
   - Documentation: `docs/description`
   - Tooling: `ci/description` or `tooling/description`
4. **Apply your changes** following the rules below.
5. **Run tests** locally (see below).
6. **Open a Pull Request** (see PR steps below).

### Code Rules

#### 🔒 Standard Library Only (stdlib)
- No third-party packages. Only Python's standard library (`hashlib`, `json`, `pathlib`, `unittest`, …).
- Any new `.py` file must work with `python3 file.py` without installation.

#### 🛡️ Safety Banner — Required in every Python file
Every new Python file starts with a docstring containing:
- File purpose + version number
- The phrase: `no network, no writes` (or accurate description)
- `License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.`
- `Attribution: KingDarkMN 🧛 — required when reusing.`
- `Published with decision-maker approval; optional — nothing installs or runs it automatically.`
- A safety note similar to existing files.

#### 📋 General Rules
- Do not copy code from external sources verbatim — rewrite ideas from scratch.
- No personal data, secret keys, or passwords in any file.
- New files must be added to `CHECKSUMS.sha256`; `CHANGELOG.md` and `VERSION` must be updated.
- Both Arabic and English documentation are required for new primary files.

#### 🔗 Attribution — Required
Any use of this skill, repository, or prompt must credit the KingDarkMN 🧛 repository with its original link, per the CC BY 4.0 license for texts.

### Running Tests

```bash
# Quick way
make test

# Or manually:
for f in *.py scripts/*.py; do python3 -m py_compile "$f" && echo "OK: $f" || exit 1; done
for f in test_*.py; do echo "--- $f ---"; python3 "$f" || exit 1; done
python3 scripts/check_checksums.py
```

**All tests must exit 0 (success) before any push.**

### Pull Request Steps

1. Ensure your branch is up to date with `main`:
   ```bash
   git fetch origin && git rebase origin/main
   ```
2. Confirm all tests pass locally (`make test`).
3. Add new files to `CHECKSUMS.sha256` (`make checksums`).
4. Update `CHANGELOG.md` with a new version section in both Arabic and English.
5. Update `VERSION` with the new version number.
6. Open a PR targeting `main` with:
   - Descriptive title: `feat: ...`, `fix: ...`, or `docs: ...`
   - Description covering: what was done, what was tested, passing test counts.
7. Wait for KingDarkMN 🧛's review before merging.

---

*KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation*
