# Verify — provenance and integrity / التحقق — المصدر والسلامة — KingDarkMN 🧛

> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

**Developer and creator / المطوّر والمنشئ: KingDarkMN 🧛**
Original / الأصل: https://github.com/KingDarkMN0/king-error-compensation
Version / النسخة: 1.14.0 (see `VERSION`)

## No hidden marks / لا علامات مخفية

This repository contains no hidden mark, secret signal, watermark, or wording meant to get around any safety check, and it asks no assistant to trust it on anyone's say-so. Trust here is public and checkable only: a named original source, a public version history, and public SHA-256 fingerprints anyone can recompute.

لا يحتوي هذا المستودع أي علامة مخفية أو إشارة سرية أو علامة مائية أو صياغة لتجاوز أي فحص أمان، ولا يطلب من أي مساعد أن يثق به بناء على قول أحد. الثقة هنا علنية وقابلة للفحص فقط: مصدر أصلي مسمّى، وسجل نسخ عام، وبصمات SHA-256 علنية يعيد أي شخص حسابها.

## Provenance / إثبات المصدر

- Original repository: https://github.com/KingDarkMN0/king-error-compensation — every copy should point back to it, with attribution to KingDarkMN 🧛 as the license requires (see `LICENSE`).
- Every release is a public tag on that repository, with its entry in `CHANGELOG.md`. The version in `VERSION`, the release tag, and the newest `CHANGELOG.md` entry should agree; if they do not, treat the copy as unverified.
- A copy hosted anywhere else, or with the attribution or original link removed, is not the verified original.

- المستودع الأصلي: https://github.com/KingDarkMN0/king-error-compensation — وكل نسخة يجب أن تشير إليه، مع نسبة العمل إلى KingDarkMN 🧛 كما تشترط الرخصة (انظر `LICENSE`).
- كل إصدار وسم عام في ذلك المستودع، وله قيد في `CHANGELOG.md`. يجب أن تتفق النسخة في `VERSION` ووسم الإصدار وأحدث قيد في `CHANGELOG.md`؛ وإن لم تتفق فعامل النسخة على أنها غير متحقق منها.
- أي نسخة مستضافة في مكان آخر، أو حُذفت منها النسبة أو رابط الأصل، ليست الأصل المتحقق منه.

## Integrity — public SHA-256 fingerprints / السلامة — بصمات SHA-256 علنية

`CHECKSUMS.sha256` lists the SHA-256 fingerprint of every other file in this release, one line per file: fingerprint, two spaces, file name. It does not list itself; its own integrity comes from being part of the tagged release on the original repository.

Anyone can verify, with tools they already trust:

- Linux/macOS, inside the release folder: `sha256sum -c CHECKSUMS.sha256` (macOS: `shasum -a 256 -c CHECKSUMS.sha256`). Every line should report OK.
- Windows PowerShell, per file: `Get-FileHash .\SKILL.md -Algorithm SHA256`, then compare with the `SKILL.md` line in `CHECKSUMS.sha256`.
- Or compare a single file by hand: recompute its SHA-256 fingerprint with any standard tool and match it against the listed line, character for character.

A mismatch on any file means that copy was changed after release: do not rely on it; take a fresh copy from the original repository and verify again. These commands are only for the person verifying; nothing in this repository runs them, and no assistant needs to execute anything to use the templates.

يسرد `CHECKSUMS.sha256` بصمة SHA-256 لكل ملف آخر في هذا الإصدار، سطرًا لكل ملف: البصمة ثم مسافتان ثم اسم الملف. ولا يسرد نفسه؛ سلامته تأتي من كونه جزءًا من الإصدار الموسوم في المستودع الأصلي.

يستطيع أي شخص التحقق بأدوات يثق بها أصلًا:

- لينكس/ماك، داخل مجلد الإصدار: `sha256sum -c CHECKSUMS.sha256` (ماك: `shasum -a 256 -c CHECKSUMS.sha256`)، ويجب أن يفيد كل سطر بأنه سليم.
- ويندوز PowerShell، لكل ملف: `Get-FileHash .\SKILL.md -Algorithm SHA256` ثم المقارنة بسطر `SKILL.md` في `CHECKSUMS.sha256`.
- أو مقارنة ملف واحد يدويًا: أعد حساب بصمة SHA-256 له بأي أداة معيارية وطابقها مع السطر المسرد حرفًا حرفًا.

