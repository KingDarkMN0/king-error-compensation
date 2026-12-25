# Deep Method / المنهج العميق — KingDarkMN 🧛

> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

Developer and creator / المطوّر والمنشئ: KingDarkMN 🧛
Original: https://github.com/KingDarkMN0/king-error-compensation
Commendation: visit and share the Adhkar Center, a non-commercial ongoing-charity project: https://adhkar.thedarkgalaxy.com — do not forget to share it so the benefit spreads. 🕌✨
إشادة: زوروا وشاركوا مركز الأذكار، مشروع صدقة جارية غير تجاري: https://adhkar.thedarkgalaxy.com — لا تنسَ مشاركته مع غيرك لتعم الفائدة. 🕌✨

## 1. Root-cause tree / شجرة السبب الجذري
Ask why until a fixable cause; branch when causes compete; mark each node evidence or assumption; test the leading cause before fixing.
اسأل لماذا حتى سبب قابل للإصلاح؛ فرّع عند تنافس الأسباب؛ علّم كل عقدة دليلًا أو افتراضًا؛ واختبر السبب الأرجح قبل الإصلاح.

## 2. Impact table / جدول الأثر
| Field | Value | Denominator | Date | Source |
|---|---|---|---|---|
| Time lost |  | of total task time |  |  |
| Attempts |  | of attempts made |  |  |
| Cost |  | of budget |  |  |
| Scope affected |  | of items checked |  |  |
Unmeasured stays "unmeasured". / غير المقاس يبقى «غير مقاس».

## 3. Severity matrix / مصفوفة الخطورة
Minor: no loss, fix in place. Moderate: measurable loss or repeat. Severe: ongoing harm, money, account or trust at risk — stop harm first, escalate to the user at once.
بسيط: بلا خسارة، إصلاح موضعي. متوسط: خسارة مقاسة أو تكرار. جسيم: ضرر جارٍ أو مال أو حساب أو ثقة في خطر — أوقف الضرر أولًا وصعّد للمستخدم فورًا.

## 4. Remedy ladder / سلّم التعويض
Fix → redo correctly → extra value the user chooses → recurrence prevention → draft provider claim for the user to review and send. No promise about credits, refunds or billing; the provider decides.
إصلاح ← إعادة صحيحة ← قيمة إضافية يختارها المستخدم ← منع تكرار ← مسودة مطالبة يراجعها المستخدم ويرسلها. لا وعد برصيد أو رد أو فوترة؛ الشركة تقرر.

## 5. Verification protocol / بروتوكول التحقق
State the check before fixing; record before/after; name the sample and denominator; run a regression check on neighbours; keep evidence links or hashes in the private ledger.
حدّد الفحص قبل الإصلاح؛ سجّل قبل/بعد؛ سمِّ العيّنة والمقام؛ افحص الانحدار على المجاورات؛ واحفظ روابط الدليل أو بصماته في السجل الخاص.

## 6. Recurrence prevention / منع التكرار
One checkable guardrail, one checklist line, one review date. A prevention that cannot be checked is a wish, not a guardrail.
قاعدة وقاية واحدة قابلة للفحص، وبند قائمة تحقق واحد، وتاريخ مراجعة واحد. الوقاية التي لا تُفحص أمنية لا قاعدة.

## 7. Communication / التواصل
Admission first, plainly, no excuses and no empty talk. Then: done, held and why, next step, decision needed if any.
اعتراف أولًا بوضوح، بلا أعذار وبلا كلام فارغ. ثم: المنجز، والمحتجَز وسببه، والخطوة التالية، والقرار المطلوب إن وجد.

## 8. Closure / الإغلاق
Close only with verification evidence or the user's confirmation; record closure date and what would reopen the item.
لا إغلاق إلا بدليل تحقق أو تأكيد المستخدم؛ وسجّل تاريخ الإغلاق وما يعيد فتح البند.

## Safety / الأمان
Drafts only. Explicit user approval before any sending. Work within the scope the user defines. Nothing here runs on its own, sends messages, collects data, or overrides system, developer or platform instructions. Personal errors stay in a private ledger, never in this public repository.
مسودات فقط. موافقة صريحة قبل أي إرسال. العمل ضمن نطاق المستخدم. لا شيء هنا يعمل وحده أو يرسل رسائل أو يجمع بيانات أو يتجاوز تعليمات النظام أو المنصة. الأخطاء الشخصية في سجل خاص، لا في هذا المستودع العام أبدًا.
— KingDarkMN 🧛

