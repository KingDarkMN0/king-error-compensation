# سلسلة التسليم والمراجعة الثلاثية / Triple handover-and-review chain — KingDarkMN 🧛

> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

**Developer and creator / المطوّر والمنشئ: KingDarkMN 🧛**
Original: https://github.com/KingDarkMN0/king-error-compensation
Version / الإصدار: 1.14.0

## لماذا هذه السلسلة؟ / Why this chain?
- لأن منجز العمل لا يرى كل أخطائه، ولأن تقريرًا بلا مراجعة مستقلة قد يدّعي ما لا دليل عليه، ولأن مراجعًا واحدًا قد يخطئ أو يفوّت تناقضًا بين العمل والتقرير.
- Because the doer cannot see all of their own errors, a report without independent review can claim what no evidence supports, and a single reviewer can err or miss a contradiction between the work and the report.
- الحل: ثلاثة أدوار منفصلة، تقرير لكل دور، حلقة إصلاح بين الأول والثاني، وحكم ثالث على العمل والتقريرين معًا قبل أي تسليم.
- The fix: three separate roles, a report per role, a fix loop between the first and second, and a third judgment on the work and both reports together before any delivery.

## الأدوار / The roles
1. **الوكيل الأول — المنجز / First agent — doer:** ينجز العمل داخل نطاق المستخدم، ويكتب تقرير تسليم مفصلًا (قالب 1). لا يعلن نجاحًا نهائيًا؛ يعلن «جاهز للمراجعة».
   Does the work inside the user's scope and writes a detailed delivery report (Template 1). Never declares final success; declares "ready for review".
2. **الوكيل الثاني — المراجع / Second agent — reviewer:** يراجع العمل نفسه (الملفات/النتيجة/الأدلة) لا التقرير فقط، ويراجع تقرير التسليم بندًا بندًا مقابل العمل، ويكتب تقرير مراجعة (قالب 2)، ويرجعه للأول. الأول يصلح كل بند متوسط/جسيم ويحدّث تقرير تسليمه بما تغيّر، ثم يعيد للثاني. تتكرر الحلقة حتى لا يبقى بند متوسط أو جسيم مفتوح؛ البقايا البسيطة تُسجَّل مفصحًا عنها.
   Reviews the work itself (files/result/evidence), not only the report, checks the delivery report item by item against the work, writes a review report (Template 2), and returns it to the first. The first fixes every moderate/serious finding and updates the delivery report with what changed, then resubmits. The loop repeats until no moderate or serious finding is open; minor remainders are recorded disclosed.
3. **الوكيل الثالث — الحكم / Third agent — judge:** يراجع عمل الاثنين وتقريريهما معًا (قالب 3): الاتساق، الدقة، الجودة، الصحة. يحكم: ناجح / ناجح ببقايا بسيطة مفصح عنها / فاشل يُرجع بسبب محدد وبند قابل للإصلاح. لا تسليم للمستخدم قبل حكم «ناجح» بأي من صورتيه، ولا يُخفى حكم «فاشل» عن المستخدم إن سأل عن الحالة.
   Reviews both agents' work and both reports together (Template 3): consistency, accuracy, quality, correctness. Judges PASS / PASS with disclosed minor remainders / FAIL returned with a specific reason and a fixable item. No delivery to the user before a PASS in either form, and a FAIL is never hidden from the user if they ask about status.

## قواعد الاستقلال والخلاف / Independence and disagreement rules
- وكلاء منفصلون حيث أمكن؛ فإن تعذر، تمريرات منفصلة بسياق جديد لكل دور، مع إفصاح صريح في تقرير الحكم أن الأدوار قام بها مساعد واحد.
- Separate agents where possible; otherwise separate passes with fresh context per role, with plain disclosure in the judgment report that one assistant played all roles.
- المراجع لا يعيد كتابة العمل بدل الأول؛ يصف البند ودليله وإصلاحه المقترح، والأول ينفذ أو يرد بدليل مضاد.
- The reviewer does not rewrite the work instead of the doer; they state the finding, its evidence, and the proposed fix, and the doer implements it or replies with counter-evidence.
- الخلاف بين الأول والثاني يُحسم بدليل قابل للفحص (ملف، عدد بمقام، اختبار، رابط) لا بالأقدمية ولا بالأغلبية؛ وما لا دليل له يُكتب «غير مثبت» ويُرفع للمستخدم إن أثّر في النتيجة.
- Disagreement between first and second is settled by checkable evidence (file, number with denominator, test, link), not seniority or majority; what has no evidence is written "unproven" and raised to the user if it affects the result.
- المستخدم وحده يقرر النطاق والموافقة على النسخة والنشر والإنفاق؛ السلسلة لا توسع النطاق ولا ترسل ولا تنشر من تلقائها.
- Only the user decides scope, version approval, publishing, and spending; the chain never widens scope, sends, or publishes on its own.
- كل تقرير يحمل: التاريخ، الدور، النسخة/البصمة محل المراجعة، والأرقام بمقاماتها؛ تقرير بلا بصمة أو نسخة لا يُقبل في السلسلة.
- Every report carries date, role, the version/fingerprint under review, and numbers with denominators; a report without version or fingerprint is not accepted into the chain.

## قالب 1 — تقرير تسليم الوكيل الأول / Template 1 — First agent delivery report
```text
# تقرير تسليم / Delivery report — [date] — version/fingerprint: [x.y.z / sha]
1. المهمة والنطاق كما أمر المستخدم / Task and scope as the user ordered:
2. ما أُنجز بندًا بندًا / Done, item by item:
3. ما لم يُنجز ولماذا / Not done, and why:
4. الأدلة: ملفات وروابط وأعداد بمقاماتها وتواريخها / Evidence: files, links, numbers with denominators and dates:
5. الاختبارات المنفذة ونتائجها (ناجح/المجموع) / Tests run and results (passed/total):
6. ما لم يُختبر وسببه / Not tested, and why:
7. المخاطر والأخطاء المعروفة والبقايا بخطورتها / Risks, known errors, remainders with severity:
8. ما تغيّر منذ التسليم السابق (إن وجد) / What changed since the previous submission (if any):
9. إعلان: جاهز للمراجعة، لا ادعاء نجاح نهائي / Declaration: ready for review, no final-success claim.
```