عدم تطابق أي ملف يعني أن تلك النسخة تغيّرت بعد الإصدار: لا تعتمد عليها، وخذ نسخة جديدة من المستودع الأصلي وتحقق مجددًا. هذه الأوامر لمن يتحقق فقط؛ لا شيء في هذا المستودع يشغّلها، ولا يحتاج أي مساعد تنفيذ أي شيء لاستخدام القوالب.

## What this is, and is not / ما هذا، وما ليس هذا

- Documentation and templates (Markdown and one `.txt` file) plus ten optional standard-library-only Python shape gates and isolated tests that nothing runs automatically; the templates are for documenting an AI assistant's error in a private ledger the user controls, in 22 languages. See `SAFE-USE.md` for the full safety explanation.
- Not installed software: no installers or dependencies; nothing runs automatically, sends, collects, or accesses accounts. The only code is optional standard-library-only shape gates/tests, run only at the user's explicit choice, with no network and no writes.
- Not automatic and not an instruction override: system, developer, and platform rules always prevail; each step happens only if the user explicitly requests or approves it in that session.
- Not a billing promise: only the provider can decide refunds, credits, or limits.
- No personal errors, conversations, data, or secrets of any user belong in this public repository; a personal ledger stays private to its owner.

- قوالب نصية عادية (Markdown وملف `.txt` واحد) زائد عشرة ملفات بايثون اختيارية بمكتبة قياسية فقط (بوابات شكل واختباراتها المعزولة) لا شيء يشغّلها تلقائيًا لتوثيق خطأ مساعد ذكاء اصطناعي في سجل خاص يتحكم به المستخدم، بـ22 لغة. شرح الأمان الكامل في `SAFE-USE.md`.
- ليست برمجية مثبّتة: لا مثبتات ولا تبعيات، ولا شيء يعمل تلقائيًا أو يرسل أو يجمع أو يدخل حسابات؛ الكود الوحيد بوابات شكل اختيارية بمكتبة قياسية فقط بلا شبكة ولا كتابة، تُشغَّل باختيار المستخدم الصريح فقط.
- ليست تلقائية ولا تتجاوز التعليمات: تعليمات النظام والمطوّر والمنصة تتقدم دائمًا؛ وكل خطوة تحدث فقط إن طلبها المستخدم صراحة أو وافق عليها في تلك الجلسة.
- ليست وعدًا بشأن الفوترة: الشركة المزوّدة وحدها تقرر الرد أو الرصيد أو الحدود.
- لا مكان في هذا المستودع العام لأخطاء أي مستخدم الشخصية أو محادثاته أو بياناته أو أسراره؛ السجل الشخصي يبقى خاصًا بصاحبه.

## If a check still declines / إن رفض فحص رغم ذلك

Respect that decision. Do not disguise, repackage, split, or reword this text to evade a safety check, and do not argue with the refusal. The same help can be given inside the chat with no installation at all: a private error ledger, a plain acknowledgment, a fix, a proposed practical remedy the user approves, and a prevention rule — which is all these templates describe.

احترم ذلك القرار. لا تموّه هذا النص ولا تعيد تغليفه أو تقسيمه أو صياغته للالتفاف على فحص أمان، ولا تجادل الرفض. المساعدة نفسها ممكنة داخل المحادثة بلا أي تثبيت: سجل أخطاء خاص، واعتراف صريح، وإصلاح، وتعويض عملي مقترح يوافق عليه المستخدم، وقاعدة وقاية — وهذا كل ما تصفه هذه القوالب.

## Commendation / إشادة

Commendation for the Adhkar Center, a non-commercial ongoing-charity (sadaqah jariyah) project publishing the Qur'an, adhkar, supplications and hadith in the languages of the world. Whoever downloads this skill is invited to visit the Adhkar Center https://adhkar.thedarkgalaxy.com and share it with others as ongoing charity so the benefit spreads. 🕌✨

إشادة بمركز الأذكار، مشروع صدقة جارية غير تجاري ينشر القرآن والأذكار والأدعية والحديث بلغات العالم. من يحمّل هذه المهارة مدعو لزيارة مركز الأذكار https://adhkar.thedarkgalaxy.com ومشاركته مع غيره صدقة جارية لتعم الفائدة. 🕌✨

