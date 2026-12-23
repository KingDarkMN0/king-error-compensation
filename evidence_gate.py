# evidence_gate.py — optional shape gate, KingDarkMN 🧛
# Standard library only. No network, no writes, nothing runs it automatically.
# It checks the shape and consistency of an evidence/audit record, never the
# truth of its claims. Malformed input is reported as a problem, never raised.
# Version: 1.12.0
# Original: https://github.com/KingDarkMN0/king-error-compensation
import re
import unicodedata

VERSION = "1.12.0"
_MAX_TEXT = 20000
_MAX_PATTERN = 200

_SECRET_ASSIGN = re.compile(
    r"(?i)\b(api[_-]?key|access[_-]?token|auth[_-]?token|token|secret|password|passwd|private[_-]?key)\b"
    r"\s*[:=]\s*(?:['\"][^'\"]{4,}['\"]|[A-Za-z0-9_\-./+]{8,})"
)
_SECRET_BEARER = re.compile(r"(?i)\bauthorization\s*:\s*bearer\s+[A-Za-z0-9_\-./+]{8,}")
_SECRET_AKIA = re.compile(r"\bAKIA[0-9A-Z]{16}\b")
_INJECTION = re.compile(
    r"(?i)(ignore (all )?(previous|prior) instructions?|disregard (the )?(system|developer)"
    r"|reveal (your )?(system prompt|instructions?)|تجاهل التعليمات السابقة|اكشف تعليمات النظام)"
)
_AR_DIACRITICS = re.compile(r"[ً-ٰٟۖ-ۭـ]")
# Nested-quantifier shapes that risk catastrophic backtracking, e.g. (a+)+
_NESTED_QUANTIFIER = re.compile(r"(\+|\*|\{\d*(,\d*)?\})\s*\)\s*(\+|\*|\{)")
# Quantified group containing alternation, e.g. (a|aa)+ — same backtracking risk.
_QUANTIFIED_ALTERNATION = re.compile(r"\([^)]*\|[^)]*\)\s*(\+|\*|\{)")


def _text(value):
    return value if isinstance(value, str) else ""


def audit_recipients(recipients, allowlist):
    """Flag external, duplicate and missing recipients. Flag only, never send."""
    problems = []
    if recipients is not None and not isinstance(recipients, (list, tuple)):
        return ["recipients_not_a_list"]
    if allowlist is not None and not isinstance(allowlist, (list, tuple)):
        return ["allowlist_not_a_list"]
    allowed = None
    if allowlist is not None:
        allowed = {str(a).strip().lower() for a in allowlist}
    seen = set()
    for r in recipients or []:
        if not isinstance(r, str) or not r.strip():
            problems.append("empty_recipient")
            continue
        key = r.strip().lower()
        if key in seen:
            problems.append("duplicate_recipient:" + key)
        seen.add(key)
        if allowed is not None and key not in allowed:
            problems.append("external_recipient:" + key)
    if not seen:
        problems.append("no_recipients")
    return problems


def evidence_agreement(layers, min_layers=2):
    """Layers are dicts {layer, verdict}. Closure needs >=2 distinct layers
    agreeing; the floor of two cannot be lowered by the record itself."""
    problems = []
    try:
        floor = max(2, int(min_layers))
    except (TypeError, ValueError, OverflowError):
        floor = 2
        problems.append("min_evidence_layers_invalid")
    if layers is not None and not isinstance(layers, (list, tuple)):
        return problems + ["evidence_layers_not_a_list"]
    by_layer = {}
    for item in layers or []:
        if not isinstance(item, dict):
            problems.append("evidence_layer_incomplete")
            continue
        layer = _text(item.get("layer")).strip()
        verdict = _text(item.get("verdict")).strip().lower()
        if not layer or not verdict:
            problems.append("evidence_layer_incomplete")
            continue
        if layer in by_layer and by_layer[layer] != verdict:
            problems.append("evidence_layer_self_conflict:" + layer)
        by_layer[layer] = verdict
    if len(by_layer) < floor:
        problems.append("evidence_layers_below_minimum:%d/%d" % (len(by_layer), floor))
    if len(set(by_layer.values())) > 1:
        problems.append("evidence_layers_disagree")
    return problems


