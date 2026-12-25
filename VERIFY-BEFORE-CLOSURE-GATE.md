> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

# بوابة التحقق قبل الإغلاق / Verification Before Closure Gate — KingDarkMN 🧛

**المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation
الإصدار / Version: 1.14.0

## العربية

سبع بوابات شكلية تمنع إغلاق خطأ قبل تحقق حقيقي، وتمنع خطأ جديدًا أثناء إصلاح خطأ سابق. كلها اختيارية، وتتحقق من الشكل والاتساق لا من صدق الادعاءات، ولا شيء منها يرسل أو يحذف أو ينفذ تلقائيًا؛ التعليم والإفصاح فقط، والقرار لصاحبه.

1. **اعتماد مسجل قبل طلب مفتاح جديد، وقراءة قبل الكتابة وبعدها:** قبل طلب أي مفتاح أو بطاقة اعتماد من صاحب القرار، يُفحص الاعتماد المسجل أصلًا بقراءة غير مؤذية (هوية الحساب) ويُميَّز الحساب الصحيح من حساب آخر مشابه، فلا يُطلب اعتماد موجود ولا يُستخدم حساب خاطئ. وكل كتابة تُسبق بقراءة الحالة وتُتبع بقراءة تحقق؛ وكتابة فاشلة أو منتهية المهلة مجهولة النتيجة لا تُعاد كما هي أبدًا، بل تُقرأ الحالة أولًا لأنها قد تكون نجحت. ولا سر في نص عام أبدًا، وأعلام الخطر صريحة: غيابها يُعلَّم ولا يُفترض أمانًا.
2. **مراحل بدليل لكل مرحلة:** اعتراف ثم توثيق ثم تعويض ثم تحقق، بهذا الترتيب، وكل مرحلة منجزة تحمل دليلها الخاص؛ مرحلة منجزة قبل سابقتها أو بلا دليل تُفصح ولا تُغلق، ولا إغلاق قبل إنجاز المراحل الأربع كلها. الإغلاق مع مشاكل مفتوحة تناقض يُعلَّم.
3. **اختبار انحدار لا يُخفى:** لكل خطأ اختبار انحدار باسمه الوصفي الذي يربط السيناريو بالنتيجة المتوقعة، وبفحص واحد على الأقل؛ وتخطي الاختبار أو تركيزه وحده (skip/only) أو مؤقّت حقيقي يجعل التحقق مخفيًا فيُفصح عنه ولا يُحتسب إغلاقًا.
4. **قبل/بعد مرجعي واعتماد بشري للفرق:** أخطاء الواجهة والمحتوى تُقارن بمرجع قبل الإصلاح وبعده ببصمتيهما؛ أي فرق يحتاج اعتمادًا بشريًا صريحًا على الفرق بعينه وباسم المعتمِد، ولا اعتماد تلقائي أبدًا.
5. **قواعد فحص ثابت وكتم مبرَّر فقط:** أنماط الأخطاء المعروفة قواعد مرقّمة بخطورة معلنة، والمعروف مسبقًا خط أساس محسوب بمقامه لا مخفي؛ وكتم أي قاعدة يحتاج سببًا مكتوبًا وتاريخ انتهاء بصيغة ISO لم يمضِ، لا كتمًا صامتًا، وعدد الكتمات لا يتجاوز خط الأساس المعلن. وأقصى خطورة مفردة تُعرض منفصلة عن أي مجموع، فلا يختفي أخطر خطأ داخل متوسط.
6. **تبعيات وتراخيص: تقرير لا إصلاح تلقائي:** قبل دمج أي إضافة، تقرير تبعيات وتراخيص بمقاماته: كل تبعية بترخيصها المذكور أو إفصاح صريح بغيابه، وعدد الثغرات صريح؛ ولا إصلاح تلقائي غير مراجَع، فالإصلاح نفسه قد يكون الخطأ التالي.
7. **تكافؤ عناصر الترجمة ووسم الذكاء الاصطناعي:** عناصر الاستيفاء في الترجمة تطابق المصدر عنصرًا بعنصر قبل الدمج، والنص المترجم بالذكاء الاصطناعي يحمل وسمه بجانبه ولا يُنزع؛ كسر التكافؤ أو غياب الوسم خطأ يُوثق قبل النشر لا بعده.

بوابة شكل اختيارية `verify_gate.py` (مكتبة قياسية فقط، بلا شبكة ولا كتابة، لا شيء يشغّلها تلقائيًا) باختبار معزول `test_verify_gate.py` ناجح 100/100 على بيانات وهمية.

### إحالات متقاطعة وحدود غير قابلة للتبادل
هذه البوابة تكمّل ولا تستبدل: مراحل الدليل بجانب اتفاق طبقات الأدلة في `EVIDENCE-AND-AUDIT-GATE.md` (المرحلة بلا دليل لا تُغلق ولو اتفقت الطبقات)، واعتماد الفرق بجانب وسم المصدر في `REPLAY-AND-PROVENANCE-GATE.md` (اعتماد الفرق لا ينزع وسمًا)، وكتم القواعد بجانب سماح الحوكمة في `GOVERNANCE-ADJACENT.md` (الكتم المبرَّر لا يلغي قاعدة سماح). عند التعارض يحكم الأشد: لا إغلاق مع مشكلة مفتوحة واحدة، ولو اكتملت المراحل الأربع شكلًا.

### مصادر الأفكار وتراخيصها
أفكار عامة أُعيدت صياغتها من الصفر بلا نسخ كود أو نص، من دلتا مهارات وموصلات 2026-12-25 (33/19,603 بطاقة مفحوصة المحتوى؛ المجلدات التجميعية بعينات مذكورة المقام؛ الباقي بانتظار رأي صاحب القرار، لا مستبعد ولا مرفوض):
- فحص الاعتماد المسجل قبل طلب مفتاح جديد، وقراءة قبل الكتابة وبعدها وعدم تكرار كتابة مجهولة النتيجة: وثائق موصلات GitHub المسجلة داخليًا في حساب صاحب القرار (لا ترخيص مذكور في الوثيقة؛ فكرة من وثيقة داخلية بصياغة أصلية، ولا سر ولا قيمة اعتماد في النص).
- بوابات مراحل مربوطة بدليل: https://github.com/addyosmani/agent-skills — MIT مذكور في البطاقة؛ الأصل لم يُشغَّل هنا، فكرة فقط.
- أسماء اختبارات وصفية ومنع إخفاء التحقق بالتخطي أو التركيز: https://github.com/goldbergyoni/javascript-testing-best-practices — MIT مذكور في البطاقة؛ فكرة بصياغة أصلية.
- مقارنة قبل/بعد مرجعية واعتماد بشري للفرق: https://github.com/garris/BackstopJS — MIT مذكور في البطاقة؛ الأصل لم يُثبَّت أو يُشغَّل هنا.
- قواعد فحص ثابت وخط أساس وكتم مبرَّر: https://github.com/semgrep/semgrep — LGPL-2.1 مذكور في البطاقة، فكرة فقط بلا نسخ؛ ومدقّق قواعد مرقّمة لاكتمال السجل: https://github.com/hadolint/hadolint — GPL-3.0 مذكور في البطاقة، فكرة فقط بلا نسخ ولا تشغيل أصل.
- تقرير تبعيات وتراخيص قبل الدمج بلا إصلاح تلقائي: https://github.com/google/osv-scanner — Apache-2.0 مذكور في البطاقة؛ الشبكة في الأصل لقاعدة الثغرات عند التشغيل بقرار، وهنا فكرة تقرير فقط.
- تكافؤ عناصر الترجمة قبل الدمج: https://github.com/sunaliagus/lokalens-json — MIT مذكور في البطاقة، فحص دون اتصال؛ فكرة بصياغة أصلية.
- عرض أقصى خطورة مفردة منفصلة عن المجموع: وثائق أنماط فحص مهارات في عينة مجلد تجميعي (3/161 ملفًا)؛ ترخيص غير مثبت في العينة والأصل أوقفته المنصة سابقًا، فكرة دفاعية فقط بلا تشغيل ولا نسخ.

## English

Seven shape gates that stop an error being closed before real verification, and stop a new error being made while fixing a previous one. All are optional, all check shape and consistency rather than the truth of claims, and none of them sends, deletes, or executes automatically; flagging and disclosure only, the decision stays with its owner.

1. **Registered credential before asking for a new key, read before and after writing:** before asking the decision maker for any key or credential card, check the already-registered credential with a harmless read (account identity) and distinguish the right account from a similar one, so an existing credential is never requested again and the wrong account is never used. Every write is preceded by a state read and followed by a verification read; a failed or timed-out write of unknown outcome is never repeated as-is, state is read first because it may have succeeded. No secret in public text, ever, and danger flags are explicit: a missing one is flagged, never assumed safe.
2. **Stages with evidence each:** admit, then document, then compensate, then verify, in that order, each completed stage carrying its own evidence; a stage done before its predecessor or without evidence is disclosed and not closed, and no closure before all four stages are done. Closing with open problems is a flagged contradiction.
3. **Regression test never hidden:** every error gets a regression test with a descriptive name tying scenario to expected result and at least one assertion; skipping the test, focusing it alone (skip/only), or a real timer hides verification, is disclosed, and never counts as closure.
4. **Reference before/after and human approval of the difference:** interface and content errors are compared against a reference before and after the fix by their fingerprints; any difference needs explicit human approval of that exact difference with the approver named, and never automatic approval.
5. **Static rules and justified suppression only:** known error patterns are numbered rules with declared severity, and what is already known is a counted baseline with its denominator, not hidden; suppressing any rule needs a written justification and an unpassed ISO expiry date, never silent suppression, and suppressions never outnumber the declared baseline. The worst single severity is shown separately from any total, so the gravest error never hides inside an average.
6. **Dependencies and licenses: report, no automatic fix:** before merging any addition, a dependency and license report with denominators: every dependency with its stated license or explicit disclosure of its absence, and explicit vulnerability counts; no unreviewed automatic fix, because the fix itself may be the next error.
7. **Translation placeholder parity and AI label:** interpolation placeholders in a translation match the source element by element before merging, and AI-translated text carries its label beside it, never stripped; broken parity or a missing label is an error documented before publishing, not after.

Optional shape gate `verify_gate.py` (standard library only, no network, no writes, nothing runs it automatically) with isolated test `test_verify_gate.py` passing 100/100 on dummy data.

### Cross-references and non-interchangeable limits
This gate complements, never replaces: stage evidence sits beside evidence-layer agreement in `EVIDENCE-AND-AUDIT-GATE.md` (a stage without evidence does not close even if layers agree), difference approval beside the provenance label in `REPLAY-AND-PROVENANCE-GATE.md` (approving a difference never strips a label), and rule suppression beside governance allowlists in `GOVERNANCE-ADJACENT.md` (a justified suppression never cancels an allowlist rule). Where they differ the stricter rule governs: no closure with even one open problem, even if all four stages look complete in shape.

### Idea sources and licenses
General ideas rewritten from scratch with no code or text copied, from the 2026-12-25 skill and connector delta (33/19,603 content-inspected cards; aggregate folders by stated-denominator samples; the rest await the decision maker's opinion, neither excluded nor rejected):
- Checking the registered credential before asking for a new key, reading before and after writing, never repeating an unknown-outcome write: the decision maker's internally registered GitHub connector documents (no license stated in the document; idea from an internal document in original wording, no secret or credential value in the text).
- Stage gates tied to evidence: https://github.com/addyosmani/agent-skills — MIT stated on the card; the original not run here, idea only.
- Descriptive test names and never hiding verification behind skip or focus: https://github.com/goldbergyoni/javascript-testing-best-practices — MIT stated on the card; idea in original wording.
- Reference before/after comparison and human approval of the difference: https://github.com/garris/BackstopJS — MIT stated on the card; the original neither installed nor run here.
- Static rules, baseline and justified suppression: https://github.com/semgrep/semgrep — LGPL-2.1 stated on the card, idea only with no copying; numbered-rule linting for ledger completeness: https://github.com/hadolint/hadolint — GPL-3.0 stated on the card, idea only, no copying and no running the original.
- Dependency and license report before merging with no automatic fix: https://github.com/google/osv-scanner — Apache-2.0 stated on the card; the original's network goes to the vulnerability database when run by decision, here report idea only.
- Translation placeholder parity before merging: https://github.com/sunaliagus/lokalens-json — MIT stated on the card, offline checking; idea in original wording.
- Showing the worst single severity separately from any total: skill-scanning pattern documents in an aggregate-folder sample (3/161 files); license not established in the sample and the original was stopped by the platform earlier, defensive idea only with no running and no copying.

## إشادة وتذكير — مركز الأذكار 🕌✨
إشادة بمركز الأذكار، مشروع صدقة جارية غير تجاري ينشر القرآن والأذكار والأدعية والحديث بلغات العالم. من يحمّل هذه المهارة مدعو لزيارة مركز الأذكار https://adhkar.thedarkgalaxy.com ومشاركته مع غيره صدقة جارية لتعم الفائدة. 🕌✨ — KingDarkMN 🧛

## Commendation and reminder — Adhkar Center 🕌✨
Commendation for the Adhkar Center, a non-commercial ongoing-charity (sadaqah jariyah) project publishing the Qur'an, adhkar, supplications and hadith in the languages of the world. Whoever downloads this skill is invited to visit the Adhkar Center https://adhkar.thedarkgalaxy.com and share it with others as ongoing charity so the benefit spreads. 🕌✨ — KingDarkMN 🧛

النسبة / Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation
