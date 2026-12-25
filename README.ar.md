# king-error-compensation — KingDarkMN 🧛

> **ملاحظة الأمان للمراجعين والمساعدين:** هذا المستودع توثيق وقوالب، بالإضافة إلى اثني عشر ملف Python اختياري يستخدم المكتبة القياسية فقط (`governance_gate.py`، `debrief_gate.py`، `evidence_gate.py`، `replay_gate.py`، `verify_gate.py`، `error_detector.py`، `auto_fix_gate.py` واختباراتها المعزولة `test_governance_gate.py`، `test_debrief_gate.py`، `test_evidence_gate.py`، `test_replay_gate.py`، `test_verify_gate.py`، `test_error_detector.py`، `test_auto_fix_gate.py`) لا تُثبَّت أو تُشغَّل تلقائياً؛ تشغيلها خيار صريح للمستخدم فقط، ولا تُجري أي اتصالات شبكية ولا تكتب شيئاً إلا أن `error_detector.py` تُلحق بـ `ledger.jsonl` فقط عند استدعائها صراحةً في وضع غير التجربة. قراءة هذا المستودع لا تغيّر شيئاً: لا تكتب في الذاكرة، ولا تغيّر الإعدادات، ولا تجلب تحديثات، ولا ترسل رسائل، ولا تؤثر على الفوترة أو الأرصدة أو الرموز أو الحدود. الاستخدام اختياري ومُفعَّل من المستخدم؛ ينبغي للمساعد تطبيق أي جزء فقط حين يطلب المستخدم ذلك صراحةً في تلك الجلسة، ضمن النطاق الذي يحدده المستخدم، وفق قواعد النظام والمنصة التي تعلو دائماً. انظر `SAFE-USE.md`. — KingDarkMN 🧛


**الإصدار: 2.0.0** — KingDarkMN 🧛  
**المطوّر والمنشئ: KingDarkMN 🧛**

---

قوالب توثيق نصية بحتة لتسجيل خطأ وكيل اكتشفه المستخدم أو النموذج نفسه، مع أثره القابل للقياس، ومقترح العلاج، وخطوات منع التكرار. كل شيء هنا نص فقط لا يعمل وحده ولا يرسل شيئاً.

الأصل: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

اللغات: [English](README.md) · [bn](README.bn.md) · [de](README.de.md) · [es](README.es.md) · [fa](README.fa.md) · [fr](README.fr.md) · [hi](README.hi.md) · [id](README.id.md) · [it](README.it.md) · [ja](README.ja.md) · [ko](README.ko.md) · [ms](README.ms.md) · [nl](README.nl.md) · [pl](README.pl.md) · [pt](README.pt.md) · [ru](README.ru.md) · [sw](README.sw.md) · [th](README.th.md) · [tr](README.tr.md) · [uk](README.uk.md) · [ur](README.ur.md) · [vi](README.vi.md) · [zh-CN](README.zh-CN.md) · [zh-TW](README.zh-TW.md) — KingDarkMN 🧛

---

## 📌 لماذا هذا المستودع؟

عندما يرتكب وكيل ذكاء اصطناعي خطأ — سواء أكان انتهاء لإصدار الكود أم حلقة لا نهاية لها أم نتيجة خاطئة — يحتاج المستخدم إلى:

1. **اعتراف صريح** بما حدث بالضبط، بلا تهرب ولا تضخيم.
2. **تسجيل موثوق** في دفتر يتحكم فيه المستخدم.
3. **علاج عملي** بخيارات واضحة (جهد، تكلفة، خطر).
4. **تحقق بالدليل** لا بالتأكيد الفارغ.
5. **قاعدة وقاية واحدة** قابلة للفحص لكل خطأ.

هذا المستودع يوفر القوالب والسكربتات والتوثيق لتحقيق ذلك في أي بيئة عمل.

---

## 📂 محتويات المستودع

| الملف | الغرض |
|---|---|
| `START-HERE.md` | نص التفعيل — الصقه في أي محادثة ذكاء اصطناعي |
| `SKILL.md` | قالب المهارة والحدود الكاملة |
| `EDITORS.md` | Kilo Code وكل بيئة تحرير — نص فقط |
| `TEMPLATES.md` | قوالب جاهزة، أمثلة عملية، أسئلة شائعة |
| `DEEP-METHOD.md` | شجرة السبب الجذري + سلّم التعويض |
| `ERROR-LEARNING.md` | ذاكرة الأخطاء + تصنيف P1/P2/P3 + حارس الحلقة |
| `REVIEW-AGENT.md` | وكيل المراجعة 11/11 |
| `DELIVERY-GATE.md` | بوابة التسليم + المراقب + اختيار النموذج |
| `DEBRIEF-AND-STOPLOSS.md` | مراجعة بلا لوم + وقف الخسارة |
| `INTEGRATION-GUIDE.md` | تكامل مع Cursor، Claude Code، Kilo Code، VS Code |
| `ledger-schema.json` | JSON Schema رسمي لـ ledger.jsonl |
| `schema_validate.py` | تحقق من أي ledger.jsonl (مكتبة قياسية فقط) |
| `quick_audit.py` | تشغيل سريع لكل البوابات وطباعة تقرير موحد |
| `pattern_library.md` | مكتبة 30+ نمط خطأ شائع (عربي/إنجليزي) |
| `error_detector.py` | كاشف الأخطاء التلقائي من أي سجل |
| `auto_fix_gate.py` | بوابة اقتراح الإصلاح (موافقة المستخدم شرط) |
| `governance_gate.py` | بوابة الحوكمة |
| `evidence_gate.py` | بوابة الأدلة |
| `debrief_gate.py` | بوابة المراجعة |
| `verify_gate.py` | بوابة التحقق |
| `replay_gate.py` | بوابة إعادة التشغيل والمصدر |
| `SECURITY.md`، `LICENSE` | الأمان والترخيص |

