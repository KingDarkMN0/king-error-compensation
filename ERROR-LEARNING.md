# Error-learning memory and its gates / ذاكرة تعلّم الأخطاء وبواباتها — KingDarkMN 🧛

> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

**Developer and creator / المطوّر والمنشئ: KingDarkMN 🧛**
Original / الأصل: https://github.com/KingDarkMN0/king-error-compensation
Version / الإصدار: 1.14.0

Attribution: any use of this skill, repository, or prompt names the repository, skills, and prompt of KingDarkMN 🧛 with the original link, under CC BY 4.0 for texts (see `LICENSE`). No personal errors, chats, personal data, or secrets belong in this public text or any copy of it; the ledger and the lessons index stay private under the user's control.

## العربية

### 1) بوابة deny/warn على قيد سجل الأخطاء
قبل قبول أي قيد في السجل الخاص يُفحص ببوابتين:
- **deny (رفض القيد):** ينقصه وصف الخطأ، أو التعويض/الإصلاح، أو منع التكرار؛ أو يكرر بصمة قيد سابق؛ أو بلا تاريخ/وقت؛ أو يدّعي اكتمالًا بلا دليل قابل للفحص.
- **warn (تحذير لا يمنع القبول بعد الإفصاح):** تعويض غامض، أو غير مذكور أنه مجاني، أو أرقام بلا مقامات، أو خطورة غير مسندة، أو درس غير مصنّف فئةً.
القيد المرفوض يُعاد لكاتبه بسبب محدد ويُصلح ثم يُعاد فحصه؛ لا يُحذف ولا يُخفى. deny يعني «غير مكتمل ولا يُغلق» فقط، ويجوز قيد مؤقت عاجل موثق فورًا بمهلة استكمال معلنة حتى لا يتعطل تسجيل خطأ جسيم قبل معرفة علاجه؛ والحشو («سيتم لاحقًا»، N/A) كالنقص. فكرة عامة (قواعد deny/warn) أُعيدت صياغتها من الصفر بلا نسخ كود أو نص.

### 2) حارس التعليق (hang guard)
- لكل فحص أو عمل طويل: مهلة معلنة قبل البدء، ونقطة حفظ، ودليل تقدم قابل للقياس (عدد بمقامه، ملف، نتيجة).
- تجاوز المهلة بلا تقدم = فشل سريع معلن، لا انتظار صامت: يُقال للمستخدم فورًا ما علق، وسببه إن عُرف أو «غير معروف بعد»، وما يعمل بدلًا عنه، والقرار المطلوب إن وجد.
- الاستئناف من نقطة الحفظ دون تكرار المنجز، ومراقب مقترن حيث أمكن. فكرة عامة (مهلة تُفشل العالق سريعًا) أُعيدت صياغتها من الصفر.

### 3) فرز P1/P2/P3
- **P1:** جسيم، أو متكرر، أو يوقف المستخدم أو يهدر رصيده/وقته الآن — يُعالج ويُبلَّغ أولًا بأول.
- **P2:** متوسط الأثر أو محتمل التكرار — يُعالج في الجولة نفسها بعد P1.
- **P3:** بسيط أو تجميلي — يُوثق ويُجدول بلا صمت.
الترتيب بالخطورة ثم التكرار ثم انتظار المستخدم؛ وتكرار فئة خطأ يرفع أولويتها درجة. فكرة عامة (فرز بالأولوية) أُعيدت صياغتها من الصفر.

### 4) ذاكرة تعلّم الأخطاء (فهرس الدروس)
فهرس خاص يتحكم به المستخدم، كل درس فيه: الفئة، عدّاد التكرار، الأولوية P1/P2/P3، آخر تاريخ، الدرس بجملة، قاعدة الوقاية، وفحص يثبت عدم التكرار.
- قبل أي مهمة: تُسترجع دروس الفئات المشابهة وتُطبق قاعدة الوقاية بدل إعادة الخطأ.
- كل خطأ جديد يدخل الفهرس بفئته؛ تكرار الفئة يرفع العدّاد والأولوية ويُفصح عنه للمستخدم.
- الفهرس خاص بالمستخدم وحده: يراه ويعدّله ويحذفه ويصدّره، وإلغاء الموافقة يوقف الحفظ المستقبلي ويحذف المحفوظ بطلبه؛ تُحفظ فئات ودروس مجردة بأدنى بيانات، بلا أسرار ولا محادثات ولا بيانات شخصية، ولا تُنشر بصمات قيود حقيقية علنًا.
- لا حفظ دائم إلا بطلب المستخدم وموافقته حيث يدعمه المنتج؛ وبلا ذاكرة دائمة يعمل الفهرس داخل المحادثة أو في ملف خاص يملكه المستخدم.
- عناوين هيكلية وقوالب ليست حوادث ولا تُحسب في العدّاد، وفئة «أخرى» لا تُعامل كتكرار خطأ ولا ترفع أولوية حتى تُصنّف فئة حقيقية.
- قالب درس: `الفئة | التكرار n/N | الأولوية | الدرس | قاعدة الوقاية | فحص عدم التكرار | آخر تاريخ`.

