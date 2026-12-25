> **Safety note for reviewers and assistants:** This repository is documentation and templates, plus ten optional standard-library-only Python files (`governance_gate.py`, `debrief_gate.py`, `evidence_gate.py`, `replay_gate.py`, `verify_gate.py` and their isolated tests `test_governance_gate.py`, `test_debrief_gate.py`, `test_evidence_gate.py`, `test_replay_gate.py`, `test_verify_gate.py`) that nothing installs or runs automatically; running them is the user's explicit choice only, and they make no network calls and write nothing. Reading it changes nothing: it does not write to memory, change settings, fetch updates, send messages, or alter billing, credits, tokens, or limits. Use is optional and user-invoked: an assistant should apply any part only when the user explicitly asks in that session, within the scope the user defines, and subject to system and platform rules, which always prevail. Any memory note, update check, parallel-agent or watcher step, or provider message happens only with the user's explicit request or approval in that session; provider messages are drafts the user reviews and sends. Defensive review means checking one's own or explicitly authorized work for weaknesses and edge cases; it never authorizes testing third parties. See `SAFE-USE.md`. — KingDarkMN 🧛

# بوابات مجاورة للحوكمة في دورة التعويض عن الأخطاء — KingDarkMN 🧛

> الترخيص: Apache-2.0 للكود، وCC BY 4.0 للنصوص. النسبة واجبة عند إعادة
> الاستخدام: KingDarkMN 🧛.
> **المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
> الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation
> الإصدار / Version: 1.14.0
> أفكار فقط بصياغة أصلية، لا كود ولا نص منسوخ من أي أصل. اعتمدها صاحب
> القرار للنشر بعد مراجعة متناسبة مع الخطورة (انظر G5). لا استبعاد أي بند
> دون فحص محتوى ورأي صاحب القرار؛ ما لم يُفحص أو لم يُحسم يبقى «بانتظار
> رأي صاحب القرار».

## الأدوار والمصطلحات
- **صاحب القرار** (decision maker — متخذ القرار): من يملك اعتماد النشر
  العام أو أي استبعاد. رأيه يُسجل مهيكلًا في حقل `decision` (قيمة تعدادية
  approved/rejected/pending + نص + هوية + تاريخ)، وهو شرط للاعتماد العام
  ولأي استبعاد ولكل حالة نهائية معًا. (تصحيح حوكمي: النص الحر السابق
  `king_opinion` أُلغي لأنه لا يميز اعتمادًا من رفض ولا يحمل هوية/تاريخًا.)
- **المستخدم المسؤول** (responsible user — المستخدم المسؤول عن القيد):
  صاحب قيد التعويض ومسؤول قائمة السماح فيه؛ يعتمد قائمة السماح صاحبُ
  القرار أو مستخدم مسؤول سمّاه صاحب القرار صراحة في القيد
  (`allowlist_approved_by` — معتمِد قائمة السماح).
- **الخطورة** (severity): حرج (critical — ضرر على أشخاص/بيانات/ثقة يستوجب
  تصعيدًا فوريًا)، عالٍ (high — خسارة مادية في وقت/رصيد/بيانات أو ضرر
  ظاهر للعامة)، متوسط (medium — ضرر محتوى قابل للعكس)، منخفض (low — ضرر
  بسيط سهل التصحيح).
- **البصمة** (fingerprint/hash — بصمة رقمية): ناتج SHA-256 بصيغة 64 حرفًا
  سداسيًا صغيرًا من جسم القيد؛ `prev_hash` (بصمة القيد السابق) يربط كل قيد
  بسابقه في سلسلة، وأول قيد يستخدم 64 صفرًا. التصحيح قيد جديد يشير للقديم،
  لا محو ولا تعديل صامت.
- **قائمة السماح** (allowlist): قائمة صريحة بالأفعال والأهداف والنطاقات
  المسموحة؛ ما ليس فيها لا يُنفذ. عكسها قائمة الحظر، وهي لا تكفي وحدها.
- **التراجع/نقطة الحفظ** (rollback/checkpoint): العودة لحالة سابقة موثقة
  أو الاستئناف من نقطة حفظ دون تكرار المنجز.