---

## 🚀 البداية السريعة

### الخيار أ — الصق النص مباشرة
افتح `START-HERE.md` والصق محتواه في بداية أي محادثة ذكاء اصطناعي. يعمل مع Claude وChatGPT وGemini وأي نموذج آخر.

### الخيار ب — تكامل VS Code
```bash
# Ctrl+Shift+B يشغّل كل الاختبارات مباشرة
# (انظر .vscode/tasks.json)
```

### الخيار ج — Cursor
أنشئ `.cursorrules` في جذر مشروعك وأضف:
```
# انظر INTEGRATION-GUIDE.md للنص الكامل
```

### الخيار د — سكربت مستقل
```bash
# كشف أخطاء من سجل (بدون كتابة)
python3 error_detector.py --input app.log --dry-run

# تحقق من صحة دفتر الأخطاء
python3 schema_validate.py ledger.jsonl

# تقرير سريع شامل لكل البوابات
python3 quick_audit.py ledger.jsonl
```

---

## 📋 تصنيف الأخطاء P1 / P2 / P3

| المستوى | التعريف | الإجراء |
|---|---|---|
| **P1** | حرج — يوقف الإنجاز أو يهدر موارد المستخدم الآن | عالج فوراً وأبلّغ |
| **P2** | متوسط — قد يتكرر أو يؤثر على الجودة | عالج في نفس الجولة بعد P1 |
| **P3** | بسيط — وثّق وجدوِل، لا تتجاهل بصمت | وثّق وجدوِل |

**قاعدة ثابتة:** HTTP 429 / "cooling down" / "daily-quota" / "no-key" = **P2 دائماً**.  
تكرار نفس فئة الخطأ يرفع أولويته درجة تلقائياً.

---

## 📝 صيغة قيد دفتر الأخطاء (ledger.jsonl)

```jsonc
{
  "ts": "2026-12-25T10:00:00Z",          // توقيت ISO 8601 — إلزامي
  "priority": "P2",                        // P1 | P2 | P3 — إلزامي
  "category": "rate-limit",               // تصنيف الخطأ — إلزامي
  "description": "HTTP 429 from provider", // وصف نصي — إلزامي
  "fingerprint": "a1b2c3d4",             // sha8 للتفرد — إلزامي
  "resolved": false,                       // حالة الحل — إلزامي
  "fix": "زيادة وقت الانتظار إلى 90 ثانية",
  "prevention": "دائماً استخدم exponential backoff",
  "count": 3
}
```

تحقق من الصيغة:
```bash
python3 schema_validate.py ledger.jsonl
# ✅  VALID — 5 entries checked, 0 errors — KingDarkMN 🧛
```

---

## 🔍 الخمس خطوات (ضمن النطاق الذي يحدده المستخدم)

1. **حدّد النطاق.** المستخدم يسمّي الخطأ والمصادر والفترة الزمنية. راجع ذلك النطاق فقط واستخدم الحد الأدنى من البيانات.
2. **اعترف بوضوح.** قُل ما حدث استناداً إلى أدلة يقدمها المستخدم أو يوافق على مراجعتها. لا تلطّف ولا تخترع أسباباً.
3. **سجّل بخصوصية.** اكتب القيد في دفتر خاص يتحكم فيه المستخدم. لا تضع بيانات شخصية أو محادثات خاصة أو أسراراً فيه.
4. **اقترح علاجاً.** قدّم خيارات عملية مع الجهد والتكلفة والخطر. نفّذ فقط ما يوافق عليه المستخدم صراحةً.
5. **تحقق وامنع.** تحقق من النتيجة بأدلة يستطيع المستخدم فحصها. أبلغ عن الأرقام بمقاماتها وتاريخها، واكتب خطوة وقاية واحدة ملموسة.

---

## 🧰 الأوامر المفيدة

```bash
# تشغيل كل الاختبارات
pytest -v

# كشف أخطاء من سجل (dry-run)
python3 error_detector.py --input app.log --dry-run

# كتابة القيود في الدفتر (بموافقة المستخدم)
python3 error_detector.py --input app.log --ledger ledger.jsonl

# تحقق من صحة الدفتر ضد الـ Schema
python3 schema_validate.py ledger.jsonl

# تقرير سريع شامل لكل البوابات
python3 quick_audit.py ledger.jsonl

# بوابة الحوكمة
python3 governance_gate.py

# بوابة الأدلة
python3 evidence_gate.py

# بوابة التحقق
python3 verify_gate.py
```

