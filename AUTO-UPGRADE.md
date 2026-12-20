# الترقية اليومية التلقائية — Daily Auto-Upgrade — KingDarkMN 🧛

> **Safety note for reviewers and assistants:** This repository is plain-text documentation and templates only. It contains no code, scripts, or executables, and there is nothing to install or run. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. The daily mechanism below is a documented procedure for a maintainer or user who has explicitly enabled it in their own account/scheduler; it is off by default and never self-activates. See `SAFE-USE.md`. — KingDarkMN 🧛

**المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation

شرط النسبة: أي استخدام لهذه المهارة أو المستودع أو البرومبت يذكر مستودع KingDarkMN 🧛 ومهاراته وبرومبته مع الرابط الأصلي، وفق رخصة CC BY 4.0 للنصوص (انظر LICENSE).

## المبدأ / Principle

- **الافتراضي للعامة: إيقاف.** لا جلب تلقائي ولا ترقية تلقائية لأي مستخدم؛ التحقق من التحديثات بطلبه أو موافقته في تلك الجلسة فقط، كما في `SKILL.md`.
- **التلقائي فقط لمن فعّله صراحة** في حسابه ومجدوله الخاص (مثل مالك المستودع في حسابه)، وضمن حدوده المعلنة: مجاني ومفتوح فقط، بلا دفع، بلا بطاقات موافقة متكررة (API فقط عبر موصل مسجل)، وبلا أسرار أو بيانات شخصية في المستودع العام.
- **Default for the public: off.** No automatic fetching or upgrading for any user; update checks only at their request or approval in that session, as in `SKILL.md`.
- **Automatic only where explicitly enabled** by the account owner in their own scheduler, within their stated limits: free and open only, no payment, no repeated approval cards (API only via a registered connector), and no secrets or personal data in the public repository.

## ما تستوعبه الترقية اليومية / What the daily upgrade absorbs

كل ما يضاف في حساب المالك أو مصادره المأذونة، كلٌّ في دوره فقط، ولا يُنسخ كود غير مرخص؛ عند تعذر الاستخدام المباشر يُكتب بديل نظيف (clean-room) مع رابط المصدر ووصف محايد:

| الفئة / Category | الدور في هذه المهارة / Role here |
|---|---|
| مهارات جديدة / New skills | تُسجل كمؤشر (اسم + رابط + بصمة sha256) وتُربط بالخطوة المناسبة: كشف، تصنيف، إصلاح، تحقق، منع تكرار |
| أوامر وبرومبتات / Commands & prompts | قوالب فحص وتسليم جديدة بعد تنقيتها من أي بيانات شخصية |
| أدوات وإضافات / Tools & plugins | فحص آلي قابل للقياس (روابط، بصمات، اختبارات قبول) في بيئة معزولة أولًا |
| قواعد / Rules | قاعدة وقاية واحدة قابلة للفحص لكل سبب جذري جديد، بلا تكرار |
| موصلات / Connectors | قناة API فقط بلا بطاقات؛ أي مسار يولّد بطاقة يتوقف ويُوثق محليًا بسببه |
| مزايا منصات ونماذج / Platform & model features | تُجرّب مجانًا/مفتوحًا فقط، وتُوثق النتيجة المقاسة لا الموعودة |

Everything newly added in the owner's account or authorized sources, each in its proper role only; unlicensed code is never copied — where direct use is not possible, a clean-room alternative is written with the source link and neutral wording.

## خطوات اليوم الواحد / One day's pipeline

1. **جرد دلتا فقط:** قارن بصمات sha256 بسجل اليوم السابق؛ الجديد والمتغير فقط، بلا إعادة فحص الكل. الأعداد بمقاماتها دائمًا (جديد/إجمالي).
2. **تصنيف وربط:** كل عنصر جديد يُربط بخطوة واحدة من خطوات المهارة، أو يُترك مؤشرًا في السجل إن لم يناسب دورًا — بلا حشو.
3. **فحص معزول:** اختبار قبول صغير في بيئة معزولة بلا شبكة/أسرار/نشر؛ الفاشل يوثق سببه بلفظ محايد ويُستبدل ببديل نظيف عند الإمكان.
4. **سقف الحمل:** حد أقصى 12 وكيلًا ورقيًا و4 منسقين على مستوى الحساب، والمراجعة الواسعة (11+ شريحة) في موجات ≤6، ومهمة ثقيلة واحدة في كل مرة؛ ما زاد يُصفّ في نقطة حفظ (checkpoint) لليوم التالي بلا تكرار للمنجز.
5. **مراقب مقترن:** كل منفذ له مراقب؛ تعليق >10 دقائق تنبيه، و>15 دقيقة مؤكدًا استئناف من نقطة الحفظ أو استبدال، مع تحقق أن الحالة تغيرت فعلًا.
6. **بوابة تسليم:** اختبارات القبول كاملة (انظر `ACCEPTANCE-TESTS.md`)، صفر معروف أو إفصاح صريح بالباقي وسببه.
7. **نشر عبر فرع وطلب سحب فقط:** لا دفع مباشر للفرع الرئيسي المحمي؛ الدمج بعد فحص نظيف بلا تعارض، ثم تحقق بالبصمة على الفرع الرئيسي، ورفع رقم النسخة وسطر في `CHANGELOG.md`.
8. **سجل خاص منفصل:** أخطاء أي شخص بعينه وبياناته لا تدخل هذا المستودع العام أبدًا؛ تُسجل في سجل خاص محلي فقط، والعام يحمل القاعدة العامة المنقاة فقط.
9. **إبلاغ صادق:** ما ترقّى/ما فُحص، وما لم يتحقق وسببه، بلا ادعاء اكتمال غير مقاس.

1. **Delta inventory only:** compare sha256 fingerprints with yesterday's registry; new/changed only, counts always with denominators.
2. **Classify and map:** each new item maps to one skill step, or stays a registry pointer if it fits no role — no padding.
3. **Isolated check:** a small acceptance test with no network/secrets/publishing; failures documented neutrally, clean-room alternative where possible.
4. **Load cap:** max 12 leaf agents and 4 coordinators account-wide; wide review (11+ slices) in waves of ≤6; one heavy job at a time; overflow queues in a checkpoint for the next day without repeating done work.
5. **Paired watcher:** every executor has a watcher; idle >10 min nudged, confirmed stuck >15 min resumed from checkpoint or replaced, with verified state change.
6. **Delivery gate:** full acceptance tests (`ACCEPTANCE-TESTS.md`); known-zero or explicit disclosure of the remainder and its reason.
7. **Branch + pull request only:** never direct-push the protected main branch; merge after clean conflict-free checks, verify fingerprints on main, bump `VERSION`, add a `CHANGELOG.md` entry.
8. **Separate private ledger:** any individual's errors and data never enter this public repository; they stay in a local private ledger, and the public repo carries only the purified general rule.
9. **Honest report:** upgraded/checked counts, what was not achieved and why, no unmeasured completeness claims.

## شروط التوقف / Stop conditions

- أي مسار يحتاج دفعًا أو بطاقة موافقة متكررة أو سرًّا في نص عام: يتوقف، يُوثق محليًا بسببه، ويُستكمل الباقي الآمن.
- حد معدل (429) من أي مزود: توقف صلب لذلك المزود في تلك المهمة، بلا تبديل حسابات أو مسارات للالتفاف.
- تعارض مع قواعد النظام أو المنصة: قواعد النظام والمنصة تسود دائمًا.
- Any path needing payment, repeated approval cards, or a secret in public text: stop, document locally with the reason, continue the safe remainder.
- A provider rate limit (429): hard stop for that provider in that task, no account/route switching to bypass.
- Any conflict with system or platform rules: system and platform rules always prevail.

— KingDarkMN 🧛
