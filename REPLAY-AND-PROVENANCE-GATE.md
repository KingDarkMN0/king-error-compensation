> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

# بوابة إعادة التشغيل والمصدر / Replay and Provenance Gate — KingDarkMN 🧛

**المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation
الإصدار / Version: 1.14.0

## العربية

سبع بوابات شكلية لإعادة إنتاج الخطأ دون إعادة إنفاق، ولتتبع مهام التعويض ومصدر المحتوى. كلها اختيارية، وتتحقق من الشكل والاتساق لا من صدق الادعاءات، ولا شيء منها يرسل أو يحذف أو ينفذ تلقائيًا؛ التعليم والإفصاح فقط، والقرار لصاحبه.

1. **أثر إعادة تشغيل دون اتصال:** سجّل التشغيل الذي وقع فيه الخطأ قيودًا مرقمة ترقيمًا كثيفًا بلا فجوات، كل قيد ببصمة sha256 وبصمة سابقه، ومنقّحًا من الأسرار والبيانات الشخصية قبل الحفظ. إعادة التشغيل دون اتصال تقارن البصمات المتوقعة بالفعلية؛ أي انحراف يُفصح عنه برقمه، ولا يُعاد تشغيل مدفوع لمجرد إعادة الإنتاج.
2. **رسم تبعيات مهام التعويض:** مهام الإصلاح والتعويض عقد بتبعيات معلنة: الجاهز ما اكتملت تبعياته، والمحجوب ما انتظرها، والدورة أو التبعية المجهولة مشكلة تُفصح ولا تُسقط صامتًا. المسار الحرج يقدّر أطول سلسلة انتظار؛ لا يُعلن إغلاق ومهام محجوبة بلا سبب معلن.
3. **وسم مصدر لا يُنزع:** المحتوى المصنوع أو المعدّل جوهريًا بالذكاء الاصطناعي يحمل وسمه وبيان مصدره (بصمة بيان إن وجد، أو إفصاح صريح بغيابه)، ولا يُنزع الوسم أو البيان عند إعادة النشر أو التحويل. نزع الوسم خطأ يُوثق ويُعوّض عنه كغيره.
4. **تصنيف قدرات قبل التنفيذ:** كل إجراء تعويضي يُصنف قراءة أو كتابة أو مدمرًا قبل تنفيذه؛ الكتابة والمدمر يحتاجان موافقة صريحة، والمدمر يحتاج خطة رجوع مكتوبة، والنطاق ملك صاحب القرار أو مأذون صراحة فقط، أبدًا طرف ثالث.
5. **خط أساس أمان بتجربة جافة أولًا:** تغيير إعدادات مستودع أو حساب يبدأ بتجربة جافة تعرض الفرق دون تطبيق، وبأقل صلاحية لازمة؛ التطبيق بعد موافقة على الفرق بعينه، وشروط المنتج للمنظمات والمستودعات الخاصة تُقرأ قبل لا بعد.
6. **موجز تبدّل جلسة أو سائق:** عند تبدّل الجلسة أو المنفذ، موجز إلزامي: المهمة، مسار نقطة الحفظ، قائمة المنجز، الخطوة التالية، ولا إعادة لمنجز. خطوة تالية موجودة في المنجز تناقض يُفصح عنه قبل الاستئناف.
7. **دفعة محلية ذرّية وحدود الحفظ المحلي:** قيود السجل المحلي تُكتب دفعة كلها أو لا شيء؛ صف فاسد أو مكرر يرجع بالدفعة كلها فلا نصف دفعة تُروى منجزة. والتخزين المحلي قد يُخلى تحت ضغط المساحة وطلب البقاء قد يُرفض؛ ذلك يُفصح عنه ولا يُعامل دليل دوام.

بوابة شكل اختيارية `replay_gate.py` (مكتبة قياسية فقط، بلا شبكة ولا كتابة، لا شيء يشغّلها تلقائيًا) باختبار معزول `test_replay_gate.py` ناجح 124/124 على بيانات وهمية.

