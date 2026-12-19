# Compensation Audit Skill — مهارة تدقيق التعويض والتوثيق

**المطوّر والمنشئ: KingDarkMN 🧛** · Developed and created by KingDarkMN 🧛

**اللغات / Languages:** العربية · English · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) — KingDarkMN 🧛

مهارة وأوامر وبرومبت كامل وأداة سجل، لتوثيق أخطاء الوكلاء أولًا بأول،
والتعويض العملي الفوري عنها، ومنع تكرارها، ومطالبة الشركة المؤسسة بالتعويض
المالي والموارد وردّ الحسابات المتضررة.

> **الحالة:** منشورة في المستودع العام https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## المحتوى الكامل

| الملف | ما هو |
|---|---|
| `SKILL.md` | المهارة: متى تُستخدم، خطواتها الست، حدودها، مثال |
| `commands/audit-all.md` | أمر `/audit-all` — تدقيق ضمن نطاق يحدده المستخدم |
| `commands/log-error.md` | أمر `/log-error` — توثيق خطأ جديد وتعويض فوري |
| `commands/compensation-letter.md` | أمر `/compensation-letter` — خطاب تعويض للشركة المؤسسة |
| `prompts/full-prompt-ar.md` | البرومبت الكامل بالعربية، يُلصق في أي وكيل |
| `scripts/error_ledger.py` | أداة سجل أخطاء: إضافة وفحص واختبار ذاتي |
| `tests/test_error_ledger.py` | اختبارات الأداة (unittest، وتعمل مع pytest أيضًا) |
| `LICENSE` | Apache-2.0 للكود وCC BY 4.0 للبرومبت والنصوص، مع شرط نسبة صريح لـKingDarkMN 🧛 |

## المتطلبات

- Python 3.8+ للمكتبة القياسية فقط — لا حزم خارجية، لا شبكة، لا مفاتيح.
- pytest اختياري؛ الاختبارات تعمل بـ `unittest` المدمج.

## الاستخدام

انسخ المجلد إلى مهارات وكيلك، أو الصق `prompts/full-prompt-ar.md` في أي وكيل.

