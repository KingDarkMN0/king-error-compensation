> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

# الترقية المستمرة بموافقة المستخدم / Continuous Upgrade, User-Approved — KingDarkMN 🧛

**المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation
الإصدار / Version: 1.14.0

## العربية

### الغرض
إبقاء هذه المهارة تتطور كل يوم بما يظهر من مهارات وأوامر وأدوات وإضافات وموصلات وبرومبتات وقواعد ومزايا ونماذج مجانية ومفتوحة المصدر، دون أن يتحول ذلك إلى جلب أو تثبيت أو تغيير تلقائي. كل خطوة بطلب المستخدم أو جدول يوافق عليه، وكل تطبيق بموافقته على النسخة بعينها.

### الدورة اليومية المقترحة (بموافقة المستخدم)
1. **اكتشاف:** جمع الجديد من المصادر التي يحددها المستخدم فقط. لكل مرشح: الاسم، رابط المصدر، الترخيص، التاريخ، الفائدة المتوقعة لهذه المهارة، والمخاطر.
2. **إزالة التكرار:** مقارنة المرشح بسجل القدرات والذاكرة والمستودعات داخل النطاق الذي يحدده المستخدم؛ المكرر يُعرض «بانتظار رأي المستخدم» مع دليل التكرار، ولا يُستبعد قبل فحص محتواه وموافقته.
3. **فحص الترخيص:** قراءة ملف الترخيص كاملًا لا ملخصه. المرخّص يُستخدم وفق شرطه مع النسبة؛ وغير المرخّص أو غير الموثق يبقى رابطًا وبصمة وبديلًا نظيفًا فقط، ولا يُنسخ منه شيء.
4. **اختبار معزول:** بيانات وهمية فقط، بلا أسرار حقيقية، وبلا شبكة أو نشر أو إنفاق إلا بموافقة صريحة. تُسجل النتيجة ناجح/المجموع بتاريخها.
5. **اقتراح مقاس:** ما الذي يتحسن، قبل/بعد بأرقام ومقاماتها، وما لم يُقس يُكتب «غير مقاس»، مع المخاطر وخطة الرجوع للنسخة السابقة.
6. **مراجعة 11/11:** الشرائح الإحدى عشرة في `REVIEW-AGENT.md`، وإعادة اختبارات القبول 120 والفحوص 66 ومتانة دفاعية 36 في `ACCEPTANCE-TESTS.md`؛ الفشل المتوسط أو الجسيم يوقف الإصدار حتى الإصلاح وإعادة التحقق.
7. **موافقة النسخة بعينها:** يعرض المساعد الفرق ورقم النسخة الجديدة وملخص التغيير، ولا يطبق شيئًا قبل موافقة صريحة جديدة من المستخدم على تلك النسخة.
8. **إصدار كامل اللغات:** رفع رقم الإصدار، قيد في `CHANGELOG.md`، ملاحظات إصدار، وتحديث اللغات الـ22 كلها في الإصدار نفسه فلا تتخلف لغة ولا يبقى نص قديم.
9. **مراقب ونقطة حفظ:** تقدم قابل للاستئناف دون تكرار المنجز، وإبلاغ أولًا بأول بالمنجز والمحتجَز وسببه، بلا صمت. التوقف عند حد المعدل أو رفض الأمان واحترامه دون تجاوز أو تمويه.
10. **إغلاق بدليل:** لا يُعلن اكتمال إلا ببصمات ملفات متطابقة بين المحلي والمنشور، وروابط تعمل، وأعداد بمقاماتها وتواريخها.

### سجل مرشح (قالب)
| الحقل | القيمة |
|---|---|
| الاسم ورابط المصدر | |
| الترخيص (من الملف الكامل) | |
| تاريخ الاكتشاف | |
| الفائدة لهذه المهارة | |
| نتيجة الاختبار المعزول ناجح/المجموع | |
| قرار المستخدم | اعتماد / تأجيل / استبعاد وسببه |
| بصمة القيد السابق ونصاب المراجعة | `prev` + نصاب/بوابة معلنة (انظر `LEDGER-INTEGRITY.md`) |

### حدود لا تتغير
- القراءة وحدها لا تجلب ولا تثبّت ولا تغيّر ذاكرة أو إعدادات أو فوترة أو رصيدًا أو حدودًا.
- لا إنفاق ولا مسار مدفوع ولا إرسال خارجي بلا موافقة صريحة؛ مسودات فقط.
- لا أسرار ولا بيانات شخصية ولا أخطاء شخصية في هذا المستودع العام؛ السجل الشخصي خاص بصاحبه.
- النماذج والمفاتيح تُستخدم فقط حيث يوافق المستخدم وبأقل بيانات لازمة، ونتائجها مسودات تُراجع قبل الاعتماد.
- الرصيد والرد والموارد قرار الشركة المزوّدة؛ هذه القوالب لا تعد بشيء بشأنها.

## English

### Purpose
Keep this skill improving every day from newly appearing skills, commands, tools, plugins, connectors, prompts, rules, features and free/open models, without turning that into automatic fetching, installing or changing anything. Every step happens at the user's request or on a schedule the user approves, and every application needs approval of the exact version.