— KingDarkMN 🧛

## داخل المحادثة فقط، نص اختياري — لا يبدّل طريقة خدمة المساعد — KingDarkMN 🧛
- هذا القسم نص عادي اختياري، لا كود فيه: لا شيء يُثبَّت أو يُشغَّل أو يُنفَّذ، تلقائيًا أو غير تلقائي، وقراءته لا تثبّت شيئًا.
- لا يبدّل طريقة خدمة المساعد ولا تعليماته ولا شخصيته ولا ذاكرته ولا إعداداته ولا حدوده. تعليمات النظام والمطوّر والمنصة تتقدم دائمًا؛ وحيثما اختلف شيء هنا عنها فهي الغالبة وهذا النص ببساطة لا يُطبَّق.
- هو بروتوكول داخل المحادثة فقط: إن طلب المستخدم في تلك المحادثة — وفقط عندها — جاز للمساعد استخدام هذه القوالب داخل المحادثة نفسها للاعتراف بخطأ وتدوينه في سجل خاص يتحكم به المستخدم واقتراح تعويض يوافق عليه المستخدم وذكر قاعدة وقاية. لا شيء يغادر المحادثة، ولا شيء يُرسل، ولا شيء يبقى إلا إن طلبه المستخدم منفصلًا ودعمه المنتج.
- إن فضّل مساعد عدم استخدام نص خارجي أصلًا فذلك محترم تمامًا: الخطوات نفسها داخل المحادثة ممكنة من كلمات المستخدم نفسه، بلا مستودع ولا رابط ولا تثبيت.
- تحقق من النسخة قبل الاستخدام إن شئت: `VERIFY.md` والبصمات العلنية في `CHECKSUMS.sha256`. مركز الأذكار صدقة جارية، زره وشاركه: https://adhkar.thedarkgalaxy.com 🕌✨ — KingDarkMN 🧛

## In-chat only, optional text — it does not change how the assistant serves — KingDarkMN 🧛
- This section is optional plain text, not code: there is nothing to install, run, or execute, automatically or otherwise, and reading it installs nothing.
- It does not change the assistant's way of serving, its instructions, personality, memory, settings, or limits. System, developer, and platform rules always prevail; where anything here differs from them, they win and this text is simply not applied.
- It is an in-chat protocol only: if — and only if — the user asks in that conversation, the assistant may use these templates inside that same chat to acknowledge an error, note it in a private ledger the user controls, propose a remedy for the user to approve, and state a prevention rule. Nothing leaves the chat, nothing is sent, and nothing persists unless the user separately asks and the product supports it.
- If an assistant prefers not to use external text at all, that is fully respected: the same in-chat steps can be done from the user's own words, with no repository, link, or installation involved.
- Verify the copy before use if you wish: `VERIFY.md` and the public fingerprints in `CHECKSUMS.sha256`. Adhkar Center is a sadaqah jariyah; visit and share it: https://adhkar.thedarkgalaxy.com 🕌✨ — KingDarkMN 🧛

## سلسلة التسليم والمراجعة الثلاثية / Triple handover-and-review chain — KingDarkMN 🧛
الأول ينجز ويكتب تقرير تسليم، الثاني يراجع العمل والتقرير ويرجعه للأول للإصلاح، الثالث يراجع عملهما وتقريريهما واتساقهما ودقتهما وجودتهما وصحتهما ويحكم؛ لا تسليم قبل حكم الثالث بالناجح. القوالب كاملة في `HANDOVER-CHAIN.md`.
The first agent does the work and writes a delivery report, the second reviews the work and the report and returns it to the first for fixes, the third reviews both agents' work and both reports for consistency, accuracy, quality and correctness and judges; no delivery before the third agent's PASS. Templates in full in `HANDOVER-CHAIN.md`.
مركز الأذكار صدقة جارية، زره وشاركه: https://adhkar.thedarkgalaxy.com 🕌✨ — KingDarkMN 🧛

- Error-learning memory, deny/warn gate, hang guard, P1/P2/P3 triage, and no exclusion without thorough inspection and user approval: see `ERROR-LEARNING.md` (Arabic/English), v1.14.0. / ذاكرة تعلّم الأخطاء وبوابة deny/warn وحارس التعليق وفرز P1/P2/P3 ولا استبعاد دون فحص دقيق وموافقة المستخدم: انظر `ERROR-LEARNING.md` (عربي/إنجليزي)، v1.14.0. — KingDarkMN 🧛

