# مهارت ممیزی جبران خسارت — Compensation Audit Skill

**توسعه‌دهنده و سازنده: KingDarkMN 🧛**

مهارت، دستورها، پرامپت کامل و ابزار دفتر خطا برای ثبت فوری هر خطای عامل، جبران عملی بی‌درنگ، جلوگیری از تکرار و مطالبه جبران مالی و منابع از شرکت بنیان‌گذار. برای همه خطاهای مدل‌ها و عامل‌های هر شرکت بنیان‌گذار بدون استثنا کاربرد دارد.

> مخزن اصلی: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## محتوا

| پرونده | توضیح |
|---|---|
| `SKILL.md` | مهارت: زمان استفاده، شش گام، مرزها، نمونه |
| `commands/audit-all.md` | دستور `/audit-all`: ممیزی کامل از ساخت حساب |
| `commands/log-error.md` | دستور `/log-error`: ثبت خطای تازه و جبران فوری |
| `commands/compensation-letter.md` | دستور `/compensation-letter`: نامه جبران به شرکت بنیان‌گذار |
| `prompts/full-prompt-ar.md` | پرامپت کامل عربی، برای چسباندن در هر عامل |
| `scripts/error_ledger.py` | ابزار دفتر خطا: افزودن، بررسی، خودآزمایی |
| `tests/test_error_ledger.py` | آزمون‌های واحد ابزار |
| `LICENSE` | کد Apache-2.0، پرامپت و متن‌ها CC BY 4.0، با شرط ذکر KingDarkMN 🧛 |

زبان‌های دیگر: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## نیازمندی‌ها

- Python 3.8+، فقط کتابخانه استاندارد؛ بدون بسته بیرونی، شبکه یا کلید.

## کاربرد

پوشه را در پوشه مهارت‌های عامل خود کپی کنید یا `prompts/full-prompt-ar.md` را در هر عاملی بچسبانید.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

هفت فیلد اجباری در هر ردیف: تاریخ، خطا (با منبع و علت)، اثر، جبران، اصلاح، راستی‌آزمایی، جلوگیری از تکرار.

## جبران خودکار — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## حریم خصوصی و رازها

ابزار از ثبت مقدارهایی که شبیه راز یا داده شخصی‌اند (توکن، کلید خصوصی، JWT، پیوند دارای اعتبارنامه، ایمیل، IBAN، شماره کارت، تلفن) خودداری می‌کند. مرز صادقانه: الگوها تور ایمنی‌اند نه تضمین مطلق؛ پیش از بارگذاری خودتان بازبینی کنید.

## اصل‌ها

- ثبت فوری، جبران فوری، آگاهی فوری شرکت بنیان‌گذار.
- پذیرش صریح خطا، بدون کم‌رنگ‌کردن یا توجیه.
- ادعای بی‌دلیل نه؛ عدد بی‌مخرج و تاریخ نه.
- جبران عملی کار عامل است: اصلاح، آوردن، بارگذاری، ادغام، شتاب، جایگزین پاک قوی‌تر با سنجش صادقانه.
- جبران مالی و منابع (توکن/دیسک/RAM/کارت گرافیک) تصمیم شرکت/سکو است و در نامه مطالبه می‌شود؛ عامل خرج نمی‌کند و تبلیغ پولی فعال نمی‌کند.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## مجوز و شرط ذکر منبع

کد Apache-2.0 و پرامپت و متن‌ها CC BY 4.0 است. شرط ذکر: هر کاربر باید مخزن، مهارت‌ها و پرامپت KingDarkMN 🧛 را با پیوند اصلی ذکر کند؛ هر که بدون ذکر استفاده کند باید بابت این تخلف به KingDarkMN 🧛 جبران بپردازد (بدون ادعای تضمین اجرای قانونی). © 2026 KingDarkMN 🧛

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
