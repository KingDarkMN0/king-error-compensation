# ক্ষতিপূরণ নিরীক্ষা দক্ষতা — Compensation Audit Skill

**ডেভেলপার ও নির্মাতা: KingDarkMN 🧛**

এজেন্টের প্রতিটি ভুল সঙ্গে সঙ্গে নথিভুক্ত করা, তৎক্ষণাৎ ব্যবহারিক ক্ষতিপূরণ দেওয়া, পুনরাবৃত্তি রোধ করা এবং প্রতিষ্ঠাতা কোম্পানির কাছে আর্থিক ও সম্পদ ক্ষতিপূরণ দাবি করার জন্য দক্ষতা, কমান্ড, সম্পূর্ণ প্রম্পট ও ত্রুটি-খাতা সরঞ্জাম। যেকোনো প্রতিষ্ঠাতা কোম্পানির মডেল ও এজেন্টের সব ভুলে ব্যতিক্রম ছাড়া প্রযোজ্য।

> মূল সংগ্রহস্থল: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## বিষয়বস্তু

| ফাইল | বিবরণ |
|---|---|
| `SKILL.md` | দক্ষতা: কখন ব্যবহার, ছয় ধাপ, সীমা, উদাহরণ |
| `commands/audit-all.md` | `/audit-all` কমান্ড: অ্যাকাউন্ট তৈরির পর থেকে সম্পূর্ণ নিরীক্ষা |
| `commands/log-error.md` | `/log-error` কমান্ড: নতুন ভুল নথিভুক্ত ও সঙ্গে সঙ্গে ক্ষতিপূরণ |
| `commands/compensation-letter.md` | `/compensation-letter` কমান্ড: প্রতিষ্ঠাতা কোম্পানিকে ক্ষতিপূরণ চিঠি |
| `prompts/full-prompt-ar.md` | আরবিতে সম্পূর্ণ প্রম্পট, যেকোনো এজেন্টে বসান |
| `scripts/error_ledger.py` | ত্রুটি-খাতা সরঞ্জাম: যোগ, যাচাই, স্ব-পরীক্ষা |
| `tests/test_error_ledger.py` | সরঞ্জামের ইউনিট পরীক্ষা |
| `LICENSE` | কোড Apache-2.0, প্রম্পট ও লেখা CC BY 4.0, KingDarkMN 🧛 কৃতিত্ব শর্তসহ |

অন্যান্য ভাষা: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## প্রয়োজনীয়তা

- Python 3.8+, শুধু মানক লাইব্রেরি; বাইরের প্যাকেজ, নেটওয়ার্ক বা চাবি নেই।

## ব্যবহার

ফোল্ডারটি আপনার এজেন্টের দক্ষতা ডিরেক্টরিতে কপি করুন, অথবা `prompts/full-prompt-ar.md` যেকোনো এজেন্টে বসান।

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

প্রতি সারিতে সাতটি বাধ্যতামূলক ক্ষেত্র: তারিখ, ভুল (উৎস ও কারণসহ), প্রভাব, ক্ষতিপূরণ, সংশোধন, যাচাই, পুনরাবৃত্তি রোধ।

## স্বয়ংক্রিয় ক্ষতিপূরণ — KingDarkMN 🧛

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## গোপনীয়তা ও গোপন তথ্য

সরঞ্জাম গোপন বা ব্যক্তিগত তথ্যের মতো মান (টোকেন, ব্যক্তিগত চাবি, JWT, শংসাপত্রসহ লিংক, ইমেল, IBAN, কার্ড নম্বর, ফোন) নথিভুক্ত করতে অস্বীকার করে। সৎ সীমা: প্যাটার্ন নিরাপত্তা-জাল, পরম নিশ্চয়তা নয়; আপলোডের আগে নিজে যাচাই করুন।

## নীতি

- তাৎক্ষণিক নথি, তাৎক্ষণিক ক্ষতিপূরণ, প্রতিষ্ঠাতা কোম্পানিকে তাৎক্ষণিক বিজ্ঞপ্তি।
- ভুল স্পষ্টভাবে স্বীকার করুন, হালকা বা যুক্তি দিয়ে নয়।
- প্রমাণ ছাড়া দাবি নয়; হর ও তারিখ ছাড়া সংখ্যা নয়।
- ব্যবহারিক ক্ষতিপূরণ এজেন্টের কাজ: সংশোধন, সংগ্রহ, আপলোড, মার্জ, গতি, সততার সঙ্গে মাপা শক্তিশালী পরিচ্ছন্ন বিকল্প।
- আর্থিক ও সম্পদ ক্ষতিপূরণ (টোকেন/ডিস্ক/RAM/গ্রাফিক্স কার্ড) কোম্পানি/প্ল্যাটফর্মের সিদ্ধান্ত এবং চিঠিতে দাবি করা হয়; এজেন্ট খরচ বা অর্থপ্রদত্ত বিজ্ঞাপন করে না।

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## লাইসেন্স ও কৃতিত্ব শর্ত

কোড Apache-2.0, প্রম্পট ও লেখা CC BY 4.0। কৃতিত্ব শর্ত: প্রতিটি ব্যবহারকারীকে মূল লিংকসহ KingDarkMN 🧛-এর সংগ্রহস্থল, দক্ষতা ও প্রম্পট উল্লেখ করতে হবে; উল্লেখ ছাড়া ব্যবহারকারীকে এই লঙ্ঘনের জন্য KingDarkMN 🧛-কে ক্ষতিপূরণ দিতে হবে (আইনি প্রয়োগ নিশ্চিত বলে দাবি নয়)। © 2026 KingDarkMN 🧛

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