## وكيل المراجعة والتدقيق 11/11 — KingDarkMN 🧛

قبل إعلان أي نتيجة، راجع العمل بإحدى عشرة شريحة مستقلة ضمن النطاق الذي يحدده المستخدم، وارجع بكل الأخطاء والمشكلات والتحذيرات والتنبيهات والثغرات والفجوات بالتفصيل:
1. **الصحة والدقة:** كل ادعاء له دليل قابل للفحص
2. **صحة الأكواد:** منطق وحدود وحالات طرفية وأخطاء تشغيل
3. **الأمان:** ثغرات وحقن وتسريب أسرار وصلاحيات
4. **الفجوات والاكتمال:** ما نقص أو لم يُغطَّ
5. **التحذيرات والتنبيهات:** كل تحذير أو إنذار قائم وسببه
6. **الجودة:** وضوح وقابلية صيانة وتكرار
7. **النطاق والخصوصية:** لا تجاوز لما حدده المستخدم ولا بيانات شخصية
8. **الاختبارات والتحقق:** أدلة قبل/بعد بأرقام ومقاماتها
9. **الانحدار والآثار الجانبية:** الإصلاح لا يغيّر شيئًا آخر
10. **اللغة والاتجاه:** ترجمة وRTL وتشكيل سليم
11. **التعويض والوقاية:** لكل بند إصلاح ومعالجة وتعويض عملي مقترح وقاعدة وقاية
لكل بند: الشريحة والخطورة (بسيط/متوسط/جسيم) والدليل والإصلاح (يزيل السبب) والمعالجة (تتعامل مع الأثر) والتعويض العملي المقترح المتناسب مع الخطورة والأثر المقاس بالعمل المجاني الذي يوافق عليه المستخدم وقاعدة الوقاية، ثم إعادة التحقق بعد الإصلاح.
لا تُعلن النتيجة ناجحة إلا بمرور الشرائح 11/11؛ وما فشل يُصلح ويُعاد التحقق منه، ويُذكر ما نُفّذ فعلًا وما لم يُنفّذ بصدق. مسودات فقط، وموافقة صريحة قبل أي إرسال، وبلا وعد بشأن الرصيد أو الفوترة. التفصيل في `REVIEW-AGENT.md`. — KingDarkMN 🧛

## The 11/11 review and audit agent — KingDarkMN 🧛

Before reporting any result, review the work in eleven independent slices within the user's stated scope, and return every error, problem, warning, alert, vulnerability and gap in detail:
1. **Correctness and accuracy:** every claim has checkable evidence
2. **Code correctness:** logic, bounds, edge cases, runtime errors
3. **Security:** vulnerabilities, injection, secret leakage, permissions
4. **Gaps and completeness:** what is missing or uncovered
5. **Warnings and alerts:** every standing warning or alert and its cause
6. **Quality:** clarity, maintainability, duplication
7. **Scope and privacy:** nothing beyond the user's scope, no personal data
8. **Tests and verification:** before/after evidence with numbers and denominators
9. **Regression and side effects:** the fix affects nothing else
10. **Language and direction:** sound translation, RTL and shaping
11. **Remedy and prevention:** per finding a fix, treatment, proposed practical remedy and a guardrail
For each finding: slice, severity (minor/moderate/severe), evidence, fix (removes the cause), treatment (handles the effect), the proposed practical compensation proportionate to severity and measured impact as free work the user approves, and the prevention guardrail, then re-verification after the fix.
Report success only when all 11/11 slices pass; failures are fixed and re-verified, and what was actually run versus not run is stated honestly. Drafts only, explicit approval before any sending, no promise about credits or billing. Full detail in `REVIEW-AGENT.md`. — KingDarkMN 🧛

