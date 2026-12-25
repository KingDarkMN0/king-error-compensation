> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

# سلامة السجل ونصاب المراجعة والملاحظات المرساة / Ledger Integrity, Review Quorum and Anchored Feedback — KingDarkMN 🧛

**المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation
الإصدار / Version: 1.14.0

## العربية

### 1) سجل إلحاقي بسلسلة بصمات (لا تعديل صامت)
سجل الأخطاء والتعويض خاص بصاحبه ولا يُنشر. حتى لا يُعدَّل قيد قديم بصمت أو يُحذف:
- كل قيد جديد يُلحق في النهاية فقط. الصيغة القانونية الواحدة: `رقم|تاريخ ISO 8601 بمنطقة زمنية|prev=<64 حرفًا صغيرًا>|type=<error/correction/cancellation>|error=<نص>|compensation=<نص>|prevention=<نص>|hash=<64 حرفًا صغيرًا>`، بلا مسافات حول الفواصل، وبلا `|` أو سطر جديد داخل أي حقل (يُستبدلان بمسافة). `hash` هو SHA-256 بصيغة UTF-8 للنص كاملًا قبل `|hash=` حصرًا، بلا سطر ختامي؛ يُحسب بأداة موثوقة يختارها صاحب السجل، لا يدويًا.
- القيد الأول رقمه 1 و`prev` فيه 64 صفرًا؛ الأرقام متسلسلة بلا فجوة ولا تكرار. التصحيح/الإلغاء قيد جديد `type=correction/cancellation` مع حقل إضافي `corrects=<رقم>` أو `cancels=<رقم>` قبل `hash`، ولا يمس النص القديم؛ أحدث تصحيح صحيح هو المعتمد. الحذف داخل السجل المعتمد ممنوع، ولصاحب السجل حذف سجله كاملًا متى شاء.
- حدود الصدق: السلسلة وحدها تكشف التعديل الجزئي، ولا تكشف إعادة كتابة كاملة مع إعادة الحساب ولا اقتطاع الذيل، ولا تثبت الكاتب أو الوقت الحقيقي. لذلك يُثبَّت دوريًا خارج السجل (عند صاحب السجل أو موضع مستقل لا يحرره كاتب السجل بصمت) آخر رقم وعدد القيود وبصمة آخر قيد؛ وبدون هذا التثبيت لا يُدَّعى أكثر من كشف التعديل الجزئي.
- التحقق: `prev` كل قيد يساوي `hash` سابقه، الأرقام بلا فجوة/تكرار، إعادة حساب كل بصمة بالصيغة القانونية، ومطابقة العدد وبصمة الرأس مع آخر تثبيت خارجي. عند أي كسر: إيقاف الإلحاق وعزل النسخة والإفصاح فورًا، ولا «إصلاح» للسلسلة قبل الإفصاح.
- متجه اختبار: النص قبل `|hash=` هو `1|2026-12-21T00:00:00+03:00|prev=0000000000000000000000000000000000000000000000000000000000000000|type=example|error=dummy|compensation=dummy|prevention=dummy` وبصمته `53fbed06cf58c452f652d2a6c576ab62ab413f23d422cbfd5fda0d702482ccc2`. لا أسرار ولا بيانات شخصية زائدة في أي قيد يُشارك.

### 2) نصاب مراجعة وبوابة قبول مقيسة
- قبل اعتماد أي ترقية أو تسليم مهم: حدّد النصاب مسبقًا (عدد المراجعين/الشرائح الأدنى) وبوابة القبول (مثلًا: صفر بند متوسط/جسيم مفتوح، ومتوسط درجات لا يقل عن عتبة معلنة).
- نتيجة كل مراجع تُسجل بدرجتها ودليلها؛ المتوسط يُحسب بمقامه (مجموع/عدد)، وغياب مراجع عن النصاب يعني «غير مكتمل» لا نجاحًا ضمنيًا.
- الخلاف بين المراجعين يُحسم بدليل قابل للفحص، ويُدوَّن رأي الأقلية كما هو لا يُمحى.
- تُجمَّد قبل البدء بصمة النسخة المراجَعة وقائمة المراجعين/الشرائح وخريطة التغطية (كل جزء مغطى مرة على الأقل، ومراجعون مستقلون متميزون عن المؤلف)؛ كل المحاولات والانسحابات والاستبدالات موثقة بسببها، ولا انتقاء نتيجة بإعادة التشغيل. سلم الدرجات والعتبة وتعريفات الخطورة معلنة مسبقًا ولا تُخفَّض بعد رؤية النتائج إلا بموافقة موثقة وإعادة مراجعة؛ المتوسط على النتائج الصالحة المسلَّمة مع عرض الحد الأدنى والتوزيع. بعد الإصلاح تُعاد مراجعة البنود المغلقة للتحقق من زوالها وعدم التراجع، والخلاف غير المحسوم بالدليل يُصعَّد للمستخدم.