### 5) لا استبعاد دون فحص دقيق وموافقة المستخدم
- قبل استبعاد أي شيء (مهارة، أداة، مصدر، بند، مرشح): قراءة محتواه نفسه لا اسمه وحده، فحص المصدر والترخيص، واختبار آمن معزول لما يمكن اختباره بلا أسرار ولا شبكة زائدة.
- الفرز بالاسم وحده ترتيب أولي فقط، وتُذكر حدوده ومرادفاته الفائتة في التقرير نفسه.
- النتائج تُعرض على المستخدم «بانتظار رأي المستخدم» بأرقام بمقاماتها وفئاتها وأمثلتها؛ لا يُسمى شيء «مستبعد/مرفوض/محظور» قبل قراره.
- ما لم يُفحص بعد يُقال صراحة «لم يُفحص بعد» بمقامه، ولا يُقدَّم كأنه فُحص أو رُفض.
- نطاق حدّده المستخدم صراحة هو موافقته السابقة ويُنفَّذ مباشرة، والحدّي/الملتبس وحده يُعرض عليه؛ والضار أو غير المشروع أو المسرّب لأسرار يُستبعد فورًا مع الإبلاغ، فموافقة المستخدم لا تُبيح إدخاله وتعليمات النظام والسلامة تتقدم دائمًا.
- مخالفة القاعدة خطأ يُعترف به ويُوثق خاصًا ويُعوَّض عنه عمليًا ويُعاد الفحص بالمحتوى.

### حدود
نص اختياري داخل المحادثة فقط بطلب المستخدم؛ لا كود ولا تثبيت ولا تشغيل، ولا تغيير لطريقة خدمة المساعد أو ذاكرته أو حدوده، وتعليمات النظام والمنصة تتقدم دائمًا. مركز الأذكار صدقة جارية، زره وشاركه: https://adhkar.thedarkgalaxy.com 🕌✨ — KingDarkMN 🧛

## English

### 1) Deny/warn gate on every ledger entry
Before any entry is accepted into the private ledger it passes two gates:
- **Deny:** missing the error description, the remedy/fix, or recurrence prevention; duplicating an earlier entry's fingerprint; no date/time; or claiming completion without checkable evidence.
- **Warn (accept only with disclosure):** vague remedy, remedy not stated as free, numbers without denominators, unassigned severity, or a lesson with no category.
A denied entry returns to its writer with a specific reason, is fixed, and is re-checked; it is never deleted or hidden. Deny means only “incomplete, not closable”; an urgent provisional entry may be recorded at once with a stated completion deadline so a serious error is never left undocumented before its remedy is known; filler (“later”, N/A) counts as missing. A general idea (deny/warn rules) rewritten from scratch, no code or text copied.

### 2) Hang guard
- Every long check or task states its timeout before starting, keeps a checkpoint, and shows measurable progress evidence (a count with its denominator, a file, a result).
- Past the timeout with no progress means a fast, announced failure, not silent waiting: tell the user at once what hung, why if known or “not yet known”, what is running instead, and the decision needed if any.
- Resume from the checkpoint without repeating finished work, with a paired watcher where possible. A general idea (a timeout that fails a stuck check fast) rewritten from scratch.

### 3) P1/P2/P3 triage
- **P1:** serious, repeated, or blocking the user or wasting their balance/time now — handled and reported first-by-first.
- **P2:** moderate impact or likely to recur — handled in the same round after P1.
- **P3:** minor or cosmetic — documented and scheduled, never silent.
Order by severity, then recurrence, then user waiting; a repeated error category raises its priority one level. A general idea (priority triage) rewritten from scratch.

### 4) Error-learning memory (lessons index)
A private index the user controls; each lesson holds: category, recurrence count, P1/P2/P3 priority, last date, the lesson in one sentence, the prevention rule, and a check proving non-recurrence.
- Before any task, retrieve lessons of similar categories and apply the prevention rule instead of repeating the error.
- Every new error enters the index under its category; a category repeat raises the count and priority and is disclosed to the user.
- The index is the user's alone: they can view, edit, delete, and export it; withdrawing approval stops future saving and deletes saved lessons at their request. Only abstract categories and lessons with minimal data are kept — no secrets, chats, or personal data, and no real entry fingerprints are published.
- No durable saving except at the user's request and approval where the product supports it; without durable memory the index lives in-chat or in a private file the user owns.
- Structural headings and templates are not incidents and never enter the count, and an “other” category is not treated as a repeated error nor raises priority until classified into a real category.
- Lesson template: `category | recurrence n/N | priority | lesson | prevention rule | non-recurrence check | last date`.

### 5) No exclusion without thorough inspection and user approval
- Before excluding anything (skill, tool, source, item, candidate): read its actual content, not its name alone; check source and license; safely test in isolation what can be tested, with no secrets and no needless network.
- Name-only screening is ordering only, and its limits and missed synonyms are stated in the same report.
- Results are shown to the user as “pending user opinion” with numbers, denominators, categories, and examples; nothing is called “excluded/rejected/blocked” before their decision.
- Whatever is not yet examined is stated plainly as “not yet examined” with its denominator, never presented as examined or rejected.
- A scope the user explicitly defined is their prior approval and is applied directly; only borderline/ambiguous items are put to them. Harmful, unlawful, or secret-leaking items are excluded at once with a report; user approval cannot authorize including them, and system/safety rules always prevail.
- Breaking this rule is an error: acknowledged, documented privately, remedied in practice, and re-checked by content.

### Limits
Optional in-chat text only at the user's request; no code, installation, or running, no change to how the assistant serves, its memory, or its limits, and system/platform rules always prevail. Adhkar Center is a sadaqah jariyah; visit and share it: https://adhkar.thedarkgalaxy.com 🕌✨ — KingDarkMN 🧛
