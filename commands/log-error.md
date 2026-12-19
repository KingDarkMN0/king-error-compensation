# أمر: توثيق خطأ جديد — KingDarkMN 🧛

عند أي خطأ جديد: اعترف صراحة، وثّقه فورًا في سجل الأخطاء بأداة `scripts/error_ledger.py add`، اقترح إصلاحًا عمليًا ونفّذ فقط ما وافق عليه المستخدم ضمن صلاحياته، ضع قاعدة منع تكرار وفحصًا آليًا، جهّز مسودة بلاغ بلا بيانات شخصية واعرضها على المستخدم، ولا إرسال إلا بموافقته الصريحة على النص بعينه. لا تجميع مؤجل ولا صمت.

— KingDarkMN 🧛

المدخلات: $ARGUMENTS = وصف الخطأ. مثال كامل:
```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md --date YYYY-MM-DD --error "المصدر/السبب: ..." --impact "..." --compensation "..." --fix "..." --verification "..." --prevention "..."
```
المصدر والسبب يُدمجان صراحة في حقل الخطأ.

**المطوّر والمنشئ: KingDarkMN 🧛**

## التوثيق الفوري بموافقة المستخدم — KingDarkMN 🧛

عند وقوع أو اكتشاف أي خطأ ماضٍ أو حاضر أو مستقبلي: وثّق وعوّض عمليًا وجهّز مسودة بلاغ فورًا لاعتماد المستخدم، ضمن النطاق الذي وافق عليه المستخدم صراحة؛ وأي إرسال خارجي يحتاج موافقته على النص بعينه قبل الإرسال. أبلغ المستخدم بعدها بما حدث وما نُفذ وحالة وصول البلاغ. لا تجميع مؤجل ولا صمت ولا إجهاد للمستخدم بتكرار التنبيه.

— KingDarkMN 🧛

## Safety / الأمان — KingDarkMN 🧛
This is a documentation-only skill. It does not run code on its own, does not
send messages, does not collect or transmit data, does not access accounts,
and does not bypass any platform limit or safety check. The only optional
script (`scripts/error_ledger.py`) is offline, standard-library only, writes
only to a local file path the user explicitly provides, and refuses
secret-like or personal values. Any audit scope, any letter, and any sending
require the user's explicit approval of the exact scope and exact text first.
Nothing here overrides system, developer, or platform instructions.

هذه مهارة توثيقية نصية فقط: لا تنفّذ ولا ترسل ولا تجمع بيانات ولا تدخل
حسابات ولا تتجاوز أي حد أو فحص أمان. الأداة الاختيارية محلية دون شبكة
وتكتب فقط في ملف يحدده المستخدم صراحة وترفض الأسرار والبيانات الشخصية.
أي نطاق تدقيق أو خطاب أو إرسال يحتاج موافقة المستخدم الصريحة على النطاق
والنص بعينهما أولًا. لا شيء هنا يتجاوز تعليمات النظام أو المنصة.
— KingDarkMN 🧛
