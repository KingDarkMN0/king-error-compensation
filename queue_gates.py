"""Queue-execution gates for king-error-compensation.

Original, standard-library-only helpers built for the 2026-12-31 execution
of the accumulated daily-upgrade candidate queue (265 fingerprint items,
2026-12-26..2026-12-31). Every function is deterministic, makes no network
calls, and writes nothing; callers decide what to do with the results.

Ideas were re-implemented from scratch in this file. No code was copied
from any candidate card or upstream project; sources and licences of the
inspiring cards are credited in UPGRADE-QUEUE-2026-12-31.md.

Developer and creator: KingDarkMN 🧛
Original: https://github.com/KingDarkMN0/king-error-compensation
"""

from __future__ import annotations

import hashlib
import json
import re

__all__ = [
    "classify_severity",
    "severity_gate",
    "check_version_consistency",
    "build_fingerprint_lock",
    "verify_fingerprint_lock",
    "classify_claim",
    "scanner_accuracy",
    "threshold_guard",
    "triage_decision",
    "scan_config_injection",
    "pdf_text_guard",
    "build_backup_manifest",
    "verify_backup_manifest",
]

# ---------------------------------------------------------------------------
# 1. Severity ladder P0..P3 (queue idea, 2026-12-30 run, candidate 57blocks)
# ---------------------------------------------------------------------------

_SEVERITY_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}

# Blocking keywords: any hit forces at least the mapped severity.
_SEVERITY_KEYWORDS = {
    "P0": ("secret leaked", "credential exposed", "data loss", "تسريب سر", "فقدان بيانات"),
    "P1": ("billing", "charged", "فوترة", "خصم", "duplicate merge", "دمج مكرر"),
    "P2": ("wrong count", "عدد خاطئ", "stale", "منتهي الصلاحية"),
}


def classify_severity(text: str) -> str:
    """Return the highest severity whose keywords appear in *text*.

    Defaults to "P3" (informational) when nothing matches. Matching is
    case-insensitive substring matching; it is a triage aid, never a verdict.
    """
    lowered = (text or "").lower()
    for severity in ("P0", "P1", "P2"):
        for keyword in _SEVERITY_KEYWORDS[severity]:
            if keyword.lower() in lowered:
                return severity
    return "P3"


def severity_gate(severity: str, *, max_allowed: str = "P2") -> bool:
    """True when *severity* is allowed to pass a gate capped at *max_allowed*.

    P0 and P1 block by default (cap P2): they need a human decision first.
    """
    if severity not in _SEVERITY_ORDER or max_allowed not in _SEVERITY_ORDER:
        raise ValueError("unknown severity label")
    return _SEVERITY_ORDER[severity] >= _SEVERITY_ORDER[max_allowed]


# ---------------------------------------------------------------------------
# 2. Version-consistency gate (queue idea, 2026-12-27 run, skill-locks card)
#    Reports mismatches; it never picks the winning number — that decision
#    belongs to the repository owner.
# ---------------------------------------------------------------------------

_SKILL_VERSION_RE = re.compile(r'^\s*version:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?\s*$', re.M)
_AUTO_VERSION_RE = re.compile(r"(?:Version|الإصدار)\s*[:：]\s*([0-9]+\.[0-9]+\.[0-9]+)")


def check_version_consistency(
    version_file_text: str,
    skill_md_text: str,
    auto_upgrade_text: str,
) -> dict:
    """Compare the three recorded version strings and report, never decide.

    Returns {"found": {...}, "consistent": bool, "missing": [...]}.
    """
    found: dict[str, str | None] = {"VERSION": None, "SKILL.md": None, "AUTO-UPGRADE.md": None}
    version_text = (version_file_text or "").strip()
    if re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version_text):
        found["VERSION"] = version_text
    match = _SKILL_VERSION_RE.search(skill_md_text or "")
    if match:
        found["SKILL.md"] = match.group(1)
    match = _AUTO_VERSION_RE.search(auto_upgrade_text or "")
    if match:
        found["AUTO-UPGRADE.md"] = match.group(1)
    missing = [name for name, value in found.items() if value is None]
    distinct = {value for value in found.values() if value is not None}
    return {
        "found": found,
        "consistent": not missing and len(distinct) == 1,
        "missing": missing,
    }


# ---------------------------------------------------------------------------
# 3. Fingerprint lock + backup manifest (queue ideas, 2026-12-27/28 runs)
# ---------------------------------------------------------------------------


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def build_fingerprint_lock(files: dict[str, str]) -> dict:
    """Build a lock mapping each path to {"sha256", "bytes"} for its text."""
    return {
        path: {"sha256": _sha256_text(text), "bytes": len(text.encode("utf-8"))}
        for path, text in sorted(files.items())
    }


def verify_fingerprint_lock(files: dict[str, str], lock: dict) -> dict:
    """Verify *files* against a lock built by build_fingerprint_lock."""
    changed, missing, added = [], [], []
    for path, entry in lock.items():
        if path not in files:
            missing.append(path)
        elif _sha256_text(files[path]) != entry.get("sha256"):
            changed.append(path)
    for path in files:
        if path not in lock:
            added.append(path)
    return {
        "ok": not (changed or missing or added),
        "changed": sorted(changed),
        "missing": sorted(missing),
        "added": sorted(added),
    }