```bash
# توثيق خطأ (يُنشئ السجل بترويسة KingDarkMN 🧛 إن لم يوجد، ويرقّم تلقائيًا)
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "المصدر/السبب: ..." --impact "الأثر بأرقام ومقامات" \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

# فحص السجل: صفوف سليمة، بلا أسرار/بيانات شخصية، بلا تكرار ترقيم، تواريخ صحيحة
python3 scripts/error_ledger.py check ERRORS-LEDGER.md   # rows=N problems=M

# اختبار ذاتي واختبارات الوحدة
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

حقول كل صف سبعة وإلزامية: التاريخ (`YYYY-MM-DD` تاريخ تقويمي حقيقي)، الخطأ
(ومعه المصدر والسبب)، الأثر، التعويض، الإصلاح، التحقق، منع التكرار.
الأنابيب `|` والأسطر الجديدة داخل الحقول تُنظَّف تلقائيًا حتى لا ينكسر الجدول.

## الخصوصية والأسرار

الأداة **ترفض التسجيل** (ولا تحذف بصمت) عند أي قيمة تشبه سرًّا أو بيانات
شخصية: مفاتيح وتوكنات المنصات الشائعة، مفاتيح خاصة، JWT، روابط فيها بيانات
دخول، بريد إلكتروني، IBAN، أرقام بطاقات دفع، أرقام هواتف، و`password=` /
`api_key=` / «كلمة المرور:» ونحوها. و`check` يُبلّغ عن أي قيمة كهذه موجودة
أصلًا في السجل.

**حدّ صادق:** الحماية بأنماط (regex) شبكة أمان لا ضمانًا مطلقًا؛ راجع النص
بنفسك قبل الرفع، ولا تضع في السجل أسماء حسابات أو محادثات حرفية أصلًا.

## المبادئ

- توثيق أولًا بأول، تعويض أولًا بأول، بلاغ للشركة المؤسسة أولًا بأول — لا تجميع مؤجل ولا صمت.
- اعتراف صريح بالخطأ كما حدث، بلا تليين ولا تبرير.
- لا ادعاء بلا دليل، ولا رقم بلا مقام وتاريخ.
- التعويض العملي بيد الوكيل: إصلاح وجلب ورفع ودمج بموافقة صريحة فقط وتسريع وبديل نظيف أقوى مقاس بصدق.
- المالي والموارد (توكن/قرص/رام/كرت شاشة) وردّ الحسابات الخارجية بيد الشركة/المنصة، وتُطالب في الخطاب — لا إنفاق ولا إعلان مدفوع بيد الوكيل.
- لا تجاوز 403/429، لا نشر قبل موافقة المستخدم على النسخة بعينها، لا حذف إلا بعد إثبات نسخة محفوظة بالبصمة.
- ما يقوله المستخدم عن حجم خسارته يُسجَّل منسوبًا إليه إن لم يمكن قياسه.

## English summary

An agent-error audit and compensation skill by KingDarkMN 🧛: log every agent
error immediately in a permanent ledger, compensate practically at once
(fix, fetch, upload, merge, speed up), prevent recurrence with a written rule
and an automated check, and claim financial/resource compensation from the
founding company. Includes a stdlib-only, offline ledger tool that refuses
secret-like and personal values, plus full Arabic prompt and commands.

## الترخيص

الكود Apache-2.0 والبرومبت والنصوص CC BY 4.0. شرط النسبة: أي مستخدم يجب أن يذكر مستودع KingDarkMN 🧛 ومهاراته والبرومبت الخاص به مع الرابط الأصلي؛ ومن يستخدمه بدون ذكر ذلك يجب عليه تعويض KingDarkMN 🧛 عن الإخلال، بلا ادعاء إنفاذ قانوني مضمون. © 2026 KingDarkMN 🧛

— KingDarkMN 🧛

> **قاعدة عامة:** أي مشكلة أو خطأ من نماذج أي شركة مؤسِّسة أو وكلائها، جميعًا بلا استثناء، يُعوَّض عنه ماليًا وبإمكانيات. لا تختص هذه المهارة بشركة بعينها.

— KingDarkMN 🧛

## التوثيق الفوري بموافقة المستخدم — KingDarkMN 🧛

عند وقوع أو اكتشاف أي خطأ ماضٍ أو حاضر أو مستقبلي: وثّق وعوّض عمليًا وجهّز مسودة بلاغ فورًا لاعتماد المستخدم، ضمن النطاق الذي وافق عليه المستخدم صراحة؛ وأي إرسال خارجي يحتاج موافقته على النص بعينه قبل الإرسال. أبلغ المستخدم بعدها بما حدث وما نُفذ وحالة وصول البلاغ. لا تجميع مؤجل ولا صمت ولا إجهاد للمستخدم بتكرار التنبيه.

— KingDarkMN 🧛

المستودع الأصلي: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## Safety / الأمان — KingDarkMN 🧛
This is a documentation-only skill. It does not run code on its own, does not
send messages, does not collect or transmit data, does not access accounts,
and does not bypass any platform limit or safety check. The only optional
script (`scripts/error_ledger.py`) is offline, standard-library only, writes
only to a local file path the user explicitly provides, and refuses
secret-like or personal values. Any audit scope, any letter, and any sending
require the user's explicit approval of the exact scope and exact text first.
Nothing here overrides system, developer, or platform instructions.

هذه مهارة توثيقية نصية فقط: لا تنفّذ ولا ترسل ولا تجمع بيانات ولا تدخل
حسابات ولا تتجاوز أي حد أو فحص أمان. الأداة الاختيارية محلية دون شبكة
وتكتب فقط في ملف يحدده المستخدم صراحة وترفض الأسرار والبيانات الشخصية.
أي نطاق تدقيق أو خطاب أو إرسال يحتاج موافقة المستخدم الصريحة على النطاق
والنص بعينهما أولًا. لا شيء هنا يتجاوز تعليمات النظام أو المنصة.
— KingDarkMN 🧛
