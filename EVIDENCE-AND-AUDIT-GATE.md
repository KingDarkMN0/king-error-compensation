> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

# بوابة الأدلة والتدقيق / Evidence and Audit Gate — KingDarkMN 🧛

**المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation
الإصدار / Version: 1.14.0

## العربية

سبع بوابات شكلية قبل إغلاق أي خطأ أو إرسال أي مسودة أو اعتماد أي مرشح. كلها اختيارية، وكلها تتحقق من الشكل والاتساق لا من صدق الادعاءات، ولا شيء منها يرسل أو يحذف أو يحظر تلقائيًا؛ التعليم والإفصاح فقط، والقرار لصاحبه.

1. **تدقيق المستلمين قبل الإرسال:** قبل إرسال بلاغ أو إشعار تعويض، قارن المستلمين بقائمة سماح معلنة: مستلم خارجي أو مكرر أو فارغ أو غائب يُعلَّم ويُفصح عنه قبل أي إرسال، والحقول الحساسة تُحجب في تقرير التدقيق نفسه. التدقيق على بيانات اصطناعية أو قائمة يحددها المستخدم، لا قراءة بريد خاص.
2. **اتفاق طبقات أدلة مستقلة:** إغلاق خطأ يحتاج طبقتين مستقلتين على الأقل تتفقان (مثل سجل التنفيذ وبصمة الملف، أو الحالة المرئية للمستخدم والطابع الزمني). طبقة واحدة تعني «غير مثبت بعد»، واختلاف الطبقات يُفصح عنه ولا يُحسم بالأغلبية الصامتة؛ يُعاد الفحص أو يُصعَّد.
3. **فرز حتمي قبل النموذج:** قواعد معلنة في دفتر ترميز قابل للتدقيق تصنّف الخطأ أولًا (فئة وخطورة ومعرف قاعدة)، أول قاعدة مطابقة تحسم ويُسجل معرفها. لا مطابقة تعني «غامض» يُقال صراحة ويذهب لمراجعة أعمق؛ النموذج لا يُستدعى لما تحسمه قاعدة، توفيرًا واتساقًا.
4. **تدقيق المهارة المرشحة:** عدد التثبيتات ليس دليل ثقة أبدًا. قبل اعتماد مهارة أو أداة مرشحة في الترقية اليومية، افحص محتواها عن صياغات سرقة اعتماد أو تسريب أو إرسال أسرار؛ المعلَّم يبقى «بانتظار رأي صاحب القرار» مع الإفصاح، لا حذف ولا حظر ولا استبعاد دون فحصه وموافقته.
5. **فحص المسودة قبل الاعتماد:** مسودة بلاغ أو نص عام تُفحص عن قيمة سر فعلية (تمييزًا عن ذكر اسم حقل فقط، فذكر الاسم ليس تسريبًا) وعن صياغات حقن تعليمات. أي تعليم يوقف الاعتماد حتى مراجعة بشرية؛ الفحص تعليم لا حذف.
6. **سياق مبوّب للمراجعين:** كل شريحة مراجعة تأخذ أقل سياق لازم لعملها: عناصر بدرجة صلة وعتبة معلنة، وما حُجب يُعدّ ويُفصح عنه بمقامه. تقليل السياق حماية للخصوصية وتركيز للمراجعة، لا إخفاء لدليل يخص الشريحة نفسها.
7. **مفتاح بحث عربي دون مساس بالأصل:** لمنع تكرار قيود السجل العربي، نسخة بحث منفصلة بإزالة التشكيل والتطويل وتوحيد صور الألف والياء والتاء المربوطة؛ الأصل يبقى ظاهرًا كما هو ولا يُستبدل أبدًا، والمفتاح للبحث والدفع التكراري فقط.

بوابة شكل اختيارية `evidence_gate.py` (مكتبة قياسية فقط، بلا شبكة ولا كتابة، لا شيء يشغّلها تلقائيًا) باختبار معزول `test_evidence_gate.py` ناجح 64/64 على بيانات وهمية.

### مصادر الأفكار وتراخيصها
أفكار عامة أُعيدت صياغتها من الصفر بلا نسخ كود أو نص، من دلتا مهارات 2026-12-23 (1,050/19,581 بطاقة مفحوصة المحتوى آليًا؛ الباقي بانتظار رأي صاحب القرار، لا مستبعد ولا مرفوض):
- تدقيق مستلمي سجلات وكيل: https://arxiv.org/abs/2612.27678v1 — ترخيص مسمى غير مثبت في الفهرس؛ فكرة ورابط فقط.
- كشف بأدلة ثابتة عبر طبقات: https://arxiv.org/abs/2612.32714v1 — ترخيص مسمى غير مثبت؛ فكرة ورابط فقط.
- فرز بقواعد قبل النموذج ودفتر ترميز: https://arxiv.org/abs/2612.29935v1 — ترخيص مسمى غير مثبت؛ فكرة ورابط فقط.
- تحذير مهارات مزيفة وعدد تثبيت مصطنع: https://dev.to/paullovelace/about-9100-fake-agent-skills-flooded-skillssh-leaderboardcoup-drops-a-windows-infostealer-39d9 — تقرير عام؛ فكرة فقط.
- بوابة حقن/تسريب قبل الاعتماد: https://github.com/NVIDIA/garak — Apache-2.0 مذكور في البطاقة؛ لم يُشغّل الأصل هنا، فكرة بصياغة أصلية.
- مشاركة سياق مبوّبة بين وكلاء: https://arxiv.org/abs/2612.30161v1 — ترخيص مسمى غير مثبت؛ فكرة ورابط فقط.
- تطبيع عربي للبحث مع بقاء الأصل: https://github.com/CAMeL-Lab/camel_tools — MIT للكود مذكور في البطاقة، حزم البيانات منفصلة التراخيص ولم تُنسخ؛ فكرة بصياغة أصلية.

