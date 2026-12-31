#!/usr/bin/env python3
"""Optional shape gate for a blameless-debrief entry — KingDarkMN 🧛
Version: 3.0.0

Standard library only, no network, no writes; nothing runs this
automatically. It checks the shape and consistency of a debrief entry
(dict), not the truth of its claims. See DEBRIEF-AND-STOPLOSS.md.
License: Apache-2.0 (code). Attribution: KingDarkMN 🧛
https://github.com/KingDarkMN0/king-error-compensation
"""
import re

VERSION = "3.0.0"
BLAME_PATTERNS = (r"\bblame\b", r"\bfault of\b", r"\bincompetent\b",
                  r"\bnegligent\b", r"(?<!\S)المقصر(?!\S)",
                  r"(?<!\S)لوم(?!\S)", r"(?<!\S)إهمال فلان(?!\S)")
MARKS = ("fact", "estimate", "unknown")

def check(entry):
    """Return (verdict, problems). verdict: pass | warn | deny. Never raises."""
    problems = []
    if not isinstance(entry, dict):
        return "deny", ["entry is not an object"]
    for section in ("timeline", "contributing_factors", "lessons"):
        value = entry.get(section)
        if not (isinstance(value, str) and value.strip()):
            problems.append(f"missing section: {section}")
    admission = entry.get("admission")
    if not (isinstance(admission, str) and admission.strip()):
        problems.append("missing section: admission")
    compensation = entry.get("user_compensation")
    if not isinstance(compensation, dict):
        problems.append("missing section: user_compensation")
    else:
        impact = compensation.get("impact")
        if not (isinstance(impact, str) and impact.strip()):
            problems.append("user_compensation: missing impact")
        if not any(isinstance(compensation.get(k), str) and compensation[k].strip()
                   for k in ("proposed", "approved", "done")):
            problems.append("user_compensation: no proposed/approved/done remedy")
    actions = entry.get("follow_up_actions")
    if not isinstance(actions, list) or not actions:
        problems.append("missing section: follow_up_actions")
        actions = []
    text = " ".join(str(entry.get(s, "")) for s in
                    ("timeline", "contributing_factors", "lessons"))
    for pattern in BLAME_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            problems.append(f"blame language present: {pattern}")
    for i, action in enumerate(actions):
        if not isinstance(action, dict):
            problems.append(f"action {i}: not an object")
            continue
        for field in ("owner", "deadline", "closing_evidence"):
            value = action.get(field)
            if not (isinstance(value, str) and value.strip()):
                problems.append(f"action {i}: missing {field}")
    steps = entry.get("remedy_steps")
    if not isinstance(steps, list) or not steps:
        problems.append("missing section: remedy_steps")
        steps = steps if isinstance(steps, list) else []
    for i, step in enumerate(steps):
        if not isinstance(step, dict):
            problems.append(f"step {i}: not an object")
            continue
        undo = step.get("compensating_action")
        if not (isinstance(undo, str) and undo.strip()) and not step.get("irreversible"):
            problems.append(f"step {i}: no compensating action and not marked irreversible")
        if step.get("irreversible") and not step.get("approved_before"):
            problems.append(f"step {i}: irreversible without prior approval")
        key = step.get("idempotency_key")
        if not (isinstance(key, str) and key.strip()):
            problems.append(f"step {i}: missing idempotency_key")
        source = step.get("runbook_source")
        if not (isinstance(source, str) and source.strip()) and not step.get("improvised"):
            problems.append(f"step {i}: no runbook source and not marked improvised")
        for field in ("approval_scope", "partial_completion_state",
                      "undo_verification"):
            value = step.get(field)
            if not (isinstance(value, str) and value.strip()):
                problems.append(f"step {i}: missing {field}")
    breaker = entry.get("circuit_breaker")
    if not isinstance(breaker, dict):
        breaker = {}
    threshold = breaker.get("threshold")
    if type(threshold) is not int or threshold < 1:
        problems.append("circuit breaker threshold not declared")
    reason = breaker.get("reason")
    if breaker.get("state") == "open" and not (isinstance(reason, str) and reason.strip()):
        problems.append("open breaker without recorded reason")
    if breaker.get("state") not in ("closed", "open", "half-open"):
        problems.append("circuit breaker state not declared")
    for field in ("path", "window", "cooldown"):
        value = breaker.get(field)
        if not (isinstance(value, str) and value.strip()):
            problems.append(f"circuit breaker: missing {field}")
    failure_count = breaker.get("failure_count")
    if type(failure_count) is not int or failure_count < 0:
        problems.append("circuit breaker: missing failure_count")
    probe_count = breaker.get("probe_count")
    if type(probe_count) is not int or probe_count not in (0, 1):
        problems.append("circuit breaker: probe_count must be 0 or 1")
    claims = entry.get("claims")
    if not isinstance(claims, list) or (not claims and not entry.get("claims_none_declared")):
        problems.append("missing section: claims")
        claims = claims if isinstance(claims, list) else []
    for i, claim in enumerate(claims):
        if not isinstance(claim, dict):
            problems.append(f"claim {i}: not an object")
            continue
        claim_text = claim.get("claim_text")
        if not (isinstance(claim_text, str) and claim_text.strip()):
            problems.append(f"claim {i}: missing claim_text")
        if claim.get("mark") not in MARKS:
            problems.append(f"claim {i}: missing uncertainty mark")
        elif claim["mark"] == "fact" and not (isinstance(claim.get("evidence"), str) and claim["evidence"].strip()):
            problems.append(f"claim {i}: fact without evidence (deny)")
        elif claim["mark"] == "estimate" and not (isinstance(claim.get("basis"), str) and claim["basis"].strip()):
            problems.append(f"claim {i}: estimate without basis")
    deny_markers = ("missing section", "blame language", "irreversible without",
                    "no compensating action", "entry is not", "fact without evidence",
                    "user_compensation:")
    if any(marker in p for p in problems for marker in deny_markers):
        return "deny", problems
    if problems:
        return "warn", problems
    return "pass", problems
