# king-error-compensation — KingDarkMN 🧛

**Developer and creator / المطوّر والمنشئ: KingDarkMN 🧛**

Documentation templates and an optional offline ledger helper for recording
an agent error the user identifies, its measured impact, a proposed remedy,
and prevention steps. Arabic example prompt included.

قوالب توثيق وأداة سجل محلية اختيارية لتسجيل خطأ يحدده المستخدم وأثره
المقاس وعلاج مقترح وخطوات منع التكرار.

Original / الأصل: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

## Contents
- `SKILL.md` — template and limits
- `commands/` — log one error, user-scoped review, provider-message draft
- `prompts/full-prompt-ar.md` — Arabic example prompt
- `scripts/error_ledger.py` — offline, standard-library-only helper
- `tests/` — unit tests
- `SECURITY.md`, `LICENSE`

## Usage
```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md --date 2026-12-19 --error "source/cause: ..." --impact "..." --compensation "..." --fix "..." --verification "..." --prevention "..."
python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```
The helper refuses secret-like or personal values. Review a ledger yourself before sharing it anywhere.

## License and attribution — KingDarkMN 🧛
Code Apache-2.0; text and prompts CC BY 4.0. Keep attribution to
KingDarkMN 🧛 and the original link when reusing, as the licenses require.
© 2026 KingDarkMN 🧛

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
