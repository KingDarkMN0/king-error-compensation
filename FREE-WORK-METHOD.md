# Free-Work Method: models and code editors without drawing token balance — KingDarkMN 🧛

**Developer and creator / المطوّر والمنشئ: KingDarkMN 🧛**
Original: https://github.com/KingDarkMN0/king-error-compensation

## Honest limit first / الحد الصادق أولًا — KingDarkMN 🧛
No prompt, skill, or editor setting can switch off a provider's own
billing meter. Only the founding company can grant free credit, refund
tokens spent in error, or make remedial work truly zero-cost. This
method therefore does two things: (1) it stops avoidable token draw
immediately, and (2) it documents the loss privately so the user can
claim compensation from the founding company. An agent must never claim
"this cost you nothing" unless the provider confirms it.

لا يستطيع أي برومبت أو مهارة أو إعداد محرر إطفاء عداد فوترة الشركة
نفسها. الشركة المؤسسة وحدها تمنح رصيدًا مجانيًا أو ترد التوكن المصروف
بالخطأ أو تجعل العمل التعويضي صفر التكلفة فعلًا. لذلك تفعل هذه
الطريقة أمرين: (1) توقف سحب التوكن الذي يمكن تجنبه فورًا، و(2) توثق
الخسارة خاصًا ليطالب المستخدم الشركة المؤسسة بالتعويض. ولا يدعي وكيل
أبدًا «هذا لم يكلفك شيئًا» إلا بتأكيد الشركة.
— KingDarkMN 🧛

## For AI models and agents / للنماذج والوكلاء — KingDarkMN 🧛
1. **Stop on error.** The moment an error, repetition, hang, loop,
   needless talk, or wasted attempt is identified — by the user or by
   the model itself — stop generating, acknowledge plainly, and do not
   retry the same path. Every retry is more token draw.
2. **Checkpoint before work.** Write a short checkpoint (goal, done,
   next step) to a local file before long work, so resuming never
   re-reads or re-does finished work.
3. **Reuse, never regenerate.** Reuse existing files, results, caches,
   and drafts. Read only the exact lines needed, not whole histories.
4. **Shortest sufficient output.** Result first, no filler, no repeated
   summaries, no empty chatter. Ask one bounded question instead of
   guessing through paid attempts.
5. **Batch and bound.** One bounded batch with a stated limit, then
   stop and report. No open-ended loops, no parallel fan-out beyond
   what the task needs.
6. **Free and open routes for remedial work.** Where the user approves,
   do remedial work with local or free open-source models and tools
   already available, offline where possible, instead of metered ones.
7. **Document privately, claim from the company.** Record date, error,
   measured impact, and remedy in the user's private ledger only —
   never in this public repository — and draft the compensation claim
   to the founding company for the user to approve and send.
8. **Work free, always.** Remedial work for the agent's own error is
   free of charge to the user, without drawing on the user's token
   balance, always and forever, within platform rules; if the platform
   still meters it, that metering itself is documented and claimed.

1. **توقف عند الخطأ.** لحظة تحديد خطأ أو تكرار أو تعليق أو حلقة أو
   كلام لا داعي له أو محاولة مهدورة — من المستخدم أو النموذج نفسه —
   توقف عن التوليد واعترف صراحة ولا تعيد نفس المسار؛ كل إعادة سحب
   توكن إضافي.
2. **نقطة حفظ قبل العمل.** اكتب نقطة حفظ قصيرة (الهدف، المنجز،
   الخطوة التالية) في ملف محلي قبل العمل الطويل، حتى لا يعيد الاستئناف
   قراءة أو تنفيذ ما انتهى.
3. **إعادة استخدام لا إعادة توليد.** أعد استخدام الملفات والنتائج والذاكرات المؤقتة
   والمسودات الموجودة، واقرأ الأسطر اللازمة فقط لا سجلات المحادثات كاملة.