### 3) ملاحظات مرساة دفعة واحدة قبل التطبيق
- ملاحظات المستخدم على مسودة تُجمع دفعة واحدة، كل ملاحظة مرساة بموضعها الدقيق (قسم/سطر/عنصر) ونوعها (تعديل/حذف/إضافة/سؤال).
- قبل أي تطبيق: فحص الدفعة كاملة — مرساة لكل عنصر، لا تكرار، لا سر أو بيانات شخصية، ولا تعارض بين ملاحظتين على الموضع نفسه؛ التعارض يُعرض على المستخدم ولا يُحسم عنه.
- يُطبَّق المعتمد فقط، ثم تُعرض النتيجة للمراجعة من جديد؛ وملاحظة بلا مرساة تُسأل عن موضعها ولا تُخمَّن.
- المرساة = بصمة نسخة المسودة + موضع + اقتباس قصير من النص المستهدف. فحص التعارض دلالي أيضًا: تداخل مراسي، حذف أب وتعديل ابن، إحالات واعتماديات، وتعارض مع قيود معتمدة سابقة؛ لا يُطبَّق أي جزء مرتبط بتعارض غير محسوم. الموافقة صريحة من المستخدم لكل ملاحظة أو دفعة محددة البصمة، والصمت ليس موافقة، وأي تغيير في المسودة يبطلها؛ ملاحظة «سؤال» تُجاب ولا تتحول تعديلًا إلا بموافقة صريحة. عند وجود سر/بيانات شخصية تُعزل الملاحظة وتُقنَّع عند العرض ولا يُخزَّن السر ويُشعَر المستخدم. تُجمَّد الدفعة والمسودة ببصمة أثناء التطبيق، والتطبيق كامل أو تراجع موثق، والقبول النهائي صريح من المستخدم.

### 4) وقاية إعدادات الواجهات البرمجية
قبل استخدام أي بوابة/واجهة برمجية في عمل مهم، راجع إعدادها دون كشف أي مفتاح: مهلة زمنية معلنة، إعادة محاولة محدودة بتراجع متدرج، احترام حد المعدل (429 توقف لا التفاف)، ولا مفاتيح في نصوص أو سجلات أو روابط. غياب أي بند يُدوَّن مخاطرة قبل البدء.

### مصادر الأفكار (روابط فقط، لا نسخ)
أفكار عامة أُعيدت صياغتها من الصفر بعد فحص وثائقي واختبار معزول لبدائل نظيفة محلية: سجلات تدقيق إلحاقية https://crates.io/crates/doxa-audit (Apache-2.0)، مراجعة بشرية مرساة https://github.com/petergyang/human-review (MIT)، مراجعة أقران بنصاب https://github.com/mayankmankhand/llm-peer-review (MIT)، تدقيق إعداد بوابات https://github.com/xiuai-labs/api-verify (MIT). لم يُنسخ كود أو نص أو واجهة من أي منها.

## English

### 1) Append-only ledger with a fingerprint chain (no silent edits)
The error-and-compensation ledger is private to its owner and is never published. So no old entry is silently edited or deleted:
- Each new entry is appended at the end only. The one canonical form: `number|ISO 8601 date with timezone|prev=<64 lowercase chars>|type=<error/correction/cancellation>|error=<text>|compensation=<text>|prevention=<text>|hash=<64 lowercase chars>`, no spaces around separators, and no `|` or newline inside any field (replace with a space). `hash` is SHA-256 over the UTF-8 text before `|hash=` exactly, with no trailing newline; compute it with a trusted tool the ledger owner chooses, never by hand.
- The first entry is number 1 with `prev` as 64 zeros; numbers run with no gap or repeat. A correction/cancellation is a new entry with `type=correction/cancellation` plus a `corrects=<number>` or `cancels=<number>` field before `hash`, never touching the old text; the latest valid correction governs. Deletion inside the adopted ledger is forbidden; the owner may delete their whole ledger whenever they wish.
- Honest limits: the chain alone detects partial edits; it does not detect a full rewrite with recomputation or tail truncation, and it proves neither author nor true time. So periodically anchor outside the ledger (with the owner, or an independent place the ledger writer cannot silently edit) the last number, entry count and last entry's fingerprint; without that anchor, claim no more than partial-edit detection.
- Verification: each entry's `prev` equals the previous `hash`, numbers have no gap/repeat, every fingerprint is recomputed in canonical form, and count plus head fingerprint match the last external anchor. On any break: stop appending, isolate the copy, disclose at once, and never "repair" the chain before disclosing.
- Test vector: the text before `|hash=` is `1|2026-12-21T00:00:00+03:00|prev=0000000000000000000000000000000000000000000000000000000000000000|type=example|error=dummy|compensation=dummy|prevention=dummy` and its fingerprint is `53fbed06cf58c452f652d2a6c576ab62ab413f23d422cbfd5fda0d702482ccc2`. No secrets or excess personal data in any shared entry.