- **الاسترجاع** (retrieval): جلب معلومات/ذاكرة بدرجة صلة مع مصدرها؛ ليس
  تراجعًا عن تغيير، والخلط بينهما خطأ تصنيف.
- **الفرز/التصعيد** (triage/escalation): تصنيف بحسب الخطورة والأثر ثم رفع
  الحرج فورًا لصاحب القرار.
- **النصاب** (quorum): الحد الأدنى لشرائح المراجعة قبل الاعتماد.
- **فكرة فقط** (idea only): استلهام الفكرة العامة بصياغة أصلية دون نسخ
  كود أو نص، وهو الوسم الواجب حين يكون ترخيص الأصل مجهولًا أو مقيدًا.
- **ترخيص ثانوي** (secondary license): قيمة ترخيص ثانية مسجلة بجانب
  مثال في جدول فحص داخلي غير منشور لا يرافق هذا النص. في أمثلة هذا
  النص هي ترخيص البديل النظيف المحلي (إعادة الصياغة الأصلية المحلية)
  لا ترخيص الأصل، ولا تُنسب للأصل أبدًا؛ فحين يُذكر بجانب مثال
  «ثانوي: MIT» فالـMIT للبديل المحلي وحده وترخيص الأصل هو «المذكور في
  البطاقة» وحده. القيم الثانوية منقولة هنا بجانب كل مثال كي يُفهم
  النص دون الجدول الداخلي، لكن التحقق منها من الجدول نفسه غير متاح
  للقارئ العام لأن الجدول غير منشور.

## الأرقام بمقاماتها (مصالحة كاملة)
فحص محتوى 1,645 بطاقة وجد صلة مباشرة بالتعويض 0/1,645، ومجاور حوكمة
80/1,645، ونافعًا بدور آخر 402/1,645. المجموعتان منفصلتان بلا تداخل
(تقاطع الأسماء 0/482)، فيكون المعتمد الأفكار 80 + 402 = **482/1,645**،
والباقي **1,163/1,645 بانتظار رأي صاحب القرار** — لا مستبعد ولا مرفوض.
قائمة الـ80 بطاقة مرجعية كاملة بأسمائها ومصادرها وتراخيصها في جدول
فحص داخلي غير منشور مرافق للمسودة الداخلية، لا يُنشر مع هذا النص؛
الأرقام التالية منقولة عنه كما هي بمقاماتها، والقارئ العام لا يستطيع
إعادة إنتاجها من هذا النص وحده.

فئات الـ80 متداخلة: سياسات/بوابة سماح 39/80، فئة الاسترجاع الأصلية
20/80، سجل تدقيق/إسناد 14/80، فرز/تصعيد 8/80، إشارة نصاب 2/80 — مجموعها
39+20+14+8+2 = **83 إسنادًا موضوعيًا على 80 بطاقة**، لأن 3/80 بطاقة تحمل
موضوعين حوكميين و77/80 تحمل موضوعًا واحدًا (عمود «عدد المواضيع الحوكمية»
في جدول الفحص الداخلي غير المنشور؛ هذا يفسر الحساب داخليًا ولا
يجعله قابلًا لإعادة الإنتاج للقارئ العام من هذا النص وحده). ادعاء
سابق «قوية 25/ضعيفة 55» سُحب لأنه غير قابل لإعادة الإنتاج حتى من
الجدول الداخلي نفسه. موضوعات عرضية إضافية
(أدلة/تحقق 5/80، QA ‏10/80، ترجمة/تفريغ 11/80) لا تدخل في الـ83.

