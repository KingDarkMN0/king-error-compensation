"""agent_protocol.py — AI Agent Protocol for king-error-compensation (v2.5.0).

بروتوكول وكيل الذكاء الاصطناعي — يُضمّن في أي وكيل AI ليتكامل مع منظومة
king-error-compensation (error_detector.py + auto_fix_gate.py).

Original stdlib-only implementation, no network, no writes outside the sibling
ledger.jsonl; ideas in original wording, no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or runs
it automatically.

IMPORTANT — decision aid, not autonomous actor (أداة مساعدة لا مُتصرِّف مستقل):
This module provides decision-support hooks for AI agents. It NEVER takes action
on its own: every suggestion requires explicit user/operator approval.
Human oversight is mandatory for all P1 decisions and retry authorisation.
No network calls; no data leaves the local machine.

Four public hooks for any AI agent:

    before_action(context)         → Check limits before any action.
    after_action(result, context)  → Log error entry if action failed.
    should_retry(error, attempt)   → Decide whether to retry based on patterns.
    report_to_human(error)         → Decide when to escalate to human (P1 only).

Integration:
    Uses error_detector.PATTERNS for pattern matching.
    Uses auto_fix_gate._fix_for_entry for fix suggestions.
    Both modules stay optional imports (graceful fallback if absent).

Usage:
    from agent_protocol import AgentProtocol
    proto = AgentProtocol()
    if proto.before_action(ctx):
        result = do_something(ctx)
        proto.after_action(result, ctx)

— KingDarkMN 🧛
"""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import re
import sys
from typing import Any

# ---------------------------------------------------------------------------
# Safety banner (بوابة الأمان)
# ---------------------------------------------------------------------------
SAFETY_BANNER = (
    "Safety note: stdlib-only, no network, no autonomous action; "
    "every suggestion requires explicit user/operator approval. "
    "Human oversight is mandatory for all P1 decisions. "
    "— KingDarkMN \U0001f9db"
)

ATTRIBUTION = (
    "KingDarkMN \U0001f9db — "
    "https://github.com/KingDarkMN0/king-error-compensation"
)
VERSION = "2.5.0"

# ---------------------------------------------------------------------------
# Optional integration with sibling modules
# ---------------------------------------------------------------------------
try:
    from error_detector import _classify_line  # type: ignore
    _HAS_DETECTOR = True
except ImportError:
    _HAS_DETECTOR = False

try:
    from auto_fix_gate import _fix_for_entry as _afg_fix  # type: ignore
    _HAS_FIX_GATE = True
except ImportError:
    _HAS_FIX_GATE = False

# ---------------------------------------------------------------------------
# Priority / pattern constants
# ---------------------------------------------------------------------------

#: Patterns considered "expected" (transient, not P1). These never trigger
#: report_to_human() — they are P2 by design.
_EXPECTED_PATTERNS = frozenset({
    "rate_limit", "timeout", "warning", "deprecation", "minor_note",
})

#: Maximum retry attempts allowed per error pattern (by priority).
_MAX_RETRIES: dict[str, int] = {
    "P1": 0,   # Never retry P1 — escalate to human immediately.
    "P2": 3,   # Transient errors: up to 3 retries.
    "P3": 5,   # Minor: up to 5 retries.
}

#: Minimum seconds to wait between retries (exponential back-off base).
_RETRY_BACKOFF_BASE_S: int = 2

#: Absolute action limit per context window (guard against infinite loops).
_DEFAULT_ACTION_LIMIT: int = 100

