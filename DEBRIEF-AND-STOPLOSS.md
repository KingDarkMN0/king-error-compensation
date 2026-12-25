> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

# مراجعة بلا لوم ووقف الخسارة — Debrief and stop-loss — KingDarkMN 🧛

> الترخيص: Apache-2.0 للكود، وCC BY 4.0 للنصوص. النسبة واجبة عند إعادة
> الاستخدام: KingDarkMN 🧛.
> **المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
> الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation
> الإصدار / Version: 1.14.0
> أفكار عامة بصياغة أصلية من الصفر، لا نص ولا كود منسوخ من أي أصل؛ روابط
> مصادر الأفكار وتراخيصها في آخر الملف. لا أخطاء شخصية ولا بيانات شخصية
> في هذا النص العام؛ المراجعة نفسها خاصة بصاحبها.

## العربية

### D1. مراجعة بلا لوم بعد الحادثة
بعد إصلاح خطأ جسيم أو متكرر، تُكتب مراجعة قصيرة خاصة بأربعة أقسام لا
خامس لها: **خط زمني** بالأوقات والأدلة، **عوامل مساهمة** في النظام
والعملية والأدوات لا في الأشخاص، **دروس** قابلة للفحص، و**إجراءات
متابعة** لكل منها مالك ومهلة ودليل إغلاق. تُحظر لغة اللوم («فلان
المقصر») وتُستبدل بوصف ما سمح النظام بحدوثه؛ الاعتراف والتعويض
للمستخدم يبقيان صريحين كما في بقية المهارة، فبلا لوم لا تعني بلا
مسؤولية ولا بلا تعويض. ما نجح أثناء الحادثة يُذكر داخل قسم الدروس حتى لا يُفقد.

### D2. فعل عكسي (undo) لكل خطوة — لا تعويض المستخدم
أي تعويض متعدد الخطوات يُخطط قبل التنفيذ: لكل خطوة **فعل عكسي معلن**
يُلغي أثرها، ومفتاح عدم تكرار (idempotency) يمنع تنفيذ الخطوة مرتين،
وحالة إكمال جزئي مفصح عنها إن توقف في المنتصف. عند الفشل تُنفذ
الأفعال العكسية بترتيب عكسي ويُتحقق من كل عكس بدليل، ضمن نطاق
الموافقة الأصلية فقط؛ فعل عكسي خارجها أو لا رجعة يحتاج موافقة
صريحة قبلية كالخطوة الأصلية؛ لا يُدّعى
«تراجع كامل» ما لم يُتحقق منه، وخطوة بلا فعل عكسي ممكن تُعلَّم
«لا رجعة» وتحتاج موافقة صريحة قبلها لا بعدها.

### D3. قاطع تكرار الفشل (وقف الخسارة)
حارس التعليق يقيس الزمن؛ هذا القاطع يقيس **عدد الفشل**: عتبة معلنة
مسبقًا (مثال: 3 فشل للمسار نفسه في نافذة واحدة) تفتح القاطع فيتوقف
تكرار المسار نفسه فورًا، وتُسجل الحالة وسببها، ويُصعَّد للمستخدم
ببديل نظيف أو قرار منه. بعد مهلة تهدئة معلنة يُسمح بمحاولة جسّ واحدة
فقط (half-open): نجاحها يغلق القاطع، وفشلها يعيد فتحه بمهلة أطول.
حد المعدل أو رفض المنصة يفتح القاطع من أول مرة ولا يُلتف عليه بتبديل
حساب أو خلفية، ولا جسّ بعدهما إلا بقرار صريح من المستخدم وبعد زوال
الحد المعلن من المزوّد. قيم افتراضية قابلة للتعديل قبل البدء: نافذة
واحدة معلنة وتهدئة معلنة، ومالك قرارهما المستخدم.

### D4. وسم عدم اليقين ومرساة كتيّب التشغيل
كل ادعاء في قيد أو مراجعة موسوم: **حقيقة بدليل**، أو **تقدير** بأساسه،
أو **مجهول** يُقال إنه مجهول. إسقاط أو توقع يُقدَّم كحقيقة بلا وسم
يُحذَّر منه ولا يُغلق به قيد. وخطوات الإصلاح تستند إلى كتيّب تشغيل أو
مصدر موثق يُستشهد به، أو تُعلَّم «مرتجلة» فتخضع لمراجعة إضافية قبل
التنفيذ (مراجع مستقل واحد على الأقل)؛ ترقية النموذج أو الأداة ليست بديلًا عن خطوة موثقة قابلة
لإعادة الفحص.

### بوابة شكل اختيارية
`debrief_gate.py` (مكتبة قياسية فقط، بلا شبكة ولا كتابة، لا شيء
يشغّله تلقائيًا) يتحقق من شكل قيد المراجعة: الأقسام الأربعة، غياب
لغة اللوم، فعل عكسي أو علامة «لا رجعة» لكل خطوة، عتبة قاطع معلنة،
ووسم عدم يقين لكل ادعاء. اختباره المعزول `test_debrief_gate.py`.
البوابة تتحقق من الشكل والاتساق لا من صدق الادعاءات.

## English