## English

Seven shape gates before closing any error, sending any draft, or adopting any candidate. All are optional, all check shape and consistency rather than the truth of claims, and none of them sends, deletes, or blocks automatically; flagging and disclosure only, the decision stays with its owner.

1. **Recipient audit before sending:** before a provider report or compensation notice goes out, compare recipients with a declared allowlist: an external, duplicate, empty, or missing recipient is flagged and disclosed before any sending, and sensitive fields are redacted in the audit report itself. Audit synthetic data or a user-named list, never read private mail for this.
2. **Independent evidence-layer agreement:** closing an error needs at least two independent layers agreeing (for example the execution log and the file fingerprint, or the user-visible state and the timestamp). One layer means "not yet proven", and disagreeing layers are disclosed, never settled by silent majority; re-check or escalate.
3. **Deterministic pre-triage before the model:** declared rules in an auditable codebook classify the error first (category, severity, rule id); the first matching rule decides and its id is recorded. No match means "ambiguous", stated plainly and routed to deeper review; the model is not called for what a rule settles, for saving and consistency.
4. **Candidate-skill audit:** install count is never trust evidence. Before adopting a candidate skill or tool in the daily upgrade, inspect its content for credential-theft, exfiltration, or secret-sending phrasing; a flagged candidate stays "pending the decision maker's opinion" with disclosure — no deletion, blocking, or exclusion without their inspection and approval.
5. **Draft scan before adoption:** a report draft or public text is scanned for an actual secret value (distinct from merely naming a field, which is not a leak) and for instruction-injection phrasing. Any flag stops adoption until human review; the scan flags, it does not delete.
6. **Gated reviewer context:** each review slice receives the least context its work needs: relevance-scored items under a declared threshold, with the withheld count disclosed with its denominator. Less context protects privacy and focuses review; it never hides evidence belonging to that slice itself.
7. **Arabic search key, original untouched:** to dedupe Arabic ledger entries, a separate search copy strips diacritics and tatweel and unifies alef, ya, and ta-marbuta forms; the original stays displayed exactly as written and is never replaced, the key serving search and dedupe only.

Optional shape gate `evidence_gate.py` (standard library only, no network, no writes, nothing runs it automatically) with isolated test `test_evidence_gate.py` passing 64/64 on dummy data.

### Idea sources and licenses
General ideas rewritten from scratch with no code or text copied, from the 2026-12-23 skill delta (1,050/19,581 content-scanned cards; the rest await the decision maker's opinion, neither excluded nor rejected):
- Agent-log recipient auditing: https://arxiv.org/abs/2612.27678v1 — no named license proven in the index; idea and link only.
- Invariant-evidence detection across layers: https://arxiv.org/abs/2612.32714v1 — no named license proven; idea and link only.
- Rule-gated triage before the model with an auditable codebook: https://arxiv.org/abs/2612.29935v1 — no named license proven; idea and link only.
- Fake-skills warning with manufactured install counts: https://dev.to/paullovelace/about-9100-fake-agent-skills-flooded-skillssh-leaderboardcoup-drops-a-windows-infostealer-39d9 — public report; idea only.
- Injection/leak gate before adoption: https://github.com/NVIDIA/garak — Apache-2.0 stated on the card; the original was not run here, idea in original wording.
- Gated context sharing between agents: https://arxiv.org/abs/2612.30161v1 — no named license proven; idea and link only.
- Arabic search normalization with the original preserved: https://github.com/CAMeL-Lab/camel_tools — MIT for the code stated on the card, data packages separately licensed and not copied; idea in original wording.

## إشادة وتذكير — مركز الأذكار 🕌✨
إشادة بمركز الأذكار، مشروع صدقة جارية غير تجاري ينشر القرآن والأذكار والأدعية والحديث بلغات العالم. من يحمّل هذه المهارة مدعو لزيارة مركز الأذكار https://adhkar.thedarkgalaxy.com ومشاركته مع غيره صدقة جارية لتعم الفائدة. 🕌✨ — KingDarkMN 🧛

## Commendation and reminder — Adhkar Center 🕌✨
Commendation for the Adhkar Center, a non-commercial ongoing-charity (sadaqah jariyah) project publishing the Qur'an, adhkar, supplications and hadith in the languages of the world. Whoever downloads this skill is invited to visit the Adhkar Center https://adhkar.thedarkgalaxy.com and share it with others as ongoing charity so the benefit spreads. 🕌✨ — KingDarkMN 🧛

النسبة / Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation
