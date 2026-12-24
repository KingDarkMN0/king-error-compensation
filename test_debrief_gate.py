#!/usr/bin/env python3
"""Isolated test for debrief_gate.py — KingDarkMN 🧛
Version: 1.13.0
Dummy data only, no network, no writes. Run: python3 test_debrief_gate.py
License: Apache-2.0 (code). Attribution: KingDarkMN 🧛
"""
import copy
from debrief_gate import check

GOOD = {
    "admission": "the error happened and is admitted plainly",
    "user_compensation": {"impact": "one hour lost", "done": "free redo delivered"},
    "timeline": "10:00 error seen; 10:20 fixed, evidence attached",
    "contributing_factors": "no pre-check existed in the process",
    "lessons": "add a pre-check gate",
    "follow_up_actions": [{"owner": "assistant", "deadline": "2026-12-23",
                           "closing_evidence": "gate test output"}],
    "remedy_steps": [{"compensating_action": "restore previous file",
                      "idempotency_key": "step-1",
                      "runbook_source": "runbook section 3",
                      "approval_scope": "this file only",
                      "partial_completion_state": "not started",
                      "undo_verification": "hash compared after undo"}],
    "circuit_breaker": {"path": "same upload path", "window": "one run",
                        "threshold": 3, "failure_count": 0,
                        "cooldown": "until user decision", "probe_count": 0,
                        "state": "closed"},
    "claims": [{"claim_text": "file restored", "mark": "fact", "evidence": "log line"},
               {"claim_text": "about a third affected", "mark": "estimate", "basis": "3 of 10 sampled"},
               {"claim_text": "cause of first failure", "mark": "unknown"}],
}

cases = []
def case(name, mutate, expect):
    entry = copy.deepcopy(GOOD)
    mutate(entry)
    cases.append((name, entry, expect))

case("good passes", lambda e: None, "pass")
for section in ("timeline", "contributing_factors", "lessons", "follow_up_actions"):
    case(f"missing {section} denies", lambda e, s=section: e.pop(s), "deny")
case("blame language denies",
     lambda e: e.update(contributing_factors="it was the fault of the operator"), "deny")
case("arabic blame denies",
     lambda e: e.update(lessons="فلان المقصر"), "deny")
for field in ("owner", "deadline", "closing_evidence"):
    case(f"action missing {field} warns",
         lambda e, f=field: e["follow_up_actions"][0].pop(f), "warn")
case("step without undo denies",
     lambda e: e["remedy_steps"][0].pop("compensating_action"), "deny")
case("irreversible approved passes",
     lambda e: e["remedy_steps"][0].update(compensating_action="",
                                           irreversible=True, approved_before=True), "pass")
case("irreversible unapproved denies",
     lambda e: e["remedy_steps"][0].update(compensating_action="",
                                           irreversible=True), "deny")
case("missing idempotency key warns",
     lambda e: e["remedy_steps"][0].pop("idempotency_key"), "warn")
case("no runbook and not improvised warns",
     lambda e: e["remedy_steps"][0].pop("runbook_source"), "warn")
case("improvised marked passes",
     lambda e: e["remedy_steps"][0].update(runbook_source="", improvised=True), "pass")
case("breaker threshold missing warns",
     lambda e: e.update(circuit_breaker={}), "warn")
case("breaker threshold zero warns",
     lambda e: e["circuit_breaker"].update(threshold=0), "warn")
case("open breaker without reason warns",
     lambda e: e["circuit_breaker"].update(state="open"), "warn")
case("open breaker with reason passes",
     lambda e: e["circuit_breaker"].update(state="open", reason="3 failures"), "pass")
case("claim without mark warns",
     lambda e: e.update(claims=[{"claim_text": "will improve"}]), "warn")
case("fact without evidence denies",
     lambda e: e.update(claims=[{"claim_text": "x", "mark": "fact"}]), "deny")
case("estimate without basis warns",
     lambda e: e.update(claims=[{"claim_text": "x", "mark": "estimate"}]), "warn")
case("unknown stated passes",
     lambda e: e.update(claims=[{"claim_text": "x", "mark": "unknown"}]), "pass")
case("remedy_steps not a list denies, no crash",
     lambda e: e.update(remedy_steps=123), "deny")
case("follow_up_actions not a list denies, no crash",
     lambda e: e.update(follow_up_actions=123), "deny")
case("claims not a list denies, no crash",
     lambda e: e.update(claims=123), "deny")
case("circuit_breaker not an object warns, no crash",
     lambda e: e.update(circuit_breaker="x"), "warn")
case("bool threshold warns",
     lambda e: e["circuit_breaker"].update(threshold=True), "warn")
case("blameless wording passes",
     lambda e: e.update(lessons="blameless debrief"), "pass")
case("arabic substring not blame passes",
     lambda e: e.update(lessons="جمع معلومات"), "pass")
case("whitespace-only action fields warn",
     lambda e: e.update(follow_up_actions=[{"owner": " ", "deadline": " ",
                                            "closing_evidence": " "}]), "warn")
case("whitespace idempotency key warns",
     lambda e: e["remedy_steps"][0].update(idempotency_key=" "), "warn")
case("non-text timeline denies",
     lambda e: e.update(timeline=123), "deny")
case("missing admission denies", lambda e: e.pop("admission"), "deny")
case("missing user compensation denies",
     lambda e: e.pop("user_compensation"), "deny")
case("compensation without remedy denies",
     lambda e: e.update(user_compensation={"impact": "x"}), "deny")
case("empty remedy steps denies", lambda e: e.update(remedy_steps=[]), "deny")
case("falsy remedy steps denies", lambda e: e.update(remedy_steps=0), "deny")
case("falsy claims denies", lambda e: e.update(claims=""), "deny")
case("empty claims denies", lambda e: e.update(claims=[]), "deny")
case("empty claims declared passes",
     lambda e: e.update(claims=[], claims_none_declared=True), "pass")
case("claim without text warns",
     lambda e: e.update(claims=[{"mark": "unknown"}]), "warn")
case("breaker garbage state warns",
     lambda e: e["circuit_breaker"].update(state="garbage"), "warn")
case("breaker probe count two warns",
     lambda e: e["circuit_breaker"].update(probe_count=2), "warn")
case("step missing approval scope warns",
     lambda e: e["remedy_steps"][0].pop("approval_scope"), "warn")
cases.append(("non-object denies", "text", "deny"))
cases.append(("empty denies", {}, "deny"))

passed = 0
for name, entry, expect in cases:
    verdict, problems = check(entry)
    ok = verdict == expect
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'} {name}: {verdict} (expected {expect}) {problems if not ok else ''}")
print(f"{passed}/{len(cases)}")
raise SystemExit(0 if passed == len(cases) else 1)