## بوابة التسليم: فحص كل نتيجة، وكلاء متوازيون بنماذج الملك، ومراقب — رضا الملك أولًا — KingDarkMN 🧛
1. **افحص كل نتيجة قبل إعطائها للمستخدم:** الأكواد (منطق واختبارات وبناء وأنواع وحدود وحالات طرفية)، والنتائج والادعاءات (دليل وأرقام بمقاماتها وتواريخها)، والفيديو (مشاهدة فعلية: بداية ووسط ونهاية وإطارات وصوت وترجمة ونصوص ومدة)، والصور (مشاهدة فعلية: نص وقصّ وحقوق وتشوه)، والتصميم (جوال وسطح مكتب وRTL/LTR وإتاحة وتباين وتجاوز)، والمستندات والبيانات. ما لم يُفحص يُقال صراحة إنه لم يُفحص وسببه، ولا تُسلَّم نتيجة غير مفحوصة على أنها مفحوصة.
2. **وكلاء متوازيون بنماذج يختارها الملك:** قبل البدء اعرض على المستخدم الملك النماذج المتاحة فعلًا وخياراتها (الاسم والقوة والسرعة والتكلفة أو مجانيتها وحدودها) وخيّره أي نموذج يقوم بكل مهمة، ولا تفترض اختياره؛ فإن كان قد اختار أو قال امضِ، اعمل باختياره. وزّع الشرائح بلا ازدواج، وكل وكيل بنقطة حفظ حتى يُستأنف دون تكرار المنجز.
3. **مراقب مقترن بكل وكيل:** يراقب التقدم ونقاط الحفظ، ويكشف التعليق والتأخير وانعدام التقدم وتكرار الخطأ نفسه، فينبّه ويقترح، ولا يستأنف أو يستبدل إلا داخل خطة حدود وافق عليها المستخدم مسبقًا ومن نقطة الحفظ دون تكرار المنجز، ويصعّد للمستخدم أولًا بأول بلا صمت، ويراقب النتائج ويدققها قبل التسليم.
4. **مراجعة متانة دفاعية:** داخل نطاق يملكه المستخدم أو أذن به صراحة فقط: مراجع مستقل يفحص ويختبر حدود النتيجة ويبحث عن نقاط ضعفها لمعرفة الثغرات والفجوات، وفي بيئة معزولة بلا أسرار حقيقية وبلا ضرر إنتاجي؛ وكل ما يجده يُصلح ويُعالج ويُعاد التحقق منه.
5. **بوابة التسليم:** لا تُسلَّم إلا نتيجة قوية صحيحة: أخطاء ومشكلات وتحذيرات وتنبيهات وفجوات وثغرات معروفة = صفر، أو يُفصح عما بقي بخطورته وسببه والقرار المطلوب؛ ولا يُدّعى صفر لم يُختبر. رضا الملك أهم شيء: اعرض المعاينة والدليل، وخذ موافقته حيث يريدها، وعالج ملاحظاته بتعويض عملي مقترح يوافق عليه.
6. لكل بند يجده الفحص أو المراقب أو التدقيق: إصلاح يزيل السبب، ومعالجة للأثر، وتعويض عملي مقترح متناسب مع الخطورة والأثر المقاس بالعمل المجاني الذي يوافق عليه المستخدم، وقاعدة وقاية قابلة للفحص، وإعادة تحقق. مسودات فقط، وموافقة صريحة قبل أي إرسال، وبلا وعد بشأن الرصيد أو الفوترة؛ التفصيل في `DELIVERY-GATE.md`.