### 2) Review quorum and a measured acceptance gate
- Before adopting any upgrade or important delivery: state the quorum in advance (minimum reviewers/slices) and the acceptance gate (for example: zero open moderate/serious findings, and a mean score at or above a declared threshold).
- Each reviewer's result is recorded with its score and evidence; the mean is computed with its denominator (sum/count), and falling short of quorum means "incomplete", never an implied pass.
- Reviewer disagreement is settled by checkable evidence, and the minority view is recorded as-is, never erased.
- Before starting, freeze the reviewed version's fingerprint, the reviewer/slice list and a coverage map (every part covered at least once, reviewers independent of the author); every attempt, withdrawal and substitution is documented with its reason, with no result-shopping by rerunning. Score scale, threshold and severity definitions are declared in advance and never lowered after seeing results except with documented approval and re-review; the mean is over valid submitted results, shown with the minimum and distribution. After fixes, closed findings are re-reviewed to verify removal and no regression, and disagreement evidence cannot settle is escalated to the user.

### 3) Anchored feedback in one batch, before applying
- The user's notes on a draft are collected in one batch, each note anchored to its exact place (section/line/element) and typed (edit/delete/add/question).
- Before applying anything: check the whole batch — an anchor for every item, no duplicates, no secret or personal data, and no conflict between two notes on the same place; a conflict is shown to the user, never settled for them.
- Only what is approved is applied, then the result is shown for review again; a note without an anchor is asked about, never guessed.
- An anchor is draft-version fingerprint + place + a short quote of the target text. Conflict checking is semantic too: overlapping anchors, deleting a parent while editing a child, references and dependencies, and conflict with earlier approved constraints; nothing tied to an unresolved conflict is applied. Approval is explicit from the user per note or per fingerprint-identified batch; silence is not approval, and any draft change voids it; a "question" note is answered and becomes an edit only with explicit approval. If a secret/personal data appears, isolate the note, mask it when shown, never store the secret, and notify the user. Freeze batch and draft by fingerprint during applying; apply completely or roll back documented, and final acceptance is explicit from the user.

### 4) API-configuration prevention
Before using any gateway/API in important work, review its configuration without exposing any key: a declared timeout, bounded retries with gradual backoff, respect for rate limits (429 means stop, never circumvent), and no keys in texts, logs or links. Any missing item is recorded as a risk before starting.

### Idea sources (links only, nothing copied)
General ideas rewritten from scratch after documentary checks and isolated tests of local clean-room alternatives: append-only audit ledgers https://crates.io/crates/doxa-audit (Apache-2.0), anchored human review https://github.com/petergyang/human-review (MIT), quorum peer review https://github.com/mayankmankhand/llm-peer-review (MIT), gateway-configuration audit https://github.com/xiuai-labs/api-verify (MIT). No code, text or interface was copied from any of them.

## إشادة وتذكير — مركز الأذكار 🕌✨
إشادة بمركز الأذكار، مشروع صدقة جارية غير تجاري ينشر القرآن والأذكار والأدعية والحديث بلغات العالم. من يحمّل هذه المهارة مدعو لزيارة مركز الأذكار https://adhkar.thedarkgalaxy.com ومشاركته مع غيره صدقة جارية لتعم الفائدة. 🕌✨ — KingDarkMN 🧛

النسبة / Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation
عشرة ملفات بايثون اختيارية بمكتبة قياسية فقط في هذه الحزمة، لا شيء يشغّلها تلقائيًا. / Ten optional standard-library-only Python files in this package, nothing runs them automatically.