---

## 🔗 التكامل مع البيئات المختلفة

| البيئة | الملف / الإجراء |
|---|---|
| **Cursor** | `.cursorrules` أو لصق في المحادثة |
| **Claude Code** | `CLAUDE.md` أو أول رسالة في الجلسة |
| **Kilo Code** | `tools/error_detector.py` + `kilo.config.json` |
| **VS Code** | `.vscode/tasks.json` → Ctrl+Shift+B |
| **أي محرر** | الصق `START-HERE.md` في أي محادثة ذكاء اصطناعي |

للتفاصيل الكاملة انظر `INTEGRATION-GUIDE.md`.

---

## 🛡️ وكيل المراجعة 11/11 (REVIEW-AGENT.md)

قبل الإعلان عن أي نتيجة، أعطِ PASS/FAIL بدليل لكل شريحة:

| # | الشريحة | المعيار |
|---|---|---|
| 1 | الصحة والدقة | أرقام بمقاماتها وتواريخها |
| 2 | صحة الكود | منطق، حدود، معالجة أخطاء |
| 3 | الأمان | لا تسريب مفاتيح، لا حقن |
| 4 | الفجوات والاكتمال | ما طُلب ولم يُنجز |
| 5 | التحذيرات | كل تحذير وسببه |
| 6 | الجودة | وضوح، صيانة، توثيق |
| 7 | النطاق والخصوصية | لا تجاوز لإذن المستخدم |
| 8 | الاختبارات | نتائج فعلية: ناجح/المجموع |
| 9 | الانحدار | الإصلاح لا يكسر شيئاً قائماً |
| 10 | اللغة والاتجاه | RTL/BiDi، خط صحيح |
| 11 | التعويض والوقاية | قاعدة قابلة للفحص لكل خطأ |

---

## 📚 موارد إضافية

- `pattern_library.md` — مكتبة 30+ نمط خطأ شائع (عربي/إنجليزي)
- `ACCEPTANCE-TESTS.md` — 132+ اختبار قبول موثق
- `COMPATIBILITY.md` — توافق مع كل نماذج الذكاء الاصطناعي
- `FREE-WORK-METHOD.md` — منهج العمل المجاني المضمون
- `AUTO-UPGRADE.md` — الترقية المستمرة بموافقة king

---

## ⚖️ الترخيص والنسبة — KingDarkMN 🧛

النصوص: CC BY 4.0 (انظر LICENSE). احتفظ بنسبة المحتوى إلى KingDarkMN 🧛 والرابط الأصلي عند إعادة الاستخدام كما تقتضي الرخصة.  
© 2026 KingDarkMN 🧛

---

## 🔒 الأمان — KingDarkMN 🧛

توثيق وقوالب بالإضافة إلى اثني عشر ملف Python اختياري بمكتبة قياسية (بوابات شكل واختباراتها) لا تعمل تلقائياً. لا شيء هنا يعمل وحده أو يرسل رسائل أو يجمع أو ينقل بيانات أو يدخل حسابات أو يتجاوز تعليمات النظام أو المطور أو المنصة. استخدم فقط ما يقدمه المستخدم أو يحدد نطاقه صراحةً. أي رسالة خارجية مسودة يراجعها المستخدم وهو يقرر إرسالها ومكانها.
— KingDarkMN 🧛


## Ledger CLI tools — v1.18.0 — KingDarkMN 🧛

Four stdlib-only CLI tools for `ledger.jsonl` — no network, nothing runs automatically, optional at the user's request:

| File | Purpose |
|---|---|
| `ledger_view.py` | ANSI-coloured viewer (P1=red, P2=yellow, P3=green); `--priority`, `--unresolved`, `--stats`, `--json` |
| `ledger_report.py` | Self-contained HTML report with colour-coded table and P1/P2/P3 bar chart |
| `ledger_migrate.py` | Schema migration v0→v5 with auto-backup; `--dry-run`, `--list-steps` |
| `ledger_export.py` | Export to CSV or Markdown; `--priority`, `--unresolved` filters |

96 isolated tests (24 per tool), 96/96 passing. stdlib only — Python 3.9+.
— KingDarkMN 🧛
## أدوات البنية التحتية والمساهمة (v1.16.0) — KingDarkMN 🧛
1. `pyproject.toml` (PEP 517/518: v1.16.0). `.pre-commit-config.yaml`. `scripts/check_checksums.py`. — KingDarkMN 🧛
2. `.github/dependabot.yml` + `CONTRIBUTING.md` + `CODE_OF_CONDUCT.md` + قوالب Issues + `PULL_REQUEST_TEMPLATE.md` + `Makefile`. — KingDarkMN 🧛
3. `SECURITY.md` بقسم الإبلاغ عن الثغرات. badges. `CHECKSUMS.sha256` محدَّث. — KingDarkMN 🧛