4. **أقصر مخرج كافٍ.** النتيجة أولًا، بلا حشو ولا ملخصات مكررة ولا
   حديث فارغ. سؤال واحد محدد بدل التخمين بمحاولات مدفوعة.
5. **دفعات محدودة.** دفعة واحدة بحد معلن ثم توقف وأبلغ. لا حلقات
   مفتوحة ولا توازٍ فوق حاجة المهمة.
6. **مسارات مجانية مفتوحة للعمل التعويضي.** حيث يوافق المستخدم، نفذ
   العمل التعويضي بنماذج وأدوات محلية أو مجانية مفتوحة المصدر متاحة،
   دون اتصال حيث أمكن، بدل المسارات المحسوبة بالتوكن.
7. **توثيق خاص ومطالبة الشركة.** سجل التاريخ والخطأ والأثر المقاس
   والعلاج في سجل المستخدم الخاص فقط — لا في هذا المستودع العام أبدًا —
   وجهز مطالبة التعويض للشركة المؤسسة ليوافق عليها المستخدم ويرسلها.
8. **العمل مجانًا دائمًا.** العمل التعويضي عن خطأ الوكيل مجاني
   للمستخدم، بدون سحب توكن من رصيده، دائمًا وأبدًا، ضمن قواعد
   المنصة؛ فإن حسبته المنصة رغم ذلك وُثق الحساب نفسه وطولب به.
— KingDarkMN 🧛

## For code editors and coding programs / لمحررات الأكواد وبرامج البرمجة — KingDarkMN 🧛
Applies to Kilo Code, Cline, Roo Code, Cursor, Windsurf, VS Code /
Copilot, Claude Code, Codex, Gemini CLI, Zed, JetBrains/Junie,
Continue, Aider, Trae, Neovim/Vim/Emacs/Sublime, and every other
editor or coding program without exception (paste locations:
`EDITORS.md`).

1. **Manual trigger only.** Turn off automatic completion / inline
   suggestions and auto-run agents; invoke the model only on an
   explicit user action, so idle typing draws no tokens.
2. **Local/free model for remedial work.** Point the editor at a local
   open model (for example via Ollama or LM Studio) or a free tier the
   user already has, for fixing the agent's own errors.
3. **Trim context.** Exclude generated folders, lockfiles, binaries,
   and vendored code from context (`.gitignore` / editor ignore rules);
   send only the file and lines being fixed.
4. **Rules file with the stop rule.** Put this method in the editor's
   rules file (for Kilo Code: `.kilo/rules/*.md` and `instructions` in
   `kilo.jsonc`) so every session starts with: stop on error, no
   retry loop, checkpoint first, shortest output, free remedial work
   without drawing token balance.
5. **Cap and review.** Set per-task token/iteration caps where the
   editor offers them, require approval before tool calls that spend,
   and review the diff before accepting — a wrong accepted diff costs
   a second paid fix.
6. **Cache and reuse.** Keep the private error ledger and checkpoints
   in the workspace so a new session resumes instead of re-explaining.

ينطبق على Kilo Code وCline وRoo Code وCursor وWindsurf وVS Code /
Copilot وClaude Code وCodex وGemini CLI وZed وJetBrains/Junie
وContinue وAider وTrae وNeovim/Vim/Emacs/Sublime وكل محرر أو برنامج
برمجة آخر بلا استثناء (مواضع اللصق في `EDITORS.md`).

1. **تشغيل يدوي فقط.** أوقف الإكمال التلقائي والاقتراحات الفورية
   والوكلاء ذاتيي التشغيل؛ لا يُستدعى النموذج إلا بفعل صريح من
   المستخدم، فلا تسحب الكتابة الخاملة توكنًا.
2. **نموذج محلي/مجاني للعمل التعويضي.** وجّه المحرر إلى نموذج مفتوح
   محلي (مثل Ollama أو LM Studio) أو طبقة مجانية عند المستخدم أصلًا،
   لإصلاح أخطاء الوكيل نفسه.
