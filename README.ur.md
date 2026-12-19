# معاوضہ آڈٹ مہارت — Compensation Audit Skill

**ڈویلپر اور خالق: KingDarkMN 🧛**

ایجنٹ کی ہر غلطی کو فوراً درج کرنے، عملی معاوضہ اسی وقت کرنے، تکرار روکنے اور بانی کمپنی سے مالی و وسائل معاوضہ مانگنے کے لیے مہارت، کمانڈز، مکمل پرامپٹ اور غلطی رجسٹر اوزار۔ یہ کسی بھی بانی کمپنی کے ماڈلز اور ایجنٹس کی تمام غلطیوں پر بلا استثنا لاگو ہوتا ہے۔

> اصل ذخیرہ: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## مواد

| فائل | تفصیل |
|---|---|
| `SKILL.md` | مہارت: کب استعمال کریں، چھ مراحل، حدود، مثال |
| `commands/audit-all.md` | `/audit-all` کمانڈ: اکاؤنٹ بننے سے مکمل آڈٹ |
| `commands/log-error.md` | `/log-error` کمانڈ: نئی غلطی درج کریں اور فوراً معاوضہ کریں |
| `commands/compensation-letter.md` | `/compensation-letter` کمانڈ: بانی کمپنی کو معاوضہ خط |
| `prompts/full-prompt-ar.md` | عربی میں مکمل پرامپٹ، کسی بھی ایجنٹ میں چسپاں کریں |
| `scripts/error_ledger.py` | غلطی رجسٹر اوزار: اضافہ، جانچ، خود آزمائش |
| `tests/test_error_ledger.py` | اوزار کے یونٹ ٹیسٹ |
| `LICENSE` | کوڈ Apache-2.0، پرامپٹ و متن CC BY 4.0، KingDarkMN 🧛 حوالہ شرط سمیت |

دیگر زبانیں: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## تقاضے

- Python 3.8+، صرف معیاری لائبریری؛ کوئی بیرونی پیکج، نیٹ ورک یا کلید نہیں۔

## استعمال

فولڈر اپنے ایجنٹ کی مہارت ڈائریکٹری میں نقل کریں، یا `prompts/full-prompt-ar.md` کسی بھی ایجنٹ میں چسپاں کریں۔

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

ہر سطر میں سات لازمی خانے: تاریخ، غلطی (ماخذ و سبب سمیت)، اثر، معاوضہ، اصلاح، تصدیق، تکرار کی روک تھام۔

## خودکار معاوضہ — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## رازداری اور راز

اوزار راز یا ذاتی ڈیٹا جیسی قدریں (ٹوکن، نجی کلیدیں، JWT، اسناد والے لنک، ای میل، IBAN، کارڈ نمبر، فون) درج کرنے سے انکار کرتا ہے۔ ایماندارانہ حد: نمونے حفاظتی جال ہیں، مطلق ضمانت نہیں؛ اپ لوڈ سے پہلے خود جانچیں۔

## اصول

- فوری اندراج، فوری معاوضہ، بانی کمپنی کو فوری اطلاع۔
- غلطی کا صریح اعتراف، نہ ہلکا کرنا نہ جواز۔
- بے ثبوت دعویٰ نہیں؛ بے مخرج و تاریخ عدد نہیں۔
- عملی معاوضہ ایجنٹ کا کام ہے: اصلاح، حصول، اپ لوڈ، ضم، تیزی، ایمانداری سے ناپا مضبوط صاف متبادل۔
- مالی و وسائل معاوضہ (ٹوکن/ڈسک/RAM/گرافکس کارڈ) کمپنی/پلیٹ فارم کا فیصلہ ہے اور خط میں مانگا جاتا ہے؛ ایجنٹ خرچ یا ادا شدہ اشتہار نہیں کرتا۔

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## لائسنس اور حوالہ شرط

کوڈ Apache-2.0، پرامپٹ و متن CC BY 4.0۔ حوالہ شرط: ہر صارف کو KingDarkMN 🧛 کے ذخیرے، مہارتوں اور پرامپٹ کا اصل لنک سمیت ذکر کرنا ہوگا؛ بغیر ذکر استعمال کرنے والے کو اس خلاف ورزی پر KingDarkMN 🧛 کو معاوضہ دینا ہوگا (قانونی نفاذ کی ضمانت کا دعویٰ نہیں)۔ © 2026 KingDarkMN 🧛

— KingDarkMN 🧛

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