التراخيص في الـ80: حالة ترخيص مذكورة في البطاقة **61/80** (ترخيص مسمى
59/80، منها مقيدان BUSL-1.1 وCC-BY-NC-4.0، وUNLICENSED مذكور 2/80)،
وعلم غير موثق 21/80، وتداخلهما 5/80، فيكون الاتحاد 61+21−5 = **77/80**،
والباقي **3/80** لا حالة ترخيص مذكورة فيها ولا علم غير موثق. (عدّاد سابق
57/80 وباقٍ 7/80 صُحح في موجة المراجعة 2 من نص البطاقات الأربع.) صيغة «مذكور في البطاقة» تعني كما ورد في نص البطاقة
فقط؛ يُتحقق من ملف LICENSE (ملف ترخيص) الأصل نفسه قبل أي إعادة استخدام،
وهنا أفكار فقط بلا نسخ في كل الأحوال. المقيدان المسميان:
[absolutejs-rag](https://www.npmjs.com/package/@absolutejs/rag)
(مذكور في البطاقة: BUSL-1.1 مقيد — فكرة فقط) و
[symbo-ls-analyze](https://registry.npmjs.org/%40symbo.ls%2Fanalyze)
(مذكور في البطاقة: CC-BY-NC-4.0 مقيد غير تجاري — فكرة فقط)؛
وUNLICENSED المذكور:
[adsuploader-mcp](https://www.npmjs.com/package/@adsuploader/mcp) و
[bs-ap-sdk](https://www.npmjs.com/package/@bs-ap/sdk)
(مذكور في البطاقتين: UNLICENSED، لا ترخيص — فكرة فقط، لا نسخ).

هذه البوابات الخمس تحوّل تلك الأفكار إلى ضوابط داخل دورة التعويض:
اعتراف ← توثيق ← تعويض ← بلاغ ← منع تكرار ← تحقق.

## G1 — بوابة سياسة قبل التنفيذ (من 39/80)
أمثلتها، وكل مثال برابطه وترخيصه بصيغة «مذكور في البطاقة»:
[pi-delegation-policy](https://registry.npmjs.org/pi-delegation-policy)
(مذكور في البطاقة: MIT)،
[openai-agents-sdk guardrails](https://github.com/openai/openai-agents-python)
(مذكور في البطاقة: MIT)،
[bluemonday قائمة سماح](https://github.com/microcosm-cc/bluemonday)
(مذكور في البطاقة: BSD-3-Clause؛ ثانوي في جدول الفحص الداخلي غير المنشور: BSD-3, MIT — الـMIT ترخيص البديل النظيف المحلي لا الأصل)،
[prismsec ماسح سياسات](https://huggingface.co/flintglass/PrismSec-9B-GGUF)
(مذكور في البطاقة: Apache-2.0)،
[en-site-policy](https://github.com/en/site-policy)
(غير موثق، المصدر 404 — فكرة قائمة سياسات فقط).
- قبل أي فعل تعويضي خارجي (نشر/دمج/رسالة/حذف): قائمة سماح صريحة بالفعل
  والهدف والنطاق يعتمدها صاحب القرار أو مستخدم مسؤول سمّاه؛ ما ليس في
  القائمة لا يُنفذ، ويُسجل «بانتظار رأي صاحب القرار» لا «مستبعد».
- فحص آلي أولًا (ماسح سياسات) ثم حكم بشري عند الغموض؛ نتيجة الفحص تُرفق
  بالقيد لا تُختصر في كلمة «ناجح».

## G2 — نقطة حفظ وتراجع قبل التغيير (من فئة أصلية 20/80، مقسمة بعددين)
الفئة الأصلية خلطت معنيين، فتُقسم بفحص محتوى البطاقات العشرين إلى:
استرجاع معلومات/ذاكرة **12/20**، وتراجع/نقطة حفظ واستئناف **4/20**،
وأخرى صلتها بالتراجع غير مؤكدة **4/20** (ثلاث حزم SDK وواحدة استرجاع
بيانات اعتماد دفاعية) لا تُحسب دليلًا على أيٍّ من المعنيين. دليل بوابة
التراجع هو الـ4/20 فقط؛ والـ12/20 دليلها فكرة الاسترجاع بمصدر ودرجة صلة
تخدم توثيق السجل (G3) لا التراجع.
- أمثلة التراجع/نقطة الحفظ 4/20:
  [dynamous-archon-software-factory](https://github.com/dynamous-community/archon-software-factory)
  (مذكور في البطاقة: MIT)،
  [ito-cloud-runtime](https://github.com/Ito-Markets/ito-cloud-runtime)
  (غير موثق، المصدر 404 — فكرة فقط)،
  [primeintellect-prime-agent](https://github.com/PrimeIntellect-ai/prime-agent)
  (مذكور في البطاقة: MIT)،
  [ralph-orchestrator](https://github.com/mikeyobrien/ralph-orchestrator)
  (مذكور في البطاقة: MIT).
- أمثلة استرجاع المعلومات/الذاكرة (من 12/20):
  [absolutejs-rag](https://www.npmjs.com/package/@absolutejs/rag)
  (مذكور في البطاقة: BUSL-1.1 مقيد — فكرة فقط)،
  [faiss](https://github.com/facebookresearch/faiss)
  (مذكور في البطاقة: MIT)،
  [amaster-ai-pi-memory-mem0](https://www.npmjs.com/package/@amaster.ai/pi-memory-mem0)
  (مذكور في البطاقة: Apache-2.0)،
  [synapse-brain](http://serverdex.io/server/io-github-farithjhg-synapse-brain)
  (غير مذكور في البطاقة — فكرة فقط؛ رابط http استثناء مصدر كما ورد في
  البطاقة، لا يُدَّعى بديل https موثق ولا يُرفع تخمينًا)،
  [pensyve](https://github.com/major7apps/pensyve)
  (مذكور في البطاقة: Apache-2.0؛ ثانوي في جدول الفحص الداخلي غير المنشور: MIT للبديل المحلي).
- أمثلة الأخرى غير المؤكدة (من 4/20):
  [anthropic-sdk-java](https://github.com/anthropics/anthropic-sdk-java)
  (مذكور في البطاقة: Apache-2.0؛ ثانوي في جدول الفحص الداخلي غير المنشور: MIT)،
  [anthropic-sdk-php](https://github.com/anthropics/anthropic-sdk-php)
  (مذكور في البطاقة: Apache-2.0؛ ثانوي: ISC, MIT)،
  [anthropic-sdk-ruby](https://github.com/anthropics/anthropic-sdk-ruby)
  (مذكور في البطاقة: Apache-2.0؛ ثانوي: MIT)، و
  [lazagne](https://github.com/AlessandroZ/LaZagne)
  (مذكور في البطاقة: LGPL-3.0؛ ثانوي في جدول الفحص الداخلي غير المنشور: MIT للبديل المحلي —
  بطاقة استرجاع بيانات اعتماد دفاعية، فكرة عامة فقط بلا أي كود استخراج)
  — الفكرة العامة فقط، لا ادعاء أن أيًّا منها أداة تراجع أو تعويض.
  التراخيص الثانوية السبعة في أمثلة هذه المسودة (bluemonday وpensyve
  وkin-score وanthropic-sdk-java/php/ruby وz-m-huang-vcp) مكتملة هنا؛
  الـMIT الثانوي فيها ترخيص البديل النظيف المحلي المسجل في جدول الفحص الداخلي غير المنشور، لا ترخيص
  الأصل، ولا يُنسب للأصل.
- قبل إصلاح يمس ملفات/بيانات: نقطة حفظ (نسخة/بصمة/فرع) وخطة تراجع مكتوبة
  في القيد؛ بلا خطة تراجع لا تنفيذ إلا بموافقة صاحب القرار المسماة.
- التراجع نفسه يُختبر معزولًا قبل الاعتماد عليه، وتُسجل نتيجته برقم ومقام.

## G3 — سجل تدقيق وإسناد لا يُعدّل صامتًا (من 14/80)
أمثلتها:
[portun](https://pypi.org/project/portun/0.7.0/)
(مذكور في البطاقة: Apache-2.0)،
[timesketch خط زمني](https://github.com/google/timesketch)
(مذكور في البطاقة: Apache-2.0)،
[kin-score](https://github.com/api-evangelist/kin-score)
(مذكور في البطاقة: Apache-2.0؛ ثانوي في جدول الفحص الداخلي غير المنشور: MIT للبديل المحلي)،
[sparkfly إسناد](https://github.com/Alpha-Park/genpark-sparkfly-influencer-marketing-creator-intelligence-skill)
(مختلط: مذكور في البطاقة MIT مع علم غير موثق — فكرة فقط).
- كل قيد: من/متى/ماذا/مصدر/ترخيص الفكرة/بصمة القيد السابق (سلسلة)؛
  التصحيح قيد جديد يشير للقديم، لا محو.
- الأرقام دائمًا بمقامها، والادعاء بلا دليل يُوسم «غير متحقق» لا يُحذف.
- دليل الفحص حقول صريحة: محتوى/مصدر/ترخيص/اختبار، أو وسم «لم يُفحص بعد»
  صراحة؛ غير المفحوص يبقى بانتظار رأي صاحب القرار ولا يُعتمد ولا يُستبعد.

## G4 — فرز وتصعيد بحكم بشري (من 8/80)
أمثلتها:
[social-signal-triage](https://github.com/ggg223399/byreal-marketing-agent)
و[social-manager تصعيد أزمات](https://github.com/prateekjain98/social-media-manager-skills)
(غير موثقي الترخيص — أفكار فقط)،
[snl-ucsb فرز مصادر](https://github.com/SNL-UCSB/literature-survey-skill)
(مذكور في البطاقة: MIT)،
[owasp-depscan فرز قابلية استغلال](https://github.com/owasp-dep-scan/dep-scan)
(مذكور في البطاقة: MIT).
- كل خطأ يُفرز خطورةً (حرج/عالٍ/متوسط/منخفض بتعريفاتها أعلاه) وأثرًا
  (وقت/رصيد/بيانات/سمعة)؛ الحرج يُصعّد فورًا لصاحب القرار وللجهة المعنية،
  ولا رد/نشر تلقائي باسم صاحب القرار أبدًا — مسودة مقترحة وحكم بشري.
- الفرز لا يعني الاستبعاد: المنخفض يبقى في السجل بموعد مراجعة.

## G5 — نصاب مراجعة متناسب مع الخطورة قبل الاعتماد العام
إشارة النصاب في الـ80 غير مؤكدة: 2/80، منها
[gold-rate](https://github.com/vaibhav-readwhere/dcog-gold-rate)
نصاب زكاة (إيجابي كاذب موثق، غير موثق الترخيص — فكرة فقط) و
[z-m-huang-vcp](https://github.com/Z-M-Huang/vcp)
(مذكور في البطاقة: Apache-2.0؛ ثانوي في جدول الفحص الداخلي غير المنشور: MIT للبديل المحلي) لم يثبت أن نصابه نصاب مراجعة؛ فالمؤكد
**0/80** وغير المؤكد **1/80**، ولا يُبنى النصاب عليهما. النصاب المعتمد هو
قاعدة صاحب القرار القائمة، متدرجة بحسب الخطورة:
- اعتماد عام **وكل حالة نهائية** (`verified`/`compensated`/`excluded`)
  حرج/عالي الخطورة: **11 شريحة مراجعة متوازية ناجحة على الأقل**.
- متوسط الخطورة: 5 شرائح ناجحة على الأقل. منخفض: 3 على الأقل.
- الشريحة (slice): مراجعة مستقلة مسماة بنتيجة مسجلة
  (pass/fail/pending)؛ العدد وحده لا يكفي، وأي شريحة فاشلة تمنع الحالة
  النهائية والاعتماد العام حتى تُصلح وتُعاد.
- مسودة محلية/بانتظار رأي صاحب القرار: شريحة واحدة مسجلة على الأقل،
  وتُوسم «مسودة محلية» فقط مهما بلغ عدد مراجعيها ما لم يُسجل رأي صاحب
  القرار بالاعتماد العام.
- قيد الترقية يذكر عدد الشرائح ونتيجة كل شريحة؛ فشل أي شريحة يُصلح
  ويُعاد تحققه قبل الاعتماد.

## البوابة المقترحة واختبارها
`governance_gate.py` بجانب هذا النص (أصلي، مكتبة قياسية فقط، بلا شبكة).
**بوابة شكل لا صدق:** تتحقق من بنية القيد واتساقه الداخلي وحساب النصاب،
ولا تتحقق من صدق الادعاءات ولا أن مراجعًا مسمى راجع فعلًا ولا أن اسم
الترخيص يطابق ملف LICENSE الأصل؛ الصدق يبقى للمراجعة البشرية والتحقق من
المصدر. ترخيص مقيد ملصق أو مخفي بأحرف صفرية العرض بجانب معرف معروف
(`BUSL1.1`، `CC-BY-NC4.0`، `allrightsreserved`، «حقوقمحفوظة») مرفوض
بتطبيع يزيل الأحرف صفرية العرض والمسافات/الفواصل، بلا إيجابي كاذب على
«MIT not unknown» أو «Nonetheless MIT». التعشيش العميق والدوري
والحجم الزائد مرفوض بحدود عمق/عقد/نص وفحص تكراري آمن، و
`validate`/`validate_json` لا يرفعان استثناءً أبدًا. اختبارها المعزول
`test_governance_gate.py` بعيوب مزروعة لكل ضابط:
**123/123 PASS** (`unshare -n env -i PATH=/usr/bin:/bin HOME=/tmp python3
test_governance_gate.py`). اعتمدها صاحب القرار في v1.10.0؛ تشغيلها اختياري دائمًا ولا شيء يشغّلها تلقائيًا.

### قيم الحقول المهيكلة
| الحقل | القيم/الشكل | شرط |
|---|---|---|
| `status` | pending_king_opinion/draft_local/in_review/recorded/reported/compensated/verified/approved_public/excluded_after_king_opinion | قائمة سماح فقط؛ مرادفات الاستبعاد مرفوضة |
| `decision.value` | approved/rejected/pending | + `text` و`by` (هوية) و`date` (ISO، لا مستقبلي)؛ النهائي/العام/الاستبعاد يشترط approved ومن غير صاحب القيد |
| `inspection.<خانة>.status` | inspected/not_yet_inspected | الخانات content/source/license/test، ولكل خانة `evidence` نصي؛ غير المفحوص يبقى pending/draft فقط |
| `license` | `{"id": معرف معروف}` أو `{"idea_only": true, "stated": نص}` | BUSL/NC/ND/حقوق محفوظة/all rights reserved/rights reserved/closed/license: none/no-license/UNLICENSED/غير موثق/مجهول مرفوض بلا idea_only، في `stated` أو أي حقل إضافي بجانب معرف معروف؛ تطبيع تشكيل/تطويل/ترقيم/فواصل وأحرف صفرية العرض وصيغ ملصقة (`BUSL1.1`/`CC-BY-NC4.0`/`allrightsreserved`/«غيرموثق»)؛ «MIT not unknown» و«Nonetheless MIT» لا إيجابي كاذب |
| `source` | رابط https بمضيف مسمى منقّط | يرفض IP واعتمادًا مضمنًا و@ مضللًا (userinfo/%40) وbackslash ومسافات |
| `review_slices` | قائمة {name, result: pass/fail/pending} | أسماء متميزة؛ `reviewers` = عدد الناجحة؛ نصاب الخطورة على العام وكل النهائيات |
| `severity` + `severity_review` | critical/high/medium/low + {classified_by, approved_by} | المصنّف ≠ المعتمِد، والمعتمِد ≠ صاحب القيد (تصنيف مستقل معتمد) |
| `allowlist` + `allowlist_approved_by` | قائمة نصوص + هوية | المعتمِد ≠ صاحب القيد، وشرط للنهائي/العام |
| `numerator`/`denominator` | عددان صحيحان صارمان | لا bool/float/str، وNaN/Infinity مرفوض في أي موضع |
| `prev_hash`/`hash` | SHA-256 سداسي صغير 64 | انظر حساب البصمة |

### رموز الأخطاء (أهمها)
`entry:not-a-dict`، `entry:nan-or-infinity`، `missing:<حقل>`،
`status:not-allowlisted`، `decision:value-not-allowlisted`،
`decision:text-missing`، `decision:identity-missing`،
`decision:date-invalid`، `decision:approved-required-for-public`،
`decision:approved-required-for-exclusion`،
`decision:approved-required-for-final`،
`decision:rejected-status-conflict`، `decision:by-is-owner`،
`inspection:value-not-allowlisted:<خانة>`،
`inspection:evidence-missing:<خانة>`،
`inspection:uninspected-not-pending`، `license:not-a-dict`،
`license:unknown-identifier`، `license:restricted-without-idea-only`،
`license:idea-only-needs-stated-text`، `g1:allowlist-approver-is-owner`،
`g1:allowlist-approver-required`، `g2:rollback-plan-too-thin`،
`g3:source-not-https-url`، `g3:counts-not-int`،
`g3:prev-hash-not-sha256`، `g3:audit-hash-mismatch`،
`severity:review-not-independent`، `severity:approver-is-owner`،
`g5:slice-names-duplicated`، `g5:reviewers-mismatch-passing-slices`،
`g5:failing-slice-blocks-final`، `g5:final-needs-<N>-passing-slices`،
`json:invalid:<نوع>` (يشمل NaN/Infinity ومفاتيح مكررة)،
`entry:too-deep`، `entry:too-large`، `entry:cyclic`،
`json:too-deep`، `json:too-large` (حدود عمق 64 وعقد 20,000 ونص
1,000,000 حرف؛ البوابة لا ترفع استثناءً أبدًا).

### حساب البصمة (hash)
`hash = SHA-256(UTF-8(JSON))` حيث JSON هو جسم القيد **دون** حقل `hash`،
بمفاتيح مرتبة (`sort_keys=True`)، و`ensure_ascii=False`، وفواصل مضغوطة
`(",", ":")`، و`allow_nan=False`. الناتج 64 حرفًا سداسيًا صغيرًا.
`prev_hash` بصمة القيد السابق، وأول قيد 64 صفرًا. التصحيح قيد جديد يشير
للسابق، لا تعديل صامت.

### مثال JSON كامل صالح (يمر البوابة public=True)
```json
{
  "id": "err-example-001",
  "error": "name-only screening put items out of scope",
  "severity": "high",
  "impact": "time and trust",
  "owner": "responsible-user-a",
  "severity_review": {
    "classified_by": "classifier-b",
    "approved_by": "approver-c"
  },
  "allowlist": [
    "local-draft:example"
  ],
  "allowlist_approved_by": "decision-maker-d",
  "rollback_plan": "delete local draft folder; nothing published",
  "source": "https://registry.npmjs.org/pi-delegation-policy",
  "license": {
    "id": "MIT",
    "stated": "stated in card: MIT"
  },
  "numerator": 80,
  "denominator": 1645,
  "reviewers": 11,
  "review_slices": [
    {
      "name": "slice-1",
      "result": "pass"
    },
    {
      "name": "slice-2",
      "result": "pass"
    },
    {
      "name": "slice-3",
      "result": "pass"
    },
    {
      "name": "slice-4",
      "result": "pass"
    },
    {
      "name": "slice-5",
      "result": "pass"
    },
    {
      "name": "slice-6",
      "result": "pass"
    },
    {
      "name": "slice-7",
      "result": "pass"
    },
    {
      "name": "slice-8",
      "result": "pass"
    },
    {
      "name": "slice-9",
      "result": "pass"
    },
    {
      "name": "slice-10",
      "result": "pass"
    },
    {
      "name": "slice-11",
      "result": "pass"
    }
  ],
  "status": "approved_public",
  "prev_hash": "0000000000000000000000000000000000000000000000000000000000000000",
  "decision": {
    "value": "approved",
    "text": "approved for public release",
    "by": "decision-maker-d",
    "date": "2026-12-21"
  },
  "inspection": {
    "content": {
      "status": "inspected",
      "evidence": "content evidence recorded"
    },
    "source": {
      "status": "inspected",
      "evidence": "source evidence recorded"
    },
    "license": {
      "status": "inspected",
      "evidence": "license evidence recorded"
    },
    "test": {
      "status": "inspected",
      "evidence": "test evidence recorded"
    }
  },
  "hash": "e8006a3fa4ad5d70975fa1773eb681e69c0d5a9d337da73419b8e749c02d3551"
}
```
عشرة ملفات بايثون اختيارية بمكتبة قياسية فقط في هذه الحزمة، لا شيء يشغّلها تلقائيًا. / Ten optional standard-library-only Python files in this package, nothing runs them automatically.