# ---------------------------------------------------------------------------
# Inline fallback patterns (used when error_detector is unavailable)
# ---------------------------------------------------------------------------
_FALLBACK_PATTERNS = [
    ("P1", "db_corruption",
     re.compile(r"(?i)(database\s+corrupt|db\s+corrupt|PRAGMA.*FAIL|disk\s+I/O\s+error|sqlite.*malformed)")),
    ("P1", "crash",
     re.compile(r"(?i)(segfault|segmentation\s+fault|core\s+dump|SIGKILL|SIGSEGV|OOM\s+killer|out.of.memory.kill)")),
    ("P1", "unhandled_exception",
     re.compile(r"(?i)(Traceback\s*\(most\s+recent\s+call\s+last\)|unhandled\s+exception|FATAL\s+EXCEPTION|RuntimeError)")),
    ("P1", "data_loss",
     re.compile(r"(?i)(data\s+loss|data\s+lost|records?\s+lost|irreversible\s+loss|dropped\s+table)")),
    ("P2", "rate_limit",
     re.compile(r"(?i)(429|rate.?limit|too\s+many\s+requests|quota\s+exceeded|daily.quota|cool.?down|retry.after|backoff)")),
    ("P2", "auth_error",
     re.compile(r"(?i)(401|403|authentication\s+failed|invalid.*(key|token)|access\s+denied|no.?key)")),
    ("P2", "timeout",
     re.compile(r"(?i)(timed?\s+out|deadline\s+exceeded|ETIMEOUT|connect\s+timeout)")),
    ("P3", "warning",
     re.compile(r"(?i)\b(warning|warn)\b")),
    ("P3", "deprecation",
     re.compile(r"(?i)(deprecated|DeprecatedWarning|FutureWarning)")),
    ("P3", "minor_note",
     re.compile(r"(?i)(\bNOTICE\b|\bINFO\b.*\berror\b)")),
]

_INLINE_FIX_MAP = {
    "rate_limit": "wait and retry with exponential back-off; check daily quota",
    "auth_error": "verify provider credentials / API key; re-authenticate",
    "timeout": "increase timeout or implement exponential back-off",
    "crash": "collect stack trace; check OOM score; restart under a supervisor",
    "unhandled_exception": "add try/except at outermost call site; log traceback",
    "data_loss": "halt all writes; restore from last known-good backup",
    "db_corruption": "run PRAGMA integrity_check; backup before repair",
    "ssh_key_error": "run ssh-keygen -R <host>; confirm new key with admin",
    "warning": "review warning; address root cause before suppressing",
    "deprecation": "migrate to replacement API before deprecation deadline",
    "minor_note": "document for future action",
    "action_limit_reached": "review agent loop logic; increase limit if justified",
}


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _sha8(text: str) -> str:
    """First 8 hex chars of SHA-256 over *text* (UTF-8)."""
    return hashlib.sha256(
        text.encode("utf-8", errors="replace")
    ).hexdigest()[:8]


def _now_iso() -> str:
    return datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z"


def _classify(text: str):
    """Return (priority, pattern_name) for *text*, or None."""
    if _HAS_DETECTOR:
        return _classify_line(text)  # type: ignore[return-value]
    for priority, name, regex in _FALLBACK_PATTERNS:
        if regex.search(text):
            return priority, name
    return None


def _fix_suggestion(entry: dict) -> str:
    """Return a fix suggestion string for *entry*."""
    if _HAS_FIX_GATE:
        return _afg_fix(entry)  # type: ignore[return-value]
    pattern = entry.get("pattern", "")
    return _INLINE_FIX_MAP.get(pattern, "review error; escalate to P1 if unresolved")


def _extract_error_text(obj: Any) -> str:
    """Extract a string representation from various error/result types."""
    if obj is None:
        return ""
    if isinstance(obj, str):
        return obj
    if isinstance(obj, BaseException):
        return f"{type(obj).__name__}: {obj}"
    if isinstance(obj, dict):
        for key in ("error", "message", "detail", "excerpt", "text", "stderr"):
            val = obj.get(key)
            if val and isinstance(val, str):
                return val
        return json.dumps(obj, ensure_ascii=False)[:500]
    return str(obj)


# ---------------------------------------------------------------------------
# AgentContext — lightweight state carrier
# ---------------------------------------------------------------------------