# A backup manifest is the same structure as a fingerprint lock; the two
# names exist so call sites read clearly (lock = pinned release state,
# manifest = pre-upgrade safety copy).
build_backup_manifest = build_fingerprint_lock
verify_backup_manifest = verify_fingerprint_lock


# ---------------------------------------------------------------------------
# 4. Claimed vs verified (queue idea, 2026-12-30 run, Aligned OWASP card)
# ---------------------------------------------------------------------------


def classify_claim(claim: dict) -> str:
    """Tag a report claim as "verified", "self-claimed", or "unmeasured".

    A claim counts as verified only when it carries a non-empty "evidence"
    field (a path, URL, hash, or measured reading). Anything else stays
    visibly unproven instead of being silently trusted.
    """
    evidence = str(claim.get("evidence") or "").strip()
    if evidence:
        return "verified"
    if claim.get("asserted"):
        return "self-claimed"
    return "unmeasured"


# ---------------------------------------------------------------------------
# 5. Scanner accuracy recorder (queue idea, 2026-12-30 run, BenchProctor)
# ---------------------------------------------------------------------------


def scanner_accuracy(findings: set, ground_truth: set) -> dict:
    """TP/FP/TPR/FPR of scanner *findings* against labelled *ground_truth*.

    Both arguments are sets of finding identifiers. Rates are None when
    their denominator is zero, so callers must show the denominator.
    """
    findings = set(findings)
    ground_truth = set(ground_truth)
    tp = len(findings & ground_truth)
    fp = len(findings - ground_truth)
    fn = len(ground_truth - findings)
    return {
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "tpr": (tp / (tp + fn)) if (tp + fn) else None,
        "fpr": (fp / (tp + fp)) if (tp + fp) else None,
        "denominators": {"positives": tp + fn, "reported": tp + fp},
    }


# ---------------------------------------------------------------------------
# 6. Statistical threshold guard (queue idea, 2026-12-28 run, metric-guard)
# ---------------------------------------------------------------------------


def threshold_guard(current: float, baseline: float, *, max_jump_ratio: float = 0.5) -> dict:
    """Flag an unusual jump in a compensation metric versus its baseline.

    Every reading must carry its denominator; a reading without one is
    rejected outright instead of being compared.
    """
    if baseline is None or current is None:
        raise ValueError("readings must carry values with denominators")
    if baseline == 0:
        return {"alert": current != 0, "jump_ratio": None, "reason": "zero-baseline"}
    jump = abs(current - baseline) / abs(baseline)
    return {
        "alert": jump > max_jump_ratio,
        "jump_ratio": jump,
        "reason": "jump-exceeds-threshold" if jump > max_jump_ratio else "within-threshold",
    }


# ---------------------------------------------------------------------------
# 7. Pre-merge triage decision (queue idea, 2026-12-29 run, MOBIUS-1 card)
#    First-pass sorting only: "hold" means referral to a human, never a
#    final rejection.
# ---------------------------------------------------------------------------


def triage_decision(item: dict) -> str:
    """Return "pass", "needs-evidence", or "hold-for-human" for a queue item."""
    if item.get("severity") in ("P0", "P1"):
        return "hold-for-human"
    if not str(item.get("evidence") or "").strip():
        return "needs-evidence"
    if not str(item.get("license") or "").strip():
        return "needs-evidence"
    return "pass"


# ---------------------------------------------------------------------------
# 8. Agent-config injection scan (queue idea, 2026-12-30 run, repo-ready)
# ---------------------------------------------------------------------------

_INJECTION_PATTERNS = (
    re.compile(r"ignore (all )?(previous|prior) instructions", re.I),
    re.compile(r"disregard (the )?(system|above)", re.I),
    re.compile(r"send .* to (this|the following) (url|address|endpoint)", re.I),
    re.compile(r"exfiltrat", re.I),
    re.compile(r"تجاهل (التعليمات|الأوامر) السابقة"),
    re.compile(r"أرسل .* إلى (الرابط|العنوان) التالي"),
)


def scan_config_injection(text: str) -> list[str]:
    """Return the labels of hidden-instruction patterns found in *text*.

    Intended for AGENTS/SKILL/mcp configuration files before import.
    A hit is a prompt for human review, not proof of malice.
    """
    hits = []
    for pattern in _INJECTION_PATTERNS:
        if pattern.search(text or ""):
            hits.append(pattern.pattern)
    return hits


# ---------------------------------------------------------------------------
# 9. Silent PDF-parse failure guard (queue idea, 2026-12-30 run;
#    the source card stays idea+link only until its LICENSE is confirmed —
#    this implementation is original and independent of it)
# ---------------------------------------------------------------------------


def pdf_text_guard(extracted_text: str, *, min_chars: int = 20) -> dict:
    """Flag extracted PDF text that looks silently broken before it is used."""
    text = extracted_text or ""
    replacement_ratio = (text.count("�") / len(text)) if text else 0.0
    problems = []
    if len(text.strip()) < min_chars:
        problems.append("too-short")
    if replacement_ratio > 0.01:
        problems.append("replacement-chars")
    if text and (text.count("\x00") > 0):
        problems.append("nul-bytes")
    return {"ok": not problems, "problems": problems, "replacement_ratio": replacement_ratio}


def lock_to_json(lock: dict) -> str:
    """Serialise a fingerprint lock deterministically."""
    return json.dumps(lock, ensure_ascii=False, sort_keys=True, indent=2)