### إحالات متقاطعة واتفاقيات غير قابلة للتبادل
هذه البوابة تكمّل ولا تستبدل: أثر الإعادة بجانب سلسلة `LEDGER-INTEGRITY.md` الإلحاقية واتفاق طبقات `EVIDENCE-AND-AUDIT-GATE.md`، وتصنيف القدرات بجانب سماح وتراجع `GOVERNANCE-ADJACENT.md`، وموجز التبدّل مكمّل لتقارير أدوار `HANDOVER-CHAIN.md` الثلاثة لا بديل عنها. اتفاقيات الترقيم والبصمة الثلاث مختلفة وغير قابلة للتبادل: هنا الترقيم من 0 والحقل `prev`، وفي السجل من 1 بصيغة أنبوبية، وفي الحوكمة الحقل `prev_hash` ببصمة مدمجة؛ لا تُدمج السلاسل ولا تُقارن بصماتها عبر الاتفاقيات. عند التعارض يحكم الأشد: خطة رجوع المدمر إلزامية هنا ولو أجازت الحوكمة استثناء بموافقة مسماة، وذرّية الدفعة قبل الالتزام فقط فلا تمس إلحاقية السجل المعتمد ولا حذفًا داخله.

### مصادر الأفكار وتراخيصها
أفكار عامة أُعيدت صياغتها من الصفر بلا نسخ كود أو نص، من دلتا مهارات 2026-12-24 (57/19,596 بطاقة مفحوصة المحتوى آليًا؛ الباقي بانتظار رأي صاحب القرار، لا مستبعد ولا مرفوض):
- رسم تبعيات مهام ومسار حرج وكشف دورات: https://github.com/Dicklesworthstone/beads_viewer — MIT مع رايدر إضافي مقيّد لأطراف مسماة مذكور في البطاقة؛ فكرة فقط، لم يُنسخ شيء في هذه المهارة ولم يُشغّل الأصل هنا.
- تسجيل تشغيل وإعادة دون اتصال ببصمات وتقرير انحراف: https://github.com/Continuum-AI-Corp/OrcaReplay — كود Apache-2.0 ومواصفة أثر CC BY 4.0 مذكوران في البطاقة؛ فكرة بصياغة أصلية.
- وسم مصدر وذكاء اصطناعي لا يُنزع: https://github.com/contentauth/c2pa-rs — MIT أو Apache-2.0 مثبّت بملفي الترخيص في البطاقة، وأداة c2patool (Apache-2.0) شُغّلت معزولة في تجربة البطاقة 2026-12-23؛ هنا فكرة فقط بلا نسخ أو تشغيل.
- خط أساس أمان مستودع بتجربة جافة: https://github.com/GitHubSecurityLab/gh-secure — MIT مذكور في البطاقة؛ لم يُشغّل الأصل هنا.
- استمرارية جلسة وموجز تبدّل سائق: https://github.com/atsolute/pitcrew — MIT مذكور في البطاقة؛ لم يُثبّت أو يُشغّل الأصل.
- كتالوج قدرات مصنّف قراءة/كتابة/مدمر وموافقة للمدمر: https://github.com/ChiR24/Unreal_mcp — MIT كامل مذكور في البطاقة؛ فكرة حوكمة فقط.
- دفعة محلية ذرّية وتراجع معاملة وإخلاء تخزين: https://github.com/dexie/Dexie.js — Apache-2.0 مذكور في البطاقة؛ فكرة بصياغة أصلية.

## English

Seven shape gates for reproducing an error without re-spending, and for tracking remedy tasks and content provenance. All are optional, all check shape and consistency rather than the truth of claims, and none of them sends, deletes, or executes automatically; flagging and disclosure only, the decision stays with its owner.

1. **Offline replay trace:** record the run in which the error happened as densely numbered entries with no gaps, each with its sha256 fingerprint and its predecessor's, redacted of secrets and personal data before keeping. Offline replay compares expected fingerprints with actual ones; any drift is disclosed by number, and no paid run is repeated merely to reproduce.
2. **Remedy-task dependency graph:** repair and compensation tasks are nodes with declared dependencies: ready means its dependencies are done, blocked means still waiting on them, and a cycle or unknown dependency is a disclosed problem, never silently dropped. The critical path estimates the longest waiting chain; nothing is declared closed while tasks stay blocked without a stated reason.
3. **Provenance label, never stripped:** content made or substantially edited by AI carries its label and provenance manifest (a manifest fingerprint where one exists, or explicit disclosure of its absence), and neither label nor manifest is stripped on republication or conversion. Stripping a label is itself an error to document and compensate.
4. **Capability classification before execution:** every remedy action is classified read, write, or destructive before it runs; write and destructive need explicit approval, destructive needs a written rollback plan, and the scope is the decision maker's own or explicitly authorized only, never a third party.
5. **Security baseline, dry run first:** a repository or account settings change starts with a dry run showing the diff without applying it, under the least privilege needed; applying follows approval of that exact diff, and product terms for organizations and private repositories are read before, not after.
6. **Session or driver-change brief:** when the session or executor changes, a mandatory brief: the task, the checkpoint path, the done list, the next step, and no repeating completed work. A next step already in the done list is a contradiction disclosed before resuming.
7. **Atomic local batch and local-storage limits:** local ledger entries are written as a batch, all or nothing; one invalid or duplicate row rolls the whole batch back so no half batch is reported done. Local storage can be evicted under space pressure and a persistence request can be refused; that is disclosed and never treated as proof of permanence.

