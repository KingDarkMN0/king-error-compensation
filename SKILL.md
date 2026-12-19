---
name: compensation-audit-kingdarkmn
description: A documentation template for recording an agent error the user identifies, its impact, a proposed remedy, and prevention steps. (error ledger, incident notes)
metadata:
  author: "KingDarkMN 🧛"
---

# Error Ledger Template — KingDarkMN 🧛

**Developer and creator / المطوّر والمنشئ: KingDarkMN 🧛**
Original: https://github.com/KingDarkMN0/king-error-compensation

## When to use
When the user asks to record a specific error or loss and plan a remedy.

## Steps, within the user's stated scope
1. State plainly what happened, based on evidence the user provides or approves reviewing.
2. Record date, source, cause, measured impact, proposed remedy, fix, verification, and prevention in a local ledger.
3. Suggest practical remedies; carry out only work the user approves and that is otherwise permitted.
4. If the user wants to contact a provider, draft a factual message with placeholders for amounts and dates. The user reviews and sends it through an official channel if they choose.
5. Verify results with checkable evidence and report numbers with denominators and dates.

## Scope
Review only sources and periods the user explicitly names. Use the minimum data needed. Do not copy private conversations, personal data, or secrets into the ledger.

## Limits
- No spending, paid advertising, or payment by the agent.
- Provider decisions about refunds, credits, resources, or account restoration belong to that provider.
- Respect rate limits and platform rules; do not bypass safety checks.
- Attribute unmeasured loss estimates to the user.

## Files
- `commands/audit-scope.md` — checklist for a user-scoped review.
- `commands/log-error.md` — record one identified error.
- `commands/compensation-letter.md` — draft template the user may review and send.
- `prompts/full-prompt-ar.md` — Arabic example prompt.
- `scripts/error_ledger.py` — optional offline ledger helper.

## Example
```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md --date 2026-12-19 --error "source/cause: ..." --impact "..." --compensation "..." --fix "..." --verification "..." --prevention "..."
python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 -m unittest discover -s tests -v
```

## Attribution / النسبة — KingDarkMN 🧛
Code: Apache-2.0. Text and prompts: CC BY 4.0. Keep the attribution to
KingDarkMN 🧛 and the original repository link when reusing, as the
licenses require.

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