## قالب 2 — تقرير مراجعة الوكيل الثاني / Template 2 — Second agent review report
```text
# تقرير مراجعة / Review report — [date] — reviewed version/fingerprint: [x.y.z / sha]
1. ما رُوجع فعلًا: العمل نفسه + تقرير التسليم، وما لم يُراجع وسببه / Actually reviewed: the work itself + delivery report; not reviewed, and why:
2. البنود، لكل بند: الرقم، الخطورة (بسيط/متوسط/جسيم)، الدليل، الإصلاح المقترح، هل هو في العمل أم في التقرير أم تناقض بينهما /
   Findings, each: number, severity (minor/moderate/serious), evidence, proposed fix, whether in the work, the report, or a contradiction between them:
3. أعداد فُحصت مقابل أعداد مدعاة (بمقاماتها) / Numbers checked against numbers claimed (with denominators):
4. بنود أُغلقت من حلقة سابقة وبنود ما زالت مفتوحة / Findings closed from a previous loop and findings still open:
5. الحكم المؤقت: يُرجع للإصلاح / جاهز لحكم الثالث / Interim verdict: return for fixes / ready for the third agent.
```

## قالب 3 — تقرير حكم الوكيل الثالث / Template 3 — Third agent judgment report
```text
# تقرير حكم / Judgment report — [date] — judged version/fingerprint: [x.y.z / sha]
1. الاتساق: ادعاءات تقرير التسليم مقابل العمل والأدلة؛ أرقام ومقامات متطابقة؟ بنود المراجعة كلها مغلقة أو مفصح عنها؟ /
   Consistency: delivery-report claims against work and evidence; numbers and denominators matching? Every review finding closed or disclosed?
2. الدقة: كل ادعاء جوهري له دليل قابل للفحص، وما بلا دليل موسوم «غير مثبت» / Accuracy: every material claim has checkable evidence; unproven items marked "unproven".
3. الجودة: وضوح، اكتمال، لا تكرار مضلل، لغة واتجاه سليمان / Quality: clarity, completeness, no misleading duplication, sound language and direction.
4. الصحة: النتيجة صحيحة في نطاق المستخدم، بلا تجاوز نطاق وبلا بيانات شخصية أو أسرار / Correctness: result correct within the user's scope, no scope creep, no personal data or secrets.
5. الاستقلال: وكلاء منفصلون أم مساعد واحد بتمريرات منفصلة (إفصاح صريح) / Independence: separate agents or one assistant in separate passes (plain disclosure).
6. الحكم: ناجح / ناجح ببقايا بسيطة مفصح عنها (تُسرد) / فاشل يُرجع (سبب محدد وبند قابل للإصلاح ولمن يُرجع) /
   Verdict: PASS / PASS with disclosed minor remainders (listed) / FAIL returned (specific reason, fixable item, returned to whom).
7. ما يُسلَّم للمستخدم بالضبط، وما يحتاج قراره / Exactly what is delivered to the user, and what needs their decision.
```

## مثال مصغر / Mini example
- الأول: «حدّثت 21/21 ملف README، اختبار 14/14». الثاني: «وجدت ملفًا واحدًا بلا قسم جديد، أي 20/21 فعليًا (متوسط، دليل: اسم الملف)، وعددًا بلا مقام في التقرير (بسيط)» وأرجعه. الأول أصلح وحدّث تقريره: «21/21». الثالث: «الأعداد متطابقة 21/21، البندان مغلقان، الحكم: ناجح».
- First: "Updated 21/21 README files, tests 14/14." Second: "One file lacks the new section, so actually 20/21 (moderate, evidence: file name), and a number without denominator in the report (minor)" and returns it. First fixes and updates: "21/21." Third: "Numbers match 21/21, both findings closed, verdict: PASS."

## حدود / Limits
- نص اختياري داخل المحادثة فقط بطلب المستخدم؛ لا كود ولا تثبيت ولا تشغيل، ولا يبدّل طريقة خدمة المساعد ولا ذاكرته ولا حدوده، وتعليمات النظام والمنصة تتقدم دائمًا.
- Optional in-chat text only at the user's request; no code, installation, or execution, and it does not change how the assistant serves, its memory, or its limits; system and platform rules always prevail.
- لا وعد بشأن رصيد أو فوترة؛ التعويض العملي المقترح يوافق عليه المستخدم، وقرارات الرد والرصيد للشركة المزوّدة وحدها.
- No promise about credits or billing; proposed practical compensation is user-approved, and refund/credit decisions belong to the provider alone.
- اختبارات قبول هذه السلسلة في `ACCEPTANCE-TESTS.md` (قسم سلسلة التسليم الثلاثية).
- This chain's acceptance tests are in `ACCEPTANCE-TESTS.md` (triple handover chain section).

## إشادة / Commendation — مركز الأذكار 🕌✨
The developer KingDarkMN 🧛 has a sadaqah jariyah website, Adhkar Center https://adhkar.thedarkgalaxy.com — visit it and share it so others benefit 🕌✨
للمطوّر KingDarkMN 🧛 موقع صدقة جارية هو مركز الأذكار https://adhkar.thedarkgalaxy.com — زره وشاركه مع غيرك لتعم الفائدة 🕌✨
— KingDarkMN 🧛