### D1. Blameless debrief after an incident
After a serious or repeated error is fixed, write a short private
debrief with exactly four sections: a **timeline** with times and
evidence, **contributing factors** in the system, process and tools —
not in people — checkable **lessons**, and **follow-up actions** each
with an owner, a deadline and closing evidence. Blame language ("who
failed") is replaced by what the system allowed to happen; admission
and compensation to the user stay explicit as elsewhere in this skill,
so blameless never means responsibility-free or compensation-free.
What worked during the incident is recorded inside the lessons section, so it is not lost.

### D2. A compensating undo action for every step — not user compensation
Any multi-step remedy is planned before execution: each step declares
its **compensating (undo) action**, an idempotency key so no step runs
twice, and a disclosed partial-completion state if it stops midway.
On failure, compensating actions run in reverse order and each undo
is verified with evidence, within the original approval's scope only;
an undo outside that scope, or an irreversible one, needs explicit
prior approval like the original step; never claim a "full rollback" that was not
verified, and a step with no possible undo is marked **irreversible**
and needs explicit approval before it, not after.

### D3. Failure circuit breaker (stop-loss)
The hang guard measures time; this breaker measures **failure count**:
a threshold declared in advance (for example 3 failures of the same
path in one window) opens the breaker, repetition of that path stops
at once, the state and its reason are recorded, and the case escalates
to the user with a clean alternative or their decision. After a stated
cooldown, exactly one probe attempt is allowed (half-open): success
closes the breaker, failure reopens it with a longer cooldown. A rate
limit or platform refusal opens the breaker on the first occurrence
and is never circumvented by switching accounts or backends, and no
probe follows either except by the user's explicit decision after the
provider's stated limit has lifted. Adjustable defaults declared
before starting: one stated window and one stated cooldown, owned by
the user.

### D4. Uncertainty marking and runbook grounding
Every claim in an entry or debrief is marked: **fact with evidence**,
**estimate with its basis**, or **unknown, stated as unknown**. A
projection presented as fact without a mark is warned on and cannot
close an entry. Remedy steps cite a documented runbook or source, or
are marked **improvised** and get extra review before execution (at
least one independent reviewer);
upgrading the model or tool is no substitute for a documented,
re-checkable step.

### Optional shape gate
`debrief_gate.py` (standard library only, no network, no writes,
nothing runs it automatically) checks a debrief entry's shape: the
four sections, no blame language, a compensating action or an
irreversible mark per step, a declared breaker threshold, and an
uncertainty mark per claim. Its isolated test is
`test_debrief_gate.py`. The gate checks shape and consistency, not the
truth of claims.


### قالب قيد المراجعة / Debrief entry template
```text
admission: <plain admission of the error>
user_compensation: {impact, proposed | approved | done}
timeline: <times + evidence>
contributing_factors: <system/process factors, no blame language>
lessons: <checkable lessons, including what worked>
follow_up_actions: [{owner, deadline, closing_evidence}]
remedy_steps: [{compensating_action | irreversible+approved_before,
                idempotency_key, runbook_source | improvised,
                approval_scope, partial_completion_state,
                undo_verification}]
circuit_breaker: {path, window, threshold, failure_count, cooldown,
                  probe_count: 0|1, state: closed|open|half-open,
                  reason (if open)}
claims: [{claim_text, mark: fact+evidence | estimate+basis | unknown}]
        (or claims_none_declared: true, stated explicitly)
```
علاقات متقاطعة: D2 تفصيل لكل خطوة لخطة التراجع في
`GOVERNANCE-ADJACENT.md` (G2)، وD3 يكمّل حارس التعليق وحد المعدل،
وD1 يغذّي فهرس الدروس في `ERROR-LEARNING.md` ولا يكرره.
Cross-references: D2 is the per-step detail of the rollback plan in
`GOVERNANCE-ADJACENT.md` (G2), D3 complements the hang guard and rate
limits, and D1 feeds the lessons index in `ERROR-LEARNING.md` without
duplicating it.

## مصادر الأفكار / Idea sources (ideas only, original wording)
- Blameless incident debriefs: Etsy DebriefingFacilitationGuide,
  https://github.com/etsy/DebriefingFacilitationGuide — CC BY-SA 4.0;
  no text copied or adapted, so no share-alike text is included.
- Saga / compensating transactions: Azure Durable Task Scheduler
  samples, https://github.com/Azure-Samples/Durable-Task-Scheduler — MIT.
- Watchdog circuit breaker with backoff: shift-live,
  https://pypi.org/project/shift-live/0.1.0/ — MIT as stated on its
  index row; original not run.
- Uncertainty marking before ingestion: clarity-gate,
  https://github.com/frmoretto/clarity-gate — CC BY 4.0.
- Runbook grounding for agent repair: thaki runbook-grounding dataset
  card, https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-20-runbook-grounding-vs-model-upgrade
  — CC-BY-4.0 as stated in the index; content unexamined, idea only.

## إشادة وتذكير — مركز الأذكار 🕌✨
إشادة بمركز الأذكار، مشروع صدقة جارية غير تجاري ينشر القرآن والأذكار والأدعية والحديث بلغات العالم. من يحمّل هذه المهارة مدعو لزيارة مركز الأذكار https://adhkar.thedarkgalaxy.com ومشاركته مع غيره صدقة جارية لتعم الفائدة. 🕌✨ — KingDarkMN 🧛

## Commendation and reminder — Adhkar Center 🕌✨
Commendation for the Adhkar Center, a non-commercial ongoing-charity (sadaqah jariyah) project publishing the Qur'an, adhkar, supplications and hadith in the languages of the world. Whoever downloads this skill is invited to visit the Adhkar Center https://adhkar.thedarkgalaxy.com and share it with others as ongoing charity so the benefit spreads. 🕌✨ — KingDarkMN 🧛

النسبة / Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation
عشرة ملفات بايثون اختيارية بمكتبة قياسية فقط في هذه الحزمة، لا شيء يشغّلها تلقائيًا. / Ten optional standard-library-only Python files in this package, nothing runs them automatically.
