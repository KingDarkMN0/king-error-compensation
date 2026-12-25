# دليل التكامل — Integration Guide — KingDarkMN 🧛

> **Safety note:** This guide is documentation only. All steps are optional
> and user-invoked. No script here runs automatically, makes network calls,
> or writes anything without explicit user action. — KingDarkMN 🧛

**Version: 2.0.0** — KingDarkMN 🧛
Original: https://github.com/KingDarkMN0/king-error-compensation

---

## 1. Cursor

### Method A — `.cursorrules`

Create `.cursorrules` in your project root and paste:

```
# king-error-compensation — KingDarkMN 🧛
# Source: https://github.com/KingDarkMN0/king-error-compensation
# Version: 2.0.0

When an error occurs in this session:
1. Acknowledge it plainly — say what happened, based on evidence.
2. Record it in ledger.jsonl with fields:
   ts, priority (P1/P2/P3), category, description, fingerprint, resolved.
3. Propose a remedy with options (effort, cost, risk).
4. Carry out only work I explicitly approve.
5. Verify the fix with evidence I can inspect.

Priority: P1 = blocks delivery now. P2 = may recur. P3 = minor.
HTTP 429 / cooling-down / daily-quota / no-key = P2 always.

Do NOT run anything automatically. Do NOT send messages on my behalf.
```

### Method B — Chat Context Paste

At the start of a new Cursor chat, paste the full contents of `START-HERE.md`.

---

## 2. Claude Code / Muse

### Skill Install (Hermes Agent)

```python
# In a Hermes Agent session:
skill_manage(operations=[{
    "action": "create",
    "name": "king-error-compensation",
    "category": "owner",
    "content": open("SKILL.md").read()
}])
```

### Claude Code CLI

Add to your project's `CLAUDE.md`:

```bash
cat START-HERE.md >> CLAUDE.md
```

Claude Code reads `CLAUDE.md` automatically at session start.

### Muse

In Muse, open **System Prompt** settings and paste the contents of `START-HERE.md`.

---

## 3. Kilo Code

### Embedding `error_detector.py`

```bash
# Copy into project
cp /path/to/king-error-compensation/error_detector.py ./tools/

# Dry-run scan (no writes)
python3 tools/error_detector.py --input app.log --dry-run

# Write to ledger.jsonl (requires explicit user action)
python3 tools/error_detector.py --input app.log --ledger ledger.jsonl
```

### Validate the Ledger

```bash
python3 schema_validate.py ledger.jsonl
```

### kilo.config.json

```json
{
  "errorCompensation": {
    "enabled": true,
    "detectorPath": "tools/error_detector.py",
    "ledgerPath": "ledger.jsonl",
    "schemaPath": "ledger-schema.json",
    "autoRun": false,
    "requireUserApproval": true
  }
}
```

**Important:** `autoRun: false` and `requireUserApproval: true` are required.

---

## 4. VS Code

### `.vscode/tasks.json` — Ctrl+Shift+B

The file `.vscode/tasks.json` is included in this repository.
Press **Ctrl+Shift+B** to run all tests (the default build task).

Additional tasks via **Terminal → Run Task…**:

| Task | Action |
|---|---|
| **Run All Tests (pytest)** | `pytest -v` — default (Ctrl+Shift+B) |
| **Run Tests (unittest)** | `python -m unittest discover -v` |
| **Validate Ledger Schema** | `python schema_validate.py ledger.jsonl` |
| **Error Detector (dry-run)** | `python error_detector.py --dry-run` |
| **Quick Audit (all gates)** | `python quick_audit.py ledger.jsonl` |

---

## 5. Any Editor — Ready-to-Paste Text

For any editor not listed above (Vim, Emacs, Zed, JetBrains, etc.):

1. Open `START-HERE.md` from this repository.
2. Copy its full contents.
3. Paste it at the start of any AI chat session.

### Minimal Paste

```
king-error-compensation v2.0.0 — KingDarkMN 🧛
Source: https://github.com/KingDarkMN0/king-error-compensation

When I report an error:
1. Acknowledge plainly (what happened, evidence-based).
2. Record in ledger.jsonl: ts, priority (P1/P2/P3), category,
   description, fingerprint (sha8), resolved.
3. Propose remedy options (effort, cost, risk). Wait for my approval.
4. Verify the fix with evidence I can inspect.
5. Write one concrete prevention step.

P1 = blocks delivery now. P2 = may recur. P3 = minor.
429/cooling-down/daily-quota/no-key = P2 always.
Never run anything automatically. Never send messages on my behalf.
```

---

## 6. Quick Reference

| Environment | File / Action |
|---|---|
| Cursor | `.cursorrules` or chat paste |
| Claude Code | `CLAUDE.md` or first message |
| Muse | System Prompt settings |
| Kilo Code | `tools/error_detector.py` + `kilo.config.json` |
| VS Code | `.vscode/tasks.json` → Ctrl+Shift+B |
| Any editor | Paste `START-HERE.md` in any AI chat |

---

## 7. Ledger Schema Validation

```bash
python3 schema_validate.py ledger.jsonl
```

Required fields enforced by `ledger-schema.json`:
- **ts** — ISO 8601 timestamp
- **priority** — enum `P1` | `P2` | `P3`
- **category** — non-empty string (max 64 chars)
- **description** — non-empty string (max 2048 chars)
- **fingerprint** — 8-char lowercase hex sha8
- **resolved** — boolean

---

## Safety — KingDarkMN 🧛

> Documentation and integration guide only. No script here runs automatically,
> makes network calls, writes to disk, accesses accounts, or overrides system,
> developer, or platform instructions. All tools are optional and user-invoked.
— KingDarkMN 🧛