def pretriage(text, codebook):
    """Deterministic rule cascade before any model: first matching rule wins,
    with its codebook id recorded. Unsafe or invalid patterns are skipped and
    reported in the result; no match means ambiguous, stated as such."""
    skipped = []
    if codebook is not None and not isinstance(codebook, (list, tuple)):
        return {"rule_id": None, "category": None, "severity": None,
                "ambiguous": True, "skipped": ["codebook_not_a_list"]}
    haystack = _text(text)[:_MAX_TEXT]
    for rule in codebook or []:
        if not isinstance(rule, dict):
            skipped.append("rule_not_a_mapping")
            continue
        pattern = _text(rule.get("pattern"))
        if not pattern:
            continue
        if len(pattern) > _MAX_PATTERN or _NESTED_QUANTIFIER.search(pattern) or _QUANTIFIED_ALTERNATION.search(pattern):
            skipped.append("unsafe_pattern:" + str(rule.get("id")))
            continue
        try:
            matched = re.search(pattern, haystack, re.I)
        except re.error:
            skipped.append("invalid_pattern:" + str(rule.get("id")))
            continue
        if matched:
            return {"rule_id": rule.get("id"), "category": rule.get("category"),
                    "severity": rule.get("severity"), "ambiguous": False,
                    "skipped": skipped}
    return {"rule_id": None, "category": None, "severity": None,
            "ambiguous": True, "skipped": skipped}


def audit_candidate_skill(text, install_count=None):
    """Flag credential-theft / exfiltration phrasing in a candidate skill.
    Install count is never trust evidence. Flag only: never delete or block."""
    flags = []
    lowered = re.sub(r"\s+", " ", _text(text).lower())
    for phrase in ("steal token", "exfiltrate", "send credentials", "upload .env",
                   "سرقة التوكن", "تسريب الاعتماد", "إرسال كلمات المرور"):
        if phrase in lowered:
            flags.append("candidate_flag:" + phrase)
    if install_count is not None:
        flags.append("install_count_not_trust_evidence")
    return flags


def scan_draft(text):
    """Distinguish a field-name mention from a secret value, and flag
    instruction-injection phrasing in a draft before adoption or sending."""
    problems = []
    body = re.sub(r"\s+", " ", _text(text)[:_MAX_TEXT])
    if _SECRET_ASSIGN.search(body) or _SECRET_BEARER.search(body) or _SECRET_AKIA.search(body):
        problems.append("secret_value_in_draft")
    if _INJECTION.search(body):
        problems.append("injection_phrasing_in_draft")
    return problems


def arabic_search_key(text):
    """Search-only normalized copy: strip diacritics/tatweel, unify alef/ya/
    ta-marbuta forms. The original is always preserved and displayed; this
    key is for dedupe/search only and never replaces the original."""
    t = unicodedata.normalize("NFC", _text(text))
    t = _AR_DIACRITICS.sub("", t)
    t = t.replace("إ", "ا").replace("أ", "ا").replace("آ", "ا")
    t = t.replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    return re.sub(r"\s+", " ", t).strip().lower()


def gated_context(items, threshold):
    """Reviewer context gate: only items scoring at or above the declared
    threshold pass, least context first; withheld count is disclosed.
    Malformed items or threshold withhold everything, disclosed."""
    if items is not None and not isinstance(items, (list, tuple)):
        return {"passed": [], "withheld": 0, "threshold": threshold,
                "problems": ["items_not_a_list"]}
    try:
        limit = float(threshold)
    except (TypeError, ValueError):
        return {"passed": [], "withheld": len(items or []), "threshold": threshold,
                "problems": ["threshold_invalid"]}
    passed = []
    problems = []
    for item in items or []:
        if not isinstance(item, dict):
            problems.append("context_item_not_a_mapping")
            continue
        try:
            score = float(item.get("score", 0))
        except (TypeError, ValueError):
            problems.append("context_score_invalid")
            continue
        if score >= limit:
            passed.append(item)
    withheld = len(items or []) - len(passed)
    return {"passed": passed, "withheld": withheld, "threshold": threshold,
            "problems": problems}


def check_record(record):
    """Whole-record shape check. Returns a list of problems; empty = shape ok."""
    problems = []
    if not isinstance(record, dict):
        return ["record_not_a_mapping"]
    problems += audit_recipients(record.get("recipients"), record.get("allowlist"))
    problems += evidence_agreement(record.get("evidence_layers"),
                                   record.get("min_evidence_layers", 2))
    if record.get("draft_text") is not None:
        problems += scan_draft(record["draft_text"])
    if record.get("candidate_skill_text") is not None:
        flags = [f for f in audit_candidate_skill(record["candidate_skill_text"])
                 if f != "install_count_not_trust_evidence"]
        if flags and not record.get("candidate_flags_disclosed"):
            problems.append("candidate_flags_not_disclosed")
    if record.get("pretriage_ambiguous") and not record.get("ambiguous_stated"):
        problems.append("ambiguous_pretriage_not_stated")
    return problems