class AgentContext:
    """Mutable context object passed between protocol hooks.

    سياق وكيل قابل للتعديل يُمرَّر بين خطّافات البروتوكول.
    """

    def __init__(
        self,
        agent_id: str = "agent",
        session_id: str | None = None,
        action_limit: int = _DEFAULT_ACTION_LIMIT,
        metadata: dict | None = None,
    ) -> None:
        self.agent_id = agent_id
        self.session_id = session_id or _sha8(agent_id + _now_iso())
        self.action_count: int = 0
        self.action_limit: int = action_limit
        self.metadata: dict = metadata or {}

    def __repr__(self) -> str:
        return (
            f"AgentContext(agent_id={self.agent_id!r}, "
            f"session_id={self.session_id!r}, "
            f"action_count={self.action_count}, "
            f"action_limit={self.action_limit})"
        )


# ---------------------------------------------------------------------------
# AgentProtocol — the four public hooks
# ---------------------------------------------------------------------------

class AgentProtocol:
    """بروتوكول وكيل الذكاء الاصطناعي — AI Agent Protocol hooks.

    Instantiate once per agent; reuse across actions in the same session.
    """

    def __init__(
        self,
        ledger_path: str | None = None,
        dry_run: bool = False,
        verbose: bool = False,
    ) -> None:
        self.ledger_path = ledger_path
        self.dry_run = dry_run
        self._in_memory_entries: list[dict] = []
        self._seen_fingerprints: set[str] = set()

        if ledger_path and os.path.isfile(ledger_path):
            self._load_seen(ledger_path)

        if verbose:
            print(SAFETY_BANNER)

    # ------------------------------------------------------------------
    # Hook 1 — before_action
    # ------------------------------------------------------------------

    def before_action(self, context: AgentContext) -> bool:
        """فحص الحد قبل أي إجراء — Check limits before any action.

        Returns True (proceed) or False (blocked — limit reached).
        """
        if context.action_count >= context.action_limit:
            self._record_entry({
                "ts": _now_iso(),
                "priority": "P2",
                "pattern": "action_limit_reached",
                "agent_id": context.agent_id,
                "session_id": context.session_id,
                "action_count": context.action_count,
                "action_limit": context.action_limit,
                "excerpt": (
                    f"Agent {context.agent_id!r} reached action limit "
                    f"({context.action_count}/{context.action_limit})"
                ),
                "resolved": False,
                "version": VERSION,
                "attribution": ATTRIBUTION,
            })
            return False

        context.action_count += 1
        return True

    # ------------------------------------------------------------------
    # Hook 2 — after_action
    # ------------------------------------------------------------------

    def after_action(
        self,
        result: Any,
        context: AgentContext,
        error_text: str | None = None,
    ) -> dict | None:
        """تسجيل الخطأ بعد الإجراء إن وُجد — Log error entry if action failed.

        Returns ledger entry dict on error, None on success.
        """
        text = error_text or _extract_error_text(result)
        if not text:
            return None

        classification = _classify(text)
        if classification is None:
            return None

        priority, pattern = classification
        fp = _sha8(text[:200] + "\x00" + pattern)
        entry: dict = {
            "ts": _now_iso(),
            "priority": priority,
            "pattern": pattern,
            "agent_id": context.agent_id,
            "session_id": context.session_id,
            "action_count": context.action_count,
            "excerpt": text[:200],
            "fingerprint": fp,
            "fix_suggestion": "",
            "requires_human_approval": True,
            "resolved": False,
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }
        entry["fix_suggestion"] = _fix_suggestion(entry)
        self._record_entry(entry)
        return entry

    # ------------------------------------------------------------------
    # Hook 3 — should_retry
    # ------------------------------------------------------------------

    def should_retry(
        self,
        error: Any,
        attempt: int,
        error_text: str | None = None,
    ) -> dict:
        """قرار إعادة المحاولة — Decide whether to retry based on error patterns.

        Returns a decision dict. The decision is NEVER applied automatically.
        """
        text = error_text or _extract_error_text(error)
        classification = _classify(text) if text else None

        if classification is None:
            return {
                "retry": False,
                "reason": "no recognised error pattern — do not retry blindly",
                "priority": "unknown",
                "pattern": "unrecognised",
                "attempt": attempt,
                "suggested_wait_s": 0,
                "max_retries": 0,
                "requires_human_approval": True,
                "version": VERSION,
                "attribution": ATTRIBUTION,
            }

        priority, pattern = classification
        max_retries = _MAX_RETRIES.get(priority, 0)
        blocked_patterns = {"crash", "data_loss", "db_corruption"}
        should = (attempt <= max_retries) and (pattern not in blocked_patterns)

        wait_s = min(_RETRY_BACKOFF_BASE_S ** attempt, 60) if should else 0

        if priority == "P1":
            reason = f"P1 error ({pattern}) — escalate to human, do not retry"
        elif should:
            reason = (
                f"P2/P3 transient error ({pattern}) — "
                f"attempt {attempt}/{max_retries}, retry allowed"
            )
        else:
            reason = f"{priority} error ({pattern}) — max retries ({max_retries}) exhausted"

        return {
            "retry": should,
            "reason": reason,
            "priority": priority,
            "pattern": pattern,
            "attempt": attempt,
            "suggested_wait_s": wait_s,
            "max_retries": max_retries,
            "requires_human_approval": not should or priority == "P1",
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }

    # ------------------------------------------------------------------
    # Hook 4 — report_to_human
    # ------------------------------------------------------------------

    def report_to_human(self, error: Any, error_text: str | None = None) -> dict:
        """متى يُبلَّغ الإنسان — Decide when to escalate to a human.

        Escalation happens ONLY for P1 (critical) errors.
        Returns a decision dict.
        """
        text = error_text or _extract_error_text(error)
        classification = _classify(text) if text else None

        if classification is None:
            return {
                "report": False,
                "reason": "no recognised error pattern — no escalation needed",
                "priority": "unknown",
                "pattern": "unrecognised",
                "fix_suggestion": "review manually",
                "version": VERSION,
                "attribution": ATTRIBUTION,
            }

        priority, pattern = classification

        if priority == "P1":
            entry_for_fix = {
                "pattern": pattern,
                "excerpt": text[:200] if text else "",
                "priority": priority,
            }
            fix = _fix_suggestion(entry_for_fix)
            return {
                "report": True,
                "reason": (
                    f"P1 critical error ({pattern}) detected — "
                    "immediate human review required"
                ),
                "priority": priority,
                "pattern": pattern,
                "fix_suggestion": fix,
                "version": VERSION,
                "attribution": ATTRIBUTION,
            }

        # P2 / P3
        is_expected = pattern in _EXPECTED_PATTERNS
        return {
            "report": False,
            "reason": (
                f"{'Expected transient' if is_expected else 'Moderate'} "
                f"{priority} error ({pattern}) — no immediate escalation; "
                "log and retry if applicable"
            ),
            "priority": priority,
            "pattern": pattern,
            "fix_suggestion": _fix_suggestion(
                {"pattern": pattern, "excerpt": text[:200] if text else "", "priority": priority}
            ),
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }

    # ------------------------------------------------------------------
    # Ledger access helpers
    # ------------------------------------------------------------------

    def get_entries(self) -> list[dict]:
        """Return all in-memory ledger entries recorded this session."""
        return list(self._in_memory_entries)

    def get_p1_entries(self) -> list[dict]:
        """Return only P1 entries recorded this session."""
        return [e for e in self._in_memory_entries if e.get("priority") == "P1"]

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _load_seen(self, ledger_path: str) -> None:
        try:
            with open(ledger_path, "r", encoding="utf-8", errors="replace") as fh:
                for raw in fh:
                    raw = raw.strip()
                    if not raw:
                        continue
                    try:
                        entry = json.loads(raw)
                        fp = entry.get("fingerprint", "")
                        if fp:
                            self._seen_fingerprints.add(fp)
                    except (json.JSONDecodeError, ValueError):
                        pass
        except OSError:
            pass

    def _record_entry(self, entry: dict) -> None:
        fp = entry.get("fingerprint", "")
        if fp and fp in self._seen_fingerprints:
            return
        if fp:
            self._seen_fingerprints.add(fp)

        self._in_memory_entries.append(entry)

        if not self.dry_run and self.ledger_path:
            try:
                with open(self.ledger_path, "a", encoding="utf-8") as fh:
                    fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
            except OSError:
                pass