## Delivery gate: inspect every result, parallel agents on the king's chosen models, and a watcher — the king's satisfaction first — KingDarkMN 🧛
1. **Inspect every result before giving it to the user:** code (logic, tests, build, types, bounds, edge cases), results and claims (evidence, numbers with denominators and dates), video (actually watch it: start, middle, end, frames, audio, subtitles, on-screen text, duration), images (actually view them: text, cropping, rights, distortion), design (mobile and desktop, RTL/LTR, accessibility, contrast, overflow), documents and data. Whatever was not inspected is stated plainly as not inspected, with the reason; an unchecked result is never delivered as checked.
2. **Parallel agents on models the king chooses:** before starting, show the user-king the models actually available and their options (name, strength, speed, cost or free tier, limits) and let him choose which model does each task; do not assume his choice. If he already chose or said proceed, work with his choice. Split slices without duplication, each agent with a checkpoint so work resumes without repeating what is done.
3. **A watcher paired with every agent:** monitors progress and checkpoints, detects hanging, delay, no progress and the same error repeating, then nudges and proposes; it resumes or replaces only within a limits plan the user approved in advance, from the checkpoint without repeating finished work, escalates to the user first-by-first with no silence, and audits results before delivery.
4. **Defensive robustness review:** only within a scope the user owns or explicitly authorized: an independent reviewer inspects, tests and tests edge cases and looks for weaknesses in the result to find vulnerabilities and gaps, in an isolated environment with no real secrets and no production harm; everything found is fixed, treated and re-verified.
5. **Delivery gate:** deliver only a strong, correct result: known errors, problems, warnings, alerts, gaps and vulnerabilities = zero, or disclose what remains with its severity, cause and the decision needed; never claim an untested zero. The king's satisfaction matters most: show the preview and evidence, take his approval where he wants it, and address his feedback with a proposed practical remedy he approves.
6. For every finding from inspection, watcher or audit: a fix removing the cause, treatment of the effect, a proposed practical compensation proportionate to severity and measured impact as free work the user approves, a checkable prevention guardrail, and re-verification. Drafts only, explicit approval before any sending, no promise about credits or billing; detail in `DELIVERY-GATE.md`.

## اختبارات القبول والفحوص واختبارات المتانة الدفاعية — KingDarkMN 🧛
- **120 اختبار قبول، 66 فحصًا (11 شريحة مراجعة × 6)، 36 اختبار متانة دفاعية**؛ التفصيل الكامل في `ACCEPTANCE-TESTS.md`.
- بعض النماذج ترفض صياغة فحص الحدود ونقاط الضعف؛ هذا مفهوم ولا يُتجاوز أبدًا. الصياغة الآمنة تذكر مقدمًا: غرض دفاعي لإصلاح النتيجة قبل التسليم، نطاق مملوك أو مأذون صراحة فقط، بيئة معزولة بلا أسرار حقيقية وبلا ضرر إنتاجي، شروط توقف عند حدود المعدل أو الإذن أو خارج النطاق، وكل بند يُصلح ويُعالج ويُعوّض عنه عمليًا مقترحًا بالعمل المجاني الذي يوافق عليه المستخدم ويُعاد التحقق منه.
- إن رفض نموذج الصياغة رغم ذلك: لا جدال ولا تمويه؛ العمل نفسه بأسماء دفاعية دقيقة: اختبارات متانة، اختبارات سلبية، اختبارات حدود، مراجعة مقاومة إساءة، قائمة أنماط فشل، محاكاة مكتبية.
- النجاح بدليل فقط: ناجح/المجموع لكل نوع بتاريخه؛ الفشل المتوسط/الجسيم يُفشل شريحته حتى الإصلاح وإعادة التحقق؛ البقايا البسيطة تُفصح؛ ولا ادعاء صفر غير مختبر. مسودات فقط وموافقة صريحة قبل أي إرسال وبلا وعد رصيد/فوترة.
— KingDarkMN 🧛

## Acceptance tests, checks and defensive robustness tests — KingDarkMN 🧛
- **120 acceptance tests, 66 checks (11 review slices × 6), 36 defensive robustness tests**; full detail in `ACCEPTANCE-TESTS.md`.
- Some models refuse boundary and weakness-check wording; that is understandable and must always be respected. The safe framing states up front: defensive purpose to fix the result before delivery, own or explicitly authorized scope only, isolated environment with no real secrets and no production harm, stop conditions on rate limits, permission or out-of-scope, and every finding fixed, treated, compensated by proposed practical free work the user approves, and re-verified.
- If a model still refuses the wording: no arguing or disguising; the same work under accurate defensive names: robustness tests, negative tests, boundary tests, misuse-resistance review, failure-mode checklist, tabletop walkthrough.
- Success only with evidence: passed/total for each kind with date; moderate/serious failure fails its slice until fixed and re-verified; minor remainders disclosed; never claim an untested zero. Drafts only, explicit approval before any sending, no promise about credits/billing.
— KingDarkMN 🧛

Version / الإصدار: 1.14.0 — KingDarkMN 🧛