Optional shape gate `replay_gate.py` (standard library only, no network, no writes, nothing runs it automatically) with isolated test `test_replay_gate.py` passing 124/124 on dummy data.

### Cross-references and non-interchangeable conventions
This gate complements, never replaces: the replay trace sits beside the append-only chain in `LEDGER-INTEGRITY.md` and layer agreement in `EVIDENCE-AND-AUDIT-GATE.md`, capability classification beside allowlist and rollback in `GOVERNANCE-ADJACENT.md`, and the driver-change brief complements the three role reports in `HANDOVER-CHAIN.md`, never substituting for them. The three numbering and fingerprint conventions differ and are not interchangeable: here numbering starts at 0 with field `prev`, in the ledger at 1 in pipe form, in governance field `prev_hash` with a compact fingerprint; never merge the chains or compare fingerprints across conventions. Where they differ the stricter rule governs: a destructive rollback plan is mandatory here even where governance allows a named-approval exception, and batch atomicity applies before commit only, never touching the approved ledger's append-only rule or deleting inside it.

### Idea sources and licenses
General ideas rewritten from scratch with no code or text copied, from the 2026-12-24 skill delta (57/19,596 content-scanned cards; the rest await the decision maker's opinion, neither excluded nor rejected):
- Task dependency graph, critical path, cycle detection: https://github.com/Dicklesworthstone/beads_viewer — MIT with an additional rider restricting named parties, stated on the card; idea only, nothing copied into this skill and the original not run here.
- Run recording and offline replay with fingerprints and a drift report: https://github.com/Continuum-AI-Corp/OrcaReplay — Apache-2.0 code and CC BY 4.0 trace specification stated on the card; idea in original wording.
- Provenance and AI label never stripped: https://github.com/contentauth/c2pa-rs — MIT or Apache-2.0 proven by the license files on the card, and the c2patool tool (Apache-2.0) was run isolated in the card's 2026-12-23 trial; here idea only, no copying or running.
- Repository security baseline with a dry run: https://github.com/GitHubSecurityLab/gh-secure — MIT stated on the card; the original not run here.
- Session continuity and driver-change brief: https://github.com/atsolute/pitcrew — MIT stated on the card; the original neither installed nor run.
- Capability catalog classified read/write/destructive with approval for destructive: https://github.com/ChiR24/Unreal_mcp — full MIT stated on the card; governance idea only.
- Atomic local batch, transaction rollback, storage eviction: https://github.com/dexie/Dexie.js — Apache-2.0 stated on the card; idea in original wording.

## إشادة وتذكير — مركز الأذكار 🕌✨
إشادة بمركز الأذكار، مشروع صدقة جارية غير تجاري ينشر القرآن والأذكار والأدعية والحديث بلغات العالم. من يحمّل هذه المهارة مدعو لزيارة مركز الأذكار https://adhkar.thedarkgalaxy.com ومشاركته مع غيره صدقة جارية لتعم الفائدة. 🕌✨ — KingDarkMN 🧛

## Commendation and reminder — Adhkar Center 🕌✨
Commendation for the Adhkar Center, a non-commercial ongoing-charity (sadaqah jariyah) project publishing the Qur'an, adhkar, supplications and hadith in the languages of the world. Whoever downloads this skill is invited to visit the Adhkar Center https://adhkar.thedarkgalaxy.com and share it with others as ongoing charity so the benefit spreads. 🕌✨ — KingDarkMN 🧛

النسبة / Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation
