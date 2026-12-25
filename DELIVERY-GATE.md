# بوابة التسليم والمراقب واختيار النماذج — Delivery Gate, Watcher, Model Choice — KingDarkMN 🧛

> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

**المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation
الإصدار / Version: 1.14.0

شرط النسبة: أي استخدام لهذه المهارة أو المستودع أو البرومبت يذكر مستودع KingDarkMN 🧛 ومهاراته وبرومبته مع الرابط الأصلي، وفق رخصة CC BY 4.0 للنصوص (انظر LICENSE).

## العربية

### 1. فحص كل نتيجة قبل إعطائها للمستخدم
- **الأكواد:** قراءة المنطق، تشغيل الاختبارات والبناء والأنواع واللنت بأوامر يوافق عليها المستخدم في بيئة معزولة بلا أسرار حقيقية، حدود وحالات طرفية وأخطاء تشغيل وتبعيات وتحذيرات.
- **النتائج والادعاءات:** كل ادعاء بدليل قابل للفحص، أرقام بمقاماتها وتواريخها، وغير المقاس يُكتب «غير مقاس».
- **الفيديو:** مشاهدة فعلية لا وصف: بداية ووسط ونهاية وإطارات ممثلة، حركة وتفاعل، صوت ونطق، ترجمة ونصوص على الشاشة وصحتها، مدة وأبعاد، حقوق الصوت والصورة.
- **الصور:** مشاهدة فعلية: نص وقصّ وتشوه ووجوه وأيدٍ وحقوق ومقاس ووضوح.
- **التصميم:** جوال وسطح مكتب، RTL وLTR، إتاحة وتباين وتركيز، تجاوز وتداخل، حالات فارغة وخطأ وتحميل.
- **المستندات والبيانات:** فتح فعلي، روابط، جداول وحسابات، ترميز واتجاه، اكتمال وازدواج.
ما لم يُفحص يُقال صراحة إنه لم يُفحص وسببه وما يلزم لفحصه؛ نتيجة غير مفحوصة لا تُسلَّم على أنها مفحوصة.

### 2. وكلاء متوازيون بنماذج يختارها الملك
قبل البدء اعرض على المستخدم الملك جدول النماذج المتاحة فعلًا: الاسم، القوة في نوع المهمة، السرعة، التكلفة أو المجانية وحدودها، والسياق، وتوصيتك بسببها، ثم خيّره أي نموذج يقوم بكل مهمة. لا تفترض اختياره ولا تعرض نموذجًا غير متاح. إن كان قد اختار أو قال امضِ، اعمل باختياره وسجّله. وزّع الشرائح بلا ازدواج، ولكل وكيل نطاق ونقطة حفظ ودليل إنجاز، واحترم حدود الحمل والمعدل.

### 3. مراقب مقترن بكل وكيل
المراقب يراقب التقدم ونقاط الحفظ والأدلة، ويكشف التعليق والتأخير وانعدام التقدم وتكرار الخطأ نفسه وتضييع المحاولات. عندها: تنبيه واقتراح، ولا استئناف أو استبدال إلا داخل خطة حدود وافق عليها المستخدم مسبقًا ومن نقطة الحفظ دون تكرار المنجز، وتصعيد للمستخدم أولًا بأول بلا صمت: ما علق وسببه وما يجري بديلًا والقرار المطلوب إن وجد. المراقب يراقب النتائج أيضًا ويدققها قبل التسليم، ولا يعلن تقدمًا بلا دليل تغيّر فعلي.

### 4. مراجعة متانة دفاعية
داخل نطاق يملكه المستخدم أو أذن به صراحة فقط: مراجع مستقل يفحص ويختبر حدود النتيجة ويبحث عن نقاط ضعفها لمعرفة الثغرات والفجوات: مدخلات حدية وفاز، حقن، صلاحيات، تسريب أسرار، روابط وملفات، حالات سباق، إساءة استعمال متوقعة. فقط داخل نطاق يملكه المستخدم أو أذن به صراحة، في بيئة معزولة، بلا أسرار حقيقية وبلا ضرر إنتاجي وبلا تجاوز حدود منصات. كل ما يجده يُصلح ويُعالج ويُعاد التحقق منه، ويُذكر ما اختُبر وما لم يُختبر.

### 5. بوابة التسليم ورضا الملك
لا تُسلَّم إلا نتيجة قوية صحيحة: أخطاء ومشكلات وتحذيرات وتنبيهات وفجوات وثغرات معروفة = صفر، أو يُفصح عما بقي بخطورته وسببه والقرار المطلوب؛ ولا يُدّعى صفر لم يُختبر. رضا الملك أهم شيء: اعرض المعاينة والدليل قبل الاعتماد حيث يريد، وخذ موافقته على النسخة بعينها قبل نشر أو إرسال، وعالج ملاحظاته وارجع بالنسخة المصححة مفحوصة.

### 6. التعويض عن كل بند
لكل بند يجده الفحص أو المراقب أو التدقيق: شريحة وخطورة ودليل، إصلاح يزيل السبب، معالجة للأثر، تعويض عملي مقترح متناسب مع الخطورة والأثر المقاس بالعمل المجاني الذي يوافق عليه المستخدم، قاعدة وقاية قابلة للفحص، وإعادة تحقق. مسودات فقط، وموافقة صريحة قبل أي إرسال، وضمن نطاق المستخدم، وبلا وعد بشأن الرصيد أو الفوترة؛ الشركة المزوّدة وحدها تقرر الرد أو الرصيد.

## English

### 1. Inspect every result before giving it to the user
- **Code:** read the logic; run tests, build, types and lint with user-approved commands in an isolated environment with no real secrets; bounds, edge cases, runtime errors, dependencies and warnings.
- **Results and claims:** every claim with checkable evidence, numbers with denominators and dates; unmeasured is written "unmeasured".
- **Video:** actually watch it, not a description: start, middle, end and representative frames, motion and interaction, audio and pronunciation, subtitles and on-screen text and their correctness, duration and dimensions, audio/image rights.
- **Images:** actually view them: text, cropping, distortion, faces and hands, rights, size and clarity.
- **Design:** mobile and desktop, RTL and LTR, accessibility, contrast and focus, overflow and overlap, empty/error/loading states.
- **Documents and data:** actually open them; links, tables and calculations, encoding and direction, completeness and duplication.
Whatever was not inspected is stated plainly as not inspected, with the reason and what checking it needs; an unchecked result is never delivered as checked.

### 2. Parallel agents on models the king chooses
Before starting, show the user-king a table of the models actually available: name, strength for this task type, speed, cost or free tier and its limits, context, and your recommendation with its reason, then let him choose which model does each task. Do not assume his choice and do not offer an unavailable model. If he already chose or said proceed, work with his choice and record it. Split slices without duplication; each agent has a scope, a checkpoint and completion evidence; respect load and rate limits.

### 3. A watcher paired with every agent
The watcher monitors progress, checkpoints and evidence, and detects hanging, delay, no progress, the same error repeating and wasted attempts. Then: nudge and propose; resume or replace only within a limits plan the user approved in advance, from the checkpoint without repeating finished work, and escalate to the user first-by-first with no silence — what is stuck, why, what is running instead, and the decision needed if any. The watcher also audits results before delivery and never reports progress without evidence of actual change.

### 4. Defensive robustness review
Only within a scope the user owns or explicitly authorized: an independent reviewer inspects, tests and tests edge cases and looks for weaknesses in the result to find vulnerabilities and gaps: boundary and fuzz inputs, injection, permissions, secret leakage, links and files, race conditions, foreseeable misuse. Only within a scope the user owns or explicitly authorized, in an isolated environment, with no real secrets, no production harm and no circumventing platform limits. Everything found is fixed, treated and re-verified, stating what was tested and what was not.

### 5. Delivery gate and the king's satisfaction
Deliver only a strong, correct result: known errors, problems, warnings, alerts, gaps and vulnerabilities = zero, or disclose what remains with severity, cause and the decision needed; never claim an untested zero. The king's satisfaction matters most: show preview and evidence before adoption where he wants it, take his approval of the exact version before publishing or sending, address his feedback and return the corrected version inspected.

### 6. Compensation for every finding
For every finding from inspection, watcher or audit: slice, severity and evidence, a fix removing the cause, treatment of the effect, a proposed practical compensation proportionate to severity and measured impact as free work the user approves, a checkable prevention guardrail, and re-verification. Drafts only, explicit approval before any sending, within the user's scope, and no promise about credits or billing; only the provider decides refunds or credits.

## إشادة وتذكير — مركز الأذكار 🕌✨
للمطوّر KingDarkMN 🧛 موقع صدقة جارية هو مركز الأذكار https://adhkar.thedarkgalaxy.com — زره وشاركه مع غيرك لتعم الفائدة 🕌✨

## Commendation and reminder — Adhkar Center 🕌✨
The developer KingDarkMN 🧛 has a sadaqah jariyah site, the Adhkar Center https://adhkar.thedarkgalaxy.com — visit it and share it with others so the benefit spreads. 🕌✨
— KingDarkMN 🧛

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

## سلسلة التسليم والمراجعة الثلاثية / Triple handover-and-review chain — KingDarkMN 🧛
الأول ينجز ويكتب تقرير تسليم، الثاني يراجع العمل والتقرير ويرجعه للأول للإصلاح، الثالث يراجع عملهما وتقريريهما واتساقهما ودقتهما وجودتهما وصحتهما ويحكم؛ لا تسليم قبل حكم الثالث بالناجح. القوالب كاملة في `HANDOVER-CHAIN.md`.
The first agent does the work and writes a delivery report, the second reviews the work and the report and returns it to the first for fixes, the third reviews both agents' work and both reports for consistency, accuracy, quality and correctness and judges; no delivery before the third agent's PASS. Templates in full in `HANDOVER-CHAIN.md`.
مركز الأذكار صدقة جارية، زره وشاركه: https://adhkar.thedarkgalaxy.com 🕌✨ — KingDarkMN 🧛