# ---------------------------------------------------------------------------
# Module-level convenience functions
# ---------------------------------------------------------------------------

_DEFAULT_PROTO: AgentProtocol | None = None


def _get_default() -> AgentProtocol:
    global _DEFAULT_PROTO
    if _DEFAULT_PROTO is None:
        _DEFAULT_PROTO = AgentProtocol(dry_run=True)
    return _DEFAULT_PROTO


def before_action(context: AgentContext) -> bool:
    """Module-level convenience wrapper around AgentProtocol.before_action."""
    return _get_default().before_action(context)


def after_action(
    result: Any,
    context: AgentContext,
    error_text: str | None = None,
) -> dict | None:
    """Module-level convenience wrapper around AgentProtocol.after_action."""
    return _get_default().after_action(result, context, error_text=error_text)


def should_retry(
    error: Any,
    attempt: int,
    error_text: str | None = None,
) -> dict:
    """Module-level convenience wrapper around AgentProtocol.should_retry."""
    return _get_default().should_retry(error, attempt, error_text=error_text)


def report_to_human(
    error: Any,
    error_text: str | None = None,
) -> dict:
    """Module-level convenience wrapper around AgentProtocol.report_to_human."""
    return _get_default().report_to_human(error, error_text=error_text)


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    """نقطة الدخول من سطر الأوامر — CLI entry point (diagnostic smoke-test).

    Usage: python3 agent_protocol.py [--help]
    Runs a brief self-test and prints the safety banner + version.
    """
    if argv is None:
        argv = sys.argv[1:]

    if argv and argv[0] in ("-h", "--help"):
        print(
            "agent_protocol.py v" + VERSION + "\n"
            + SAFETY_BANNER + "\n\n"
            "Usage: python3 agent_protocol.py [--help]\n"
            "  Runs a brief diagnostic self-test and prints version info.\n"
        )
        return 0

    proto = AgentProtocol(dry_run=True, verbose=True)
    ctx = AgentContext(agent_id="cli-smoke-test", action_limit=5)

    print("\nagent_protocol v" + VERSION + " — self-test")
    print("-" * 50)

    allowed = proto.before_action(ctx)
    print("before_action (count=1): allowed=" + str(allowed))

    entry = proto.after_action(
        None, ctx,
        error_text="Too many requests (429): rate limit exceeded, retry-after: 30"
    )
    prio = entry["priority"] if entry else "N/A"
    print("after_action (rate_limit): priority=" + prio)

    decision = proto.should_retry("429 Too Many Requests", attempt=1)
    print("should_retry attempt=1: retry=" + str(decision["retry"])
          + ", wait=" + str(decision["suggested_wait_s"]) + "s")

    rth = proto.report_to_human("429 rate limit")
    print("report_to_human (P2 rate-limit): report=" + str(rth["report"]))

    rth2 = proto.report_to_human("FATAL: segmentation fault — core dump written")
    print("report_to_human (P1 crash):       report=" + str(rth2["report"]))

    print("-" * 50)
    print("Entries recorded (in-memory): " + str(len(proto.get_entries())))
    print(ATTRIBUTION)
    return 0


if __name__ == "__main__":
    sys.exit(main())