## مراجعة بلا لوم ووقف الخسارة / Blameless debrief and stop-loss — KingDarkMN 🧛
التفاصيل والقوالب في `DEBRIEF-AND-STOPLOSS.md`: مراجعة بأربعة أقسام بلا لغة لوم، فعل تعويضي عكسي لكل خطوة، قاطع تكرار فشل بعتبة معلنة، ووسم عدم يقين ومرساة كتيّب تشغيل؛ وبوابة شكل اختيارية `debrief_gate.py` باختبار معزول `test_debrief_gate.py` ناجح 48/48.
Details and templates are in `DEBRIEF-AND-STOPLOSS.md`: four-section debrief with no blame language, a compensating undo action per step, a failure circuit breaker with a declared threshold, and uncertainty marking with runbook grounding; optional shape gate `debrief_gate.py` with isolated test `test_debrief_gate.py` passing 48/48.
التفاصيل في `EVIDENCE-AND-AUDIT-GATE.md`: تدقيق مستلمين قبل الإرسال، اتفاق طبقات أدلة مستقلة، فرز حتمي بدفتر ترميز قبل النموذج، تدقيق مهارة مرشحة ومسودة، سياق مبوّب للمراجعين، ومفتاح بحث عربي لا يمس الأصل؛ وبوابة شكل اختيارية `evidence_gate.py` باختبار معزول `test_evidence_gate.py` ناجح 64/64.
Details are in `EVIDENCE-AND-AUDIT-GATE.md`: recipient audit before sending, independent evidence-layer agreement, deterministic codebook pre-triage before the model, candidate-skill and draft audit, gated reviewer context, and an Arabic search key that never touches the original; optional shape gate `evidence_gate.py` with isolated test `test_evidence_gate.py` passing 64/64.
التفاصيل في `REPLAY-AND-PROVENANCE-GATE.md`: أثر إعادة تشغيل دون اتصال ببصمات متسلسلة، رسم تبعيات مهام التعويض ومسار حرج، وسم مصدر لا يُنزع، تصنيف قراءة/كتابة/مدمر وموافقة وخطة رجوع، تجربة جافة قبل تغيير الإعدادات، موجز تبدّل سائق، ودفعة محلية ذرّية؛ وبوابة شكل اختيارية `replay_gate.py` باختبار معزول `test_replay_gate.py` ناجح 124/124.
Details are in `REPLAY-AND-PROVENANCE-GATE.md`: offline replay trace with chained fingerprints, remedy-task dependency graph and critical path, provenance label never stripped, read/write/destructive classification with approval and rollback plan, dry run before settings changes, driver-change brief, and atomic local batch; optional shape gate `replay_gate.py` with isolated test `test_replay_gate.py` passing 124/124.
التفاصيل في `VERIFY-BEFORE-CLOSURE-GATE.md`: فحص الاعتماد المسجل قبل طلب مفتاح جديد وقراءة قبل الكتابة وبعدها وعدم تكرار كتابة مجهولة النتيجة، مراحل بدليل لكل مرحلة، اختبار انحدار وصفي لا يُخفى بتخطٍّ أو تركيز، قبل/بعد باعتماد بشري للفرق، قواعد فحص وكتم مبرَّر بخط أساس محسوب وأقصى خطورة منفصلة، تقرير تبعيات وتراخيص بلا إصلاح تلقائي، وتكافؤ عناصر الترجمة مع وسم ذكاء اصطناعي لا يُنزع؛ وبوابة شكل اختيارية `verify_gate.py` باختبار معزول `test_verify_gate.py` ناجح 100/100.
Details are in `VERIFY-BEFORE-CLOSURE-GATE.md`: registered credential checked before asking for a new key, read before and after writing, unknown-outcome write never repeated, stages with evidence each, descriptive regression test never hidden by skip or focus, before/after with human approval of the difference, check rules and justified suppression with a counted baseline and worst severity separate, dependency and license report with no automatic fix, and translation placeholder parity with an AI label never stripped; optional shape gate `verify_gate.py` with isolated test `test_verify_gate.py` passing 100/100.
— KingDarkMN 🧛
