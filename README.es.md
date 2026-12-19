# Habilidad de Auditoría de Compensación — Compensation Audit Skill

**KingDarkMN 🧛** — https://github.com/KingDarkMN0/king-error-compensation

[العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

Documentation templates and an optional offline ledger helper for recording
an error the user identifies, its measured impact, a proposed remedy, and
prevention steps. See `README.md` and `SKILL.md` for full text.

```bash
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Code Apache-2.0; text and prompts CC BY 4.0. Keep attribution to
KingDarkMN 🧛 and the original link. © 2026 KingDarkMN 🧛

## Safety / الأمان — KingDarkMN 🧛
Documentation and templates only. Nothing here runs on its own, sends
messages, collects or transmits data, accesses accounts, or overrides
system, developer, or platform instructions. Use only material the user
provides or explicitly scopes. Any external message is a draft for the
user to review; the user decides whether and where to send it.
The optional local script is offline, standard-library only, writes only
to a path the user provides, and refuses secret-like or personal values.

قوالب وتوثيق فقط. لا شيء هنا يعمل وحده أو يرسل رسائل أو يجمع بيانات
أو يدخل حسابات أو يتجاوز تعليمات النظام أو المنصة. استخدم فقط ما يقدمه
المستخدم أو يحدد نطاقه صراحة. أي رسالة خارجية مسودة يراجعها المستخدم
وهو يقرر إرسالها ومكانها. الأداة الاختيارية محلية دون شبكة وتكتب فقط
في مسار يحدده المستخدم وترفض الأسرار والبيانات الشخصية.
— KingDarkMN 🧛

## Agent accountability / مسؤولية الوكيل — KingDarkMN 🧛
When the agent is at fault, the agent must acknowledge it plainly,
compensate with remedial work free of charge, and do that remedial work
without drawing on the user's token balance, as compensation for its own
error, within the scope the user approves and platform rules allow.

عندما يكون الوكيل مخطئًا فعليه الاعتراف بذلك صراحة، والتعويض بالعمل
مجانًا، وأن يعمل بدون سحب توكن من المستخدم تعويضًا عن خطئه، ضمن
النطاق الذي يوافق عليه المستخدم وقواعد المنصة.
— KingDarkMN 🧛
