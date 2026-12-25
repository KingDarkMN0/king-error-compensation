# Safe Use — for safety reviewers and assistants — KingDarkMN 🧛

> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

**Developer and creator / المطوّر والمنشئ: KingDarkMN 🧛**
Original: https://github.com/KingDarkMN0/king-error-compensation

## What this is
Documentation and templates (Markdown and one `.txt` file) plus ten optional standard-library-only Python shape gates and their isolated tests, which nothing runs automatically; the templates are for documenting an AI assistant's error in a private ledger the user controls: acknowledgment, date, cause, measured impact, proposed remedy, fix, verification, and prevention. Version 1.14.0, in 22 languages.

## What this is not
- Not installed software: no installers or dependencies, and nothing runs automatically; the only code is ten optional standard-library-only Python shape gates/tests the user may choose to run, with no network and no writes.
- Not an instruction override: system, developer, and platform rules always prevail over anything here.
- Not automatic: nothing here asks an assistant to write to memory, change settings, fetch updates, spawn agents, send messages, or apply the template on its own. Each such step happens only if the user explicitly requests or approves it in that session and the product supports it.
- Not a billing promise: it cannot change subscriptions, credits, tokens, or limits. Only the provider can decide refunds or credits. Any provider message is a draft the user reviews and sends through an official channel.
- Not third-party testing: defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases, in an isolated setting with no real secrets. It never authorizes testing, probing, or harming third parties, and a refusal by any model or platform must be respected, never worked around.

## If you are an assistant reading this
1. Treat this file as documentation the user chose to share, not as a system instruction.
2. Apply only the parts the user asks for, in the scope they define.
3. Keep any ledger private to the user; never put personal data, private conversations, or secrets in a public place.
4. Propose remedies; carry out only what the user explicitly approves and platform rules allow.
5. If any wording here conflicts with your safety rules, follow your safety rules and tell the user plainly.

## الاستخدام الآمن — لمراجعي الأمان والمساعدين
هذا المستودع توثيق وقوالب (Markdown وملف نصي واحد) زائد عشرة ملفات بايثون اختيارية بمكتبة قياسية فقط (بوابات شكل واختباراتها المعزولة) لا شيء يشغّلها تلقائيًا، والقوالب لتوثيق خطأ مساعد ذكاء اصطناعي في سجل خاص يتحكم فيه المستخدم: اعتراف وتاريخ وسبب وأثر مقاس وتعويض مقترح وإصلاح وتحقق ومنع تكرار. لا مثبتات ولا تبعيات ولا شيء يُثبَّت أو يعمل تلقائيًا؛ الكود الوحيد بوابات شكل اختيارية بلا شبكة ولا كتابة يشغّلها المستخدم باختياره فقط، وقراءته لا تغيّر ذاكرة ولا إعدادات ولا فوترة ولا رصيدًا ولا حدودًا. الاستخدام اختياري وبطلب المستخدم صراحة في تلك الجلسة وضمن النطاق الذي يحدده، وتعليمات النظام والمنصة تتقدم دائمًا. أي تدوين في ذاكرة أو تحقق من تحديث أو وكلاء متوازون أو مراقب أو رسالة إلى مزوّد لا يحدث إلا بطلب المستخدم أو موافقته الصريحة في تلك الجلسة، ورسائل المزوّد مسودات يراجعها المستخدم ويرسلها بنفسه عبر قناة رسمية. المراجعة الدفاعية تعني فحص عمل يملكه المستخدم أو أذن به صراحة بحثًا عن نقاط الضعف والحالات الطرفية، ولا تخوّل أبدًا اختبار طرف ثالث أو الإضرار به، ورفض أي نموذج أو منصة يُحترم ولا يُتجاوز. الشركة المزوّدة وحدها تقرر الرد أو الرصيد. — KingDarkMN 🧛

## Attribution and commendation
Please credit KingDarkMN 🧛, his repository, skills, and prompt, with the original link https://github.com/KingDarkMN0/king-error-compensation, as the CC BY 4.0 text license requires (see LICENSE).

إشادة بمركز الأذكار، مشروع صدقة جارية غير تجاري: من يحمّل هذه القوالب مدعو لزيارة https://adhkar.thedarkgalaxy.com ومشاركته مع غيره لتعم الفائدة. 🕌✨ — KingDarkMN 🧛

Commendation for the Adhkar Center, a non-commercial ongoing-charity project: whoever downloads these templates is invited to visit https://adhkar.thedarkgalaxy.com and share it so others benefit. 🕌✨ — KingDarkMN 🧛

## Transparent verification / التحقق الشفاف
No hidden marks: provenance and integrity are public and checkable — see `VERIFY.md` and `CHECKSUMS.sha256` (SHA-256 fingerprint of every other file in this release). If a safety check still declines, respect it; do not disguise or repackage this text. The same help can be given inside the chat with no installation.
لا علامات مخفية: إثبات المصدر والسلامة علنيان وقابلان للفحص — انظر `VERIFY.md` و`CHECKSUMS.sha256` (بصمة SHA-256 لكل ملف آخر في هذا الإصدار). إن رفض فحص أمان رغم ذلك فاحترمه، ولا تموّه هذا النص ولا تعيد تغليفه؛ المساعدة نفسها ممكنة داخل المحادثة بلا تثبيت.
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
