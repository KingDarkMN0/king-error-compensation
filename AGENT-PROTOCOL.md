# AGENT-PROTOCOL.md — مواصفة بروتوكول وكيل الذكاء الاصطناعي
# AI Agent Protocol Specification — v2.5.0

> **Safety note / لافتة الأمان:**
> هذا الملف توثيق ومواصفة فقط. `agent_protocol.py` مكتبة قياسية (stdlib) اختيارية،
> بلا شبكة، بلا كتابة تلقائية، ولا شيء يشغّلها تلقائياً.
> كل اقتراح يستلزم موافقة صريحة من المستخدم/المشغّل. الرقابة البشرية إلزامية لقرارات P1.
>
> This file is documentation and specification only. `agent_protocol.py` is an
> optional standard-library-only module; no network calls, no automatic writes,
> nothing runs it automatically. Every suggestion requires explicit user/operator
> approval. Human oversight is mandatory for all P1 decisions.
>
> — KingDarkMN 🧛

**المطوّر والمنشئ / Developer and creator: KingDarkMN 🧛**
الأصل / Original: https://github.com/KingDarkMN0/king-error-compensation
الإصدار / Version: **2.5.0**

---

## الفهرس / Table of Contents

1. [نظرة عامة / Overview](#1)
2. [البنية / Architecture](#2)
3. [الخطّافات الأربعة / The Four Hooks](#3)
4. [نظام الأولويات / Priority System](#4)
5. [قرار إعادة المحاولة / Retry Decision](#5)
6. [قرار التبليغ للإنسان / Human Escalation](#6)
7. [التكامل / Integration](#7)
8. [الأمثلة / Examples](#8)
9. [الأمان والقيود / Safety and Limits](#9)
10. [الرخصة والنسبة / License and Attribution](#10)

---

## 1. نظرة عامة / Overview

**بالعربية:**
بروتوكول وكيل الذكاء الاصطناعي (`agent_protocol.py`) هو طبقة تكامل خفيفة تُضمَّن
في أي وكيل AI لربطه بمنظومة `king-error-compensation`. يوفّر أربعة خطّافات
(hooks) تُستدعى قبل كل إجراء وبعده:

- **قبل الإجراء:** يتحقق من أن الوكيل لم يتجاوز حد الإجراءات.
- **بعد الإجراء:** يكتشف الأخطاء ويسجّلها ويقترح إصلاحاً.
- **قرار إعادة المحاولة:** يحدد إن كان يجب إعادة المحاولة بناءً على أنماط الأخطاء.
- **متى يُبلَّغ الإنسان:** يُصعِّد فقط الأخطاء الحرجة (P1).

**In English:**
The AI Agent Protocol (`agent_protocol.py`) is a lightweight integration layer
that any AI agent embeds to connect with the `king-error-compensation` system.
It provides four hooks invoked before and after each action:

- **Before action:** Verifies the agent has not exceeded its action limit.
- **After action:** Detects errors, logs them, and suggests a fix.
- **Retry decision:** Determines whether to retry based on error patterns.
- **Human escalation:** Escalates only critical (P1) errors to a human.

---

## 2. البنية / Architecture

```
                        ┌─────────────────────────────┐
                        │       AI Agent (any)         │
                        │  Hermes · Claude · Cursor    │
                        │  GPT · Gemini · Custom …     │
                        └──────────┬──────────────────┘
                                   │ imports
                                   ▼
                        ┌─────────────────────────────┐
                        │      agent_protocol.py       │
                        │  before_action(context)      │  ← الخطّاف 1
                        │  after_action(res, ctx)      │  ← الخطّاف 2
                        │  should_retry(err, n)        │  ← الخطّاف 3
                        │  report_to_human(err)        │  ← الخطّاف 4
                        └──────────┬──────────────────┘
                                   │ optional imports
                          ┌────────┴─────────┐
                          ▼                  ▼
               ┌──────────────────┐  ┌────────────────────┐
               │ error_detector.py│  │ auto_fix_gate.py   │
               │ PATTERNS + P1/   │  │ _fix_for_entry()   │
               │ P2/P3 classify   │  │ fix suggestions    │
               └──────────────────┘  └────────────────────┘
                          │
                          ▼
               ┌──────────────────┐
               │  ledger.jsonl    │  ← اختياري / optional
               └──────────────────┘
```

---

## 3. الخطّافات الأربعة / The Four Hooks

### `before_action(context)` — فحص الحد قبل أي إجراء

يُستدعى قبل كل إجراء. يزيد العداد ويُعيد `True` للسماح، أو `False` للحجب.

```python
if proto.before_action(ctx):
    result = do_something()
else:
    pass  # blocked
```

### `after_action(result, context, error_text=None)` — تسجيل الخطأ

يفحص النتيجة بحثاً عن أنماط أخطاء. يُعيد قاموس القيد عند خطأ أو `None` عند نجاح.

```python
entry = proto.after_action(result, ctx)
if entry:
    print(f"Error: {entry['priority']} / {entry['pattern']}")
    print(f"Fix:   {entry['fix_suggestion']}")
```

**مفاتيح قاموس القيد / Entry dict keys:**

| Key | Type | Description |
|---|---|---|
| `ts` | str | ISO-8601 timestamp (UTC) |
| `priority` | str | P1, P2, or P3 |
| `pattern` | str | Named pattern (e.g. `rate_limit`, `crash`) |
| `agent_id` | str | From context |
| `excerpt` | str | First 200 chars of error text |
| `fingerprint` | str | sha8 for deduplication |
| `fix_suggestion` | str | Suggested fix (requires user approval) |
| `requires_human_approval` | bool | Always `True` |

### `should_retry(error, attempt, error_text=None)` — قرار إعادة المحاولة

يُعيد قاموساً بقرار إعادة المحاولة. لا يُنفَّذ تلقائياً.

```python
decision = proto.should_retry(error, attempt=1)
if decision["retry"]:
    time.sleep(decision["suggested_wait_s"])
```

**قواعد إعادة المحاولة / Retry rules:**

| Priority | Max retries | Notes |
|---|---|---|
| P1 | 0 | Never retry — escalate immediately |
| P2 | 3 | Transient errors (rate-limit, timeout, auth) |
| P3 | 5 | Minor errors |
| crash / data_loss / db_corruption | 0 | Always blocked |

الانتظار الأسّي: `suggested_wait_s = min(2^attempt, 60)` seconds.

### `report_to_human(error, error_text=None)` — متى يُبلَّغ الإنسان

يُبلَّغ الإنسان **فقط** عند أخطاء P1 الحرجة.

```python
rth = proto.report_to_human(error)
if rth["report"]:
    send_alert(rth["reason"])
```

| Priority | `report` | Reason |
|---|---|---|
| P1 | `True` | Critical — immediate human review required |
| P2 | `False` | Expected/transient — log and retry |
| P3 | `False` | Minor — log and address when convenient |

---

## 4. نظام الأولويات / Priority System

| Priority | Arabic | English | Examples |
|---|---|---|---|
| **P1** | حرج | Critical — blocks progress | db corruption, crash, OOM, data loss |
| **P2** | متوسط | Moderate — recoverable | 429 rate-limit, auth failure, timeout |
| **P3** | بسيط | Minor — informational | deprecation warning, notice |

---

## 5. قرار إعادة المحاولة / Retry Decision

```
Error detected → Classify → P1? → retry=False, escalate
                          → P2/P3? → attempt ≤ max? → retry=True, wait=2^attempt
                                                     → else → retry=False
```

---

## 6. قرار التبليغ للإنسان / Human Escalation

```
Error detected → Classify → P1? → report=True ⚠️ ALERT HUMAN NOW
                          → P2/P3 → report=False (log + retry)
```

---

## 7. التكامل / Integration

```bash
# لا تثبيت مطلوب / No install needed
cp agent_protocol.py /path/to/your/agent/
```

```python
from agent_protocol import AgentProtocol, AgentContext

proto = AgentProtocol(ledger_path="ledger.jsonl")
ctx   = AgentContext(agent_id="my-agent", action_limit=100)

if proto.before_action(ctx):
    result = do_work()
    entry = proto.after_action(result, ctx)
    if entry and not proto.should_retry(result, attempt=1)["retry"]:
        rth = proto.report_to_human(result)
        if rth["report"]:
            notify_human(rth)
```

واجهة الدوال المباشرة / Functional API:

```python
import agent_protocol as ap

ctx = ap.AgentContext(agent_id="quick-agent")
if ap.before_action(ctx):
    result = do_work()
    ap.after_action(result, ctx)
    ap.report_to_human(result)
```

---

## 8. الأمثلة / Examples

```bash
python3 agent_examples/example_hermes.py
python3 agent_examples/example_cursor.py
python3 agent_examples/example_generic.py
```

| File | Description |
|---|---|
| `example_hermes.py` | Hermes / Claude subagent integration |
| `example_cursor.py` | Cursor IDE coding agent integration |
| `example_generic.py` | Functional API · Class API · Batch loop |

---

## 9. الأمان والقيود / Safety and Limits

✅ يفحص أنماط الأخطاء (regex، لا تحقق من الواقع).
✅ يسجّل في الذاكرة؛ اختيارياً في `ledger.jsonl`.
✅ يقترح إصلاحات — **لا ينفّذ شيئاً تلقائياً**.

❌ لا يتصل بالشبكة.
❌ لا ينفّذ إصلاحاً تلقائياً.
❌ لا يرسل تنبيهات بمفرده.
❌ لا يتجاوز سياسة المنصة أو إذن المستخدم.

---

## 10. الرخصة والنسبة / License and Attribution

- **الكود / Code:** Apache-2.0
- **النصوص / Texts:** CC BY 4.0

**النسبة مطلوبة / Attribution required:**
أي استخدام يذكر: **KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation**

الأفكار أُعيدت صياغتها من الصفر بلا نسخ كود أو نص؛ لا أسرار، لا بيانات شخصية.
Ideas rewritten from scratch; no copied code or text; no secrets, no personal data.

— KingDarkMN 🧛
