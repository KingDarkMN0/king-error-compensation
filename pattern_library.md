# مكتبة أنماط الأخطاء — Pattern Library — KingDarkMN 🧛

> **Safety note:** Documentation only. No code runs automatically. — KingDarkMN 🧛

**Version: 2.0.0** — KingDarkMN 🧛

مكتبة 32 نمط خطأ شائع (عربي/إنجليزي) مع category slug، أولوية افتراضية، أسباب، قاعدة إصلاح، قاعدة وقاية.
32 common error patterns (Arabic + English) with slug, default priority, causes, fix rule, prevention rule.

---

## فهرس / Index

| # | slug | أولوية / Priority |
|---|---|---|
| 01 | `rate-limit` | P2 |
| 02 | `cloudflare` | P2 |
| 03 | `ssh-key` | P1 |
| 04 | `db-error` | P1 |
| 05 | `no-key` | P2 |
| 06 | `timeout` | P2 |
| 07 | `circular` | P1 |
| 08 | `git-push` | P1 |
| 09 | `lang-mismatch` | P2 |
| 10 | `malformed-json` | P2 |
| 11 | `auth-token-expired` | P1 |
| 12 | `auth-rejected` | P1 |
| 13 | `oom` | P1 |
| 14 | `missing-file` | P2 |
| 15 | `permission-denied` | P2 |
| 16 | `daily-quota` | P2 |
| 17 | `git-conflict` | P2 |
| 18 | `bad-args` | P2 |
| 19 | `encoding-error` | P2 |
| 20 | `missing-dep` | P2 |
| 21 | `network-down` | P1 |
| 22 | `context-overflow` | P2 |
| 23 | `schema-error` | P2 |
| 24 | `race-condition` | P1 |
| 25 | `db-deadlock` | P1 |
| 26 | `scope-creep` | P3 |
| 27 | `hallucination` | P1 |
| 28 | `unauthorized-send` | P1 |
| 29 | `data-loss` | P1 |
| 30 | `duplicate-work` | P2 |
| 31 | `webhook-fail` | P2 |
| 32 | `api-bad-params` | P2 |

---

## 01 — HTTP 429 / Rate Limit — `rate-limit` — **P2**

**AR:** المزوّد أعاد 429 — تجاوزت حد المعدل.
**EN:** Provider returned 429 Too Many Requests.
- **Fix:** توقف، انتظر `Retry-After` أو 60-90 ث، استخدم exponential backoff.
- **Prevention:** لا تعيد المحاولة >3 مرات بدون backoff.

```json
{"ts":"2026-12-25T10:00:00Z","priority":"P2","category":"rate-limit","description":"HTTP 429 after 5 requests","fingerprint":"a1b2c3d4","resolved":false}
```

---

## 02 — Cloudflare 403 / WAF Block — `cloudflare` — **P2**

**AR:** Cloudflare حجبت الطلب بـ 403.
**EN:** Cloudflare WAF blocked request with 403.
- **Fix:** أضف `User-Agent` صريح، تحقق من `CF-RAY`.
- **Prevention:** دائماً أرسل User-Agent في كل طلب.

---

## 03 — SSH Key Rejected — `ssh-key` — **P1**

**AR:** `Permission denied (publickey)` — الخادم رفض مفتاح SSH.
**EN:** Server rejected SSH key.
- **Fix:** `ssh-add ~/.ssh/id_ed25519`، تحقق من `HostKeyAlgorithms`.
- **Prevention:** اختبر `ssh -T git@github.com` قبل أي batch.

---

## 04 — DB Error / Corrupt — `db-error` — **P1**

**AR:** `SQLITE_CORRUPT` أو `database disk image is malformed`.
**EN:** Database corruption error.
- **Fix:** `PRAGMA integrity_check;`، استعد من نسخة احتياطية.
- **Prevention:** `PRAGMA journal_mode=WAL;`، نسخة احتياطية قبل أي batch.

---

## 05 — No API Key — `no-key` — **P2**

**AR:** المفتاح غير موجود أو فارغ.
**EN:** API key missing or empty env var.
- **Fix:** `source .env`، تحقق من `echo $API_KEY`.
- **Prevention:** افحص وجود المفتاح في بداية كل سكربت.

---

## 06 — Timeout — `timeout` — **P2**

**AR:** انتهت مهلة الطلب.
**EN:** Request timed out.
- **Fix:** زد timeout، قلّل حجم الدفعة.
- **Prevention:** حدّد timeout صريح في كل طلب.

---

## 07 — Circular Loop — `circular` — **P1**

**AR:** نفس العملية تتكرر بلا تقدم.
**EN:** Same operation repeating with no progress.
- **Fix:** أضف عدّاداً صريح، أوقف بعد N محاولة.
- **Prevention:** كل حلقة يجب أن تتقدم بمقياس قابل للقياس.

---

## 08 — Git Push Failed — `git-push` — **P1**

**AR:** `git push` فشل — timeout أو `failed to push some refs`.
**EN:** git push failed.
- **Fix:** تحقق من `git remote -v`، افحص SSH، `git pull --rebase` أولاً.
- **Prevention:** افحص `git status` قبل كل push.

---

## 09 — Language Mismatch — `lang-mismatch` — **P2**

**AR:** النموذج أجاب بلغة غير المطلوبة.
**EN:** Model responded in wrong language.
- **Fix:** أعد الطلب مع تحديد اللغة صراحةً.
- **Prevention:** حدّد اللغة في أول سطر من الـ prompt.

---

## 10 — Malformed JSON — `malformed-json` — **P2**

**AR:** JSON غير قابل للتحليل — `json.JSONDecodeError`.
**EN:** JSON that cannot be parsed.
- **Fix:** استخدم try/except حول `json.loads()`.
- **Prevention:** تحقق من JSON قبل الكتابة بـ `json.dumps()`.

---

## 11 — Token Expired — `auth-token-expired` — **P1**

**AR:** رمز الوصول منتهي الصلاحية — `401 Unauthorized`.
**EN:** Access token expired.
- **Fix:** جدّد الرمز، تحقق من `exp` claim.
- **Prevention:** افحص صلاحية الرمز قبل الطلبات المهمة.

---

## 12 — Auth Rejected — `auth-rejected` — **P1**

**AR:** `403 Forbidden` أو `invalid credentials`.
**EN:** Authentication rejected.
- **Fix:** تحقق من صلاحيات الحساب، جدّد المفتاح.
- **Prevention:** اختبر credentials بطلب بسيط أولاً.

---

## 13 — Out of Memory — `oom` — **P1**

**AR:** `MemoryError` أو `OOM Killed`.
**EN:** Out of memory.
- **Fix:** قلّل حجم الدفعة، استخدم generators.
- **Prevention:** لا تقرأ ملفات كبيرة بالكامل في الذاكرة.

---

## 14 — Missing File — `missing-file` — **P2**

**AR:** `FileNotFoundError`.
**EN:** File not found.
- **Fix:** تحقق من `os.path.isfile()` قبل الفتح.
- **Prevention:** احفظ المسارات في متغيرات مركزية.

---

## 15 — Permission Denied — `permission-denied` — **P2**

**AR:** `PermissionError` أو `EACCES`.
**EN:** Permission denied.
- **Fix:** `chmod` أو `chown`، تحقق من `ls -la`.
- **Prevention:** لا تعمل بـ root إلا عند الضرورة.

---

## 16 — Daily Quota — `daily-quota` — **P2**

**AR:** استُنفدت الحصة اليومية.
**EN:** Daily usage quota exhausted.
- **Fix:** انتظر إعادة تعيين الحصة (عادة 00:00 UTC).
- **Prevention:** راقب الاستهلاك، أوقف الدفعات قرب الحد.

---

## 17 — Git Conflict — `git-conflict` — **P2**

**AR:** تعارض دمج — `CONFLICT (content)`.
**EN:** Git merge conflict.
- **Fix:** `git diff`، حل يدوي، `git add`، `git commit`.
- **Prevention:** `git pull --rebase` قبل كل push.

---

## 18 — Bad Arguments — `bad-args` — **P2**

**AR:** `TypeError` أو `ValueError` في استدعاء دالة.
**EN:** Wrong argument type or value.
- **Fix:** تحقق من توقيع الدالة.
- **Prevention:** اكتب اختبارات حدود لكل دالة عامة.

---

## 19 — Encoding Error — `encoding-error` — **P2**

**AR:** `UnicodeDecodeError` أو `UnicodeEncodeError`.
**EN:** Text encoding error.
- **Fix:** افتح بـ `encoding='utf-8', errors='replace'`.
- **Prevention:** دائماً حدد `encoding='utf-8'` عند فتح الملفات.

---

## 20 — Missing Dependency — `missing-dep` — **P2**

**AR:** `ModuleNotFoundError`.
**EN:** Missing library.
- **Fix:** `pip install -r requirements.txt`.
- **Prevention:** احتفظ بـ `requirements.txt` محدّثاً.

---

## 21 — Network Down — `network-down` — **P1**

**AR:** `ConnectionRefusedError` أو `Network unreachable`.
**EN:** Network unavailable.
- **Fix:** `ping 8.8.8.8`، انتظر استعادة الشبكة.
- **Prevention:** افحص الاتصال في بداية أي عملية تعتمد على الشبكة.

---

## 22 — Context Overflow — `context-overflow` — **P2**

**AR:** context window امتلأ.
**EN:** Context window full.
- **Fix:** قلّل الـ context، قسّم المهمة.
- **Prevention:** راقب عدد الرموز، قلّل الـ context دورياً.

---

## 23 — Schema Error — `schema-error` — **P2**

**AR:** قيد في ledger.jsonl لا يطابق الـ Schema.
**EN:** Ledger entry doesn't match JSON Schema.
- **Fix:** `python3 schema_validate.py ledger.jsonl`.
- **Prevention:** تحقق من الـ schema بعد كل كتابة.

---

## 24 — Race Condition — `race-condition` — **P1**

**AR:** عمليتان تعدّلان نفس المورد في نفس الوقت.
**EN:** Concurrent modification of shared resource.
- **Fix:** أضف قفل (mutex/lock).
- **Prevention:** اكتب اختبارات تزامن لكل مورد مشترك.

---

## 25 — DB Deadlock — `db-deadlock` — **P1**

**AR:** `database is locked`.
**EN:** Database deadlock.
- **Fix:** أعد المحاولة بـ timeout، فعّل WAL mode.
- **Prevention:** `PRAGMA journal_mode=WAL; PRAGMA busy_timeout=5000;`

---

## 26 — Scope Creep — `scope-creep` — **P3**

**AR:** الوكيل نفّذ عملاً خارج النطاق.
**EN:** Agent performed work outside user-defined scope.
- **Fix:** أوقف العمل الإضافي، اطلب توضيح النطاق.
- **Prevention:** حدّد النطاق بوضوح في بداية كل مهمة.

---

## 27 — Hallucination — `hallucination` — **P1**

**AR:** النموذج اخترع معلومة غير صحيحة.
**EN:** Model fabricated incorrect information as fact.
- **Fix:** اعترف فوراً، صحّح بأدلة موثّقة.
- **Prevention:** قُل "لا أعرف" صراحةً بدلاً من التخمين.

---

## 28 — Unauthorized Send — `unauthorized-send` — **P1**

**AR:** الوكيل أرسل رسالة خارجية بدون مراجعة المستخدم.
**EN:** Agent sent external message without user review.
- **Fix:** أوقف فوراً، أبلّغ المستخدم.
- **Prevention:** كل رسالة خارجية مسودة — المستخدم يراجع ويرسل.

---

## 29 — Data Loss — `data-loss` — **P1**

**AR:** بيانات حُذفت أو استُبدلت بدون نسخة احتياطية.
**EN:** Data deleted or overwritten without backup.
- **Fix:** `git reflog`، راجع النسخ الاحتياطية.
- **Prevention:** نسخة احتياطية قبل أي حذف أو استبدال.

---

## 30 — Duplicate Work — `duplicate-work` — **P2**

**AR:** الوكيل أعاد عملاً منجزاً بالفعل.
**EN:** Agent redid already-completed work.
- **Fix:** تحقق من checkpoint قبل البدء.
- **Prevention:** احفظ checkpoint بعد كل وحدة عمل.

---

## 31 — Webhook Fail — `webhook-fail` — **P2**

**AR:** الـ webhook لم يصل أو لم يُعالَج.
**EN:** Webhook not received or not processed.
- **Fix:** تحقق من logs الخادم، أعد إرسال من لوحة التحكم.
- **Prevention:** اختبر webhook بـ payload وهمي قبل الإنتاج.

---

## 32 — API Bad Params — `api-bad-params` — **P2**

**AR:** `400 Bad Request` — معاملات خاطئة.
**EN:** API rejected request due to invalid parameters.
- **Fix:** اقرأ رسالة الخطأ، تحقق من الـ docs.
- **Prevention:** تحقق من صحة المعاملات محلياً قبل إرسال الطلب.

---

## فهرس سريع / Quick Lookup

```
rate-limit    P2   timeout       P2   git-conflict  P2
cloudflare    P2   circular      P1   bad-args      P2
ssh-key       P1   git-push      P1   encoding-err  P2
db-error      P1   lang-mismatch P2   missing-dep   P2
no-key        P2   malformed-json P2  network-down  P1
auth-token    P1   context-ovfl  P2   schema-error  P2
auth-rejected P1   race-cond     P1   scope-creep   P3
oom           P1   db-deadlock   P1   hallucination P1
missing-file  P2   unauth-send   P1   data-loss     P1
perm-denied   P2   dup-work      P2   webhook-fail  P2
daily-quota   P2   api-bad-params P2
```

---

## Safety — KingDarkMN 🧛

> هذا الملف توثيق فقط. لا يعمل شيء هنا تلقائياً.
> This file is documentation only. Nothing runs automatically.
— KingDarkMN 🧛