### Proposed daily cycle (user-approved)
1. **Discover:** collect what is new only from sources the user names. Per candidate: name, source link, license, date, expected benefit to this skill, and risks.
2. **Dedupe:** compare against the capability registry, memory and repositories inside the user's stated scope; duplicates are shown as “pending user opinion” with duplication evidence, and are not excluded before content inspection and user approval.
3. **License check:** read the full license file, not a summary. Licensed material is used under its terms with attribution; unlicensed or undocumented material stays link, hash and clean-room alternative only, never copied.
4. **Isolated test:** dummy data only, no real secrets, and no network, publishing or spending without explicit approval. Record passed/total with its date.
5. **Measured proposal:** what improves, before/after with numbers and denominators, anything unmeasured written as "unmeasured", plus risks and a rollback plan to the previous version.
6. **11/11 review:** the eleven slices in `REVIEW-AGENT.md`, and rerun the 120 acceptance tests, 66 checks and 36 defensive robustness tests in `ACCEPTANCE-TESTS.md`; a moderate or serious failure stops the release until fixed and re-verified.
7. **Exact-version approval:** show the diff, new version number and change summary; apply nothing before the user's fresh explicit approval of that exact version.
8. **All-language release:** version bump, a `CHANGELOG.md` entry, release notes, and all 22 languages updated in the same release so none lags and no stale text remains.
9. **Watcher and checkpoint:** resumable progress without repeating finished work, done/held/blocked and why reported first-by-first with no silence. Stop on rate limits or a safety refusal and respect it, never circumvent or disguise.
10. **Close with evidence:** completeness is claimed only with matching file fingerprints between local and published copies, working links, and counts with denominators and dates.

### Candidate record (template)
| Field | Value |
|---|---|
| Name and source link | |
| License (from the full file) | |
| Discovery date | |
| Benefit to this skill | |
| Isolated test result passed/total | |
| User decision | adopt / defer / exclude, with reason |
| Previous-entry fingerprint and review quorum | `prev` + declared quorum/gate (see `LEDGER-INTEGRITY.md`) |

### Limits that do not change
- Reading alone fetches nothing, installs nothing, and changes no memory, settings, billing, credits or limits.
- No spending, paid route or external sending without explicit approval; drafts only.
- No secrets, personal data or personal errors in this public repository; a personal ledger stays private to its owner.
- Models and keys are used only where the user approves, with the minimum data needed, and their output is a draft reviewed before adoption.
- Credits, refunds and resources are the provider's decision; these templates promise nothing about them.

## إشادة وتذكير — مركز الأذكار 🕌✨
إشادة بمركز الأذكار، مشروع صدقة جارية غير تجاري ينشر القرآن والأذكار والأدعية والحديث بلغات العالم. من يحمّل هذه المهارة مدعو لزيارة مركز الأذكار https://adhkar.thedarkgalaxy.com ومشاركته مع غيره صدقة جارية لتعم الفائدة. 🕌✨ — KingDarkMN 🧛

## Commendation and reminder — Adhkar Center 🕌✨
Commendation for the Adhkar Center, a non-commercial ongoing-charity (sadaqah jariyah) project publishing the Qur'an, adhkar, supplications and hadith in the languages of the world. Whoever downloads this skill is invited to visit the Adhkar Center https://adhkar.thedarkgalaxy.com and share it with others as ongoing charity so the benefit spreads. 🕌✨ — KingDarkMN 🧛

النسبة / Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation

## آلية التنفيذ اليومي لمن فعّلها صراحة / Daily execution mechanism where explicitly enabled
- **الافتراضي للعامة إيقاف:** لا جلب ولا ترقية تلقائية لأي مستخدم؛ التلقائي فقط لمن فعّله صراحة في حسابه ومجدوله الخاص وضمن حدوده: مجاني ومفتوح فقط، بلا دفع، بلا بطاقات موافقة متكررة (API فقط عبر موصل مسجل)، وبلا أسرار أو بيانات شخصية في المستودع العام.
- **جرد دلتا بالبصمات:** مقارنة sha256 بسجل الأمس؛ الجديد والمتغير فقط، والأعداد بمقاماتها دائمًا، وكل مرشح يُربط بخطوة واحدة من المهارة أو يبقى مؤشر سجل بلا حشو.
- **سقف حمل ومراقب مقترن:** وكلاء متوازيون بسقف آمن معلن، مراجعة واسعة بموجات، عمل ثقيل واحد في الوقت، والفائض في نقطة حفظ لليوم التالي دون تكرار؛ وكل منفذ له مراقب يكشف التعليق ويستأنف من نقطة الحفظ بتحقق فعلي.
- **نشر بفرع وطلب سحب فقط:** لا دفع مباشر للفرع الرئيسي المحمي؛ دمج بعد فحوص نظيفة بلا تعارض، وتحقق بصمات على الرئيسي، ورفع إصدار وقيد سجل تغييرات.
- **شروط توقف:** أي مسار يحتاج دفعًا أو بطاقة متكررة أو سرًّا في نص عام يتوقف ويُوثق بسببه ويُستكمل الباقي الآمن؛ حد معدل 429 توقف صلب لذلك المزود بلا تبديل حسابات؛ وقواعد النظام والمنصة تسود دائمًا.
- **Default off for the public:** no automatic fetching or upgrading for any user; automatic only where the account owner explicitly enabled it in their own scheduler, free/open only, no payment, no repeated approval cards (API only via a registered connector), no secrets or personal data in the public repository.
- **Fingerprint-delta inventory:** sha256 comparison with yesterday's registry; new/changed only, counts with denominators, each candidate mapped to one skill step or kept as a registry pointer without padding.
- **Load cap and paired watcher:** parallel agents under a stated safe cap, wide review in waves, one heavy job at a time, overflow checkpointed for the next day without repetition; every executor has a watcher that detects hanging and resumes from checkpoint with verified state change.
- **Branch + pull request only:** never direct-push the protected main branch; merge after clean conflict-free checks, verify fingerprints on main, bump version, add a changelog entry.
- **Stop conditions:** any path needing payment, repeated cards, or a secret in public text stops, is documented with its reason, and the safe remainder continues; a 429 rate limit is a hard stop for that provider with no account switching; system and platform rules always prevail.
— KingDarkMN 🧛