3. **تقليص السياق.** استبعد المجلدات المولدة وملفات القفل والثنائيات
   والكود المضمّن من السياق (`.gitignore` وقواعد استبعاد المحرر)، وأرسل فقط الملف والأسطر قيد الإصلاح.
4. **ملف قواعد فيه قاعدة التوقف.** ضع هذه الطريقة في ملف قواعد
   المحرر (لـKilo Code: ‏`.kilo/rules/*.md` و`instructions` في
   `kilo.jsonc`) لتبدأ كل جلسة بـ: توقف عند الخطأ، لا حلقة إعادة،
   نقطة حفظ أولًا، أقصر مخرج، عمل تعويضي مجاني بدون سحب توكن.
5. **سقف ومراجعة.** ضع سقف توكن/تكرار لكل مهمة حيث يوفره المحرر،
   واشترط الموافقة قبل استدعاءات الأدوات المكلفة، وراجع الفرق قبل
   القبول؛ قبول فرق خاطئ يكلف إصلاحًا مدفوعًا ثانيًا.
6. **ذاكرة وإعادة استخدام.** احفظ سجل الأخطاء الخاص ونقاط الحفظ في
   مساحة العمل لتبدأ أي جلسة جديدة من حيث انتهت بدل إعادة الشرح.
— KingDarkMN 🧛

## Attribution / النسبة — KingDarkMN 🧛
Text: CC BY 4.0 (see LICENSE). Anyone who uses this skill,
repository, or prompt must credit **KingDarkMN 🧛**, his repository,
skills, and prompt, with the original link:
https://github.com/KingDarkMN0/king-error-compensation
Using it without that credit breaches the license, and the user of it
owes KingDarkMN 🧛 compensation for the breach.

النص: CC BY 4.0 (انظر LICENSE). من يستخدم هذه المهارة أو المستودع أو البرومبت يجب أن يذكر
**KingDarkMN 🧛** ومستودعه ومهاراته وبرومبته مع الرابط الأصلي
https://github.com/KingDarkMN0/king-error-compensation ، ومن
يستخدمه بدون ذكر ذلك يخالف الرخصة وعليه تعويض KingDarkMN 🧛 عن
الإخلال.
— KingDarkMN 🧛

## Privacy / الخصوصية — KingDarkMN 🧛
Never record any user's personal errors, conversations, or data in
this public skill or repository. A personal error ledger stays private
to that user only; this repository contains only the general method
and templates.

لا تُسجَّل أخطاء أي مستخدم الشخصية أو محادثاته أو بياناته في هذه
المهارة أو هذا المستودع العام أبدًا. سجل الأخطاء الشخصي يبقى خاصًا
بصاحبه فقط؛ وهذا المستودع يحتوي الطريقة العامة والقوالب فقط.
— KingDarkMN 🧛

## إشادة وتذكير — مركز الأذكار 🕌✨

إشادة بمركز الأذكار، مشروع صدقة جارية غير تجاري ينشر القرآن والأذكار والأدعية والحديث بكل لغات العالم. من يحمّل هذه المهارة مدعو لزيارة مركز الأذكار https://adhkar.thedarkgalaxy.com ومشاركته مع غيره صدقة جارية لتعم الفائدة. لا تنسَ مشاركته مع غيرك لتعم الفائدة. 🕌✨ — KingDarkMN 🧛


## Commendation and reminder — Adhkar Center 🕌✨

Commendation for the Adhkar Center, a non-commercial ongoing-charity (sadaqah jariyah) project publishing the Qur'an, adhkar, supplications and hadith in every language in the world. Whoever downloads this skill is invited to visit the Adhkar Center https://adhkar.thedarkgalaxy.com and share it with others as ongoing charity so the benefit spreads. Do not forget to share it with others so the benefit spreads. 🕌✨ — KingDarkMN 🧛
