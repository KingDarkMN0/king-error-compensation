"""Isolated test with planted defects; no network, no writes.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Wave-2 structured gate: decision/inspection/license/slices enums,
restricted-license normalization, URL hardening, quorum on finals,
independent approvers, NaN rejection. Wave-3: glued/zero-width
restricted-license escapes beside a known id, no false positive on
"MIT not unknown"/"Nonetheless MIT", deep/cyclic/oversized input
never raises. Shape check, not truth.
"""
import json
import math

from governance_gate import GENESIS_PREV_HASH, entry_hash, validate, validate_json


def slices(n, result="pass", start=1):
    return [{"name": f"slice-{i}", "result": result}
            for i in range(start, start + n)]


INSP = {k: {"status": "inspected", "evidence": f"{k} evidence recorded"}
        for k in ("content", "source", "license", "test")}
BASE = {
    "id": "err-example-001",
    "error": "name-only screening put items out of scope",
    "severity": "high", "impact": "time and trust",
    "owner": "responsible-user-a",
    "severity_review": {"classified_by": "classifier-b",
                        "approved_by": "approver-c"},
    "allowlist": ["local-draft:example"],
    "allowlist_approved_by": "decision-maker-d",
    "rollback_plan": "delete local draft folder; nothing published",
    "source": "https://registry.npmjs.org/pi-delegation-policy",
    "license": {"id": "MIT", "stated": "stated in card: MIT"},
    "numerator": 80, "denominator": 1645,
    "reviewers": 11, "review_slices": slices(11),
    "status": "approved_public", "prev_hash": GENESIS_PREV_HASH,
    "decision": {"value": "approved", "text": "approved for public release",
                 "by": "decision-maker-d", "date": "2026-12-21"},
    "inspection": INSP,
}


def sealed(**over):
    e = {**BASE, **over}
    e.pop("hash", None)
    e["hash"] = entry_hash(e)
    return e


def draft(**over):
    base = {"status": "pending_king_opinion", "reviewers": 1,
            "review_slices": slices(1), "allowlist_approved_by": "",
            "decision": {"value": "pending", "text": "awaiting opinion",
                         "by": "decision-maker-d", "date": "2026-12-21"}}
    return sealed(**{**base, **over})


def final(status, n, severity="high", **over):
    return sealed(status=status, severity=severity, reviewers=n,
                  review_slices=slices(n), **over)


UNINSP = {**INSP, "test": {"status": "not_yet_inspected",
                           "evidence": "not run yet; queued"}}
DEC = BASE["decision"]


def deep_entry(depth=5000):
    entry = draft()
    node = {}
    entry["extra"] = node
    for _ in range(depth):
        node["n"] = {}
        node = node["n"]
    return entry


def cyclic_entry():
    entry = draft()
    entry["extra"] = entry
    return entry


def nan_deep_entry(depth=30):
    entry = draft()
    node = []
    entry["extra"] = node
    for _ in range(depth):
        child = []
        node.append(child)
        node = child
    node.append(float("nan"))
    return entry

CASES = [
    ("valid public high passes", sealed(), True, []),
    ("valid pending draft passes", draft(), False, []),
    ("normalization padded status/severity/decision",
     draft(status=" Pending_King_Opinion ", severity=" High ",
           decision={**DEC, "value": " Pending "}), False, []),
    # Quorum: public + every final status, by severity.
    ("public high 10/11 fails", final("approved_public", 10), True,
     ["g5:final-needs-11-passing-slices"]),
    ("verified high 10/11 fails (final quorum)",
     final("verified", 10), False, ["g5:final-needs-11-passing-slices"]),
    ("compensated high 10/11 fails (final quorum)",
     final("compensated", 10), False, ["g5:final-needs-11-passing-slices"]),
    ("excluded high 10/11 fails (final quorum)",
     final("excluded_after_king_opinion", 10), False,
     ["g5:final-needs-11-passing-slices"]),
    ("verified medium 5 passes", final("verified", 5, "medium"), False, []),
    ("compensated low 3 passes", final("compensated", 3, "low"), False, []),
    ("compensated low 2 fails", final("compensated", 2, "low"), False,
     ["g5:final-needs-3-passing-slices"]),
    ("critical public 11 passes", final("approved_public", 11, "critical"),
     True, []),
    ("failing slice blocks final",
     sealed(review_slices=slices(11) + [{"name": "slice-x",
                                         "result": "fail"}]),
     True, ["g5:failing-slice-blocks-final"]),
    ("pending slice does not count",
     sealed(reviewers=10,
            review_slices=slices(10) + [{"name": "slice-x",
                                         "result": "pending"}]),
     True, ["g5:final-needs-11-passing-slices"]),
    ("duplicate slice names rejected",
     draft(reviewers=1, review_slices=[{"name": "a", "result": "pass"},
                                       {"name": " A ", "result": "pass"}]),
     False, ["g5:slice-names-duplicated"]),
    ("slice without name rejected",
     draft(review_slices=[{"result": "pass"}]), False,
     ["g5:slice-name-missing", "g5:reviewers-mismatch-passing-slices",
      "g5:reviewers-below-1"]),
    ("slice bad result rejected",
     draft(review_slices=[{"name": "a", "result": "ok"}]), False,
     ["g5:slice-result-not-allowlisted",
      "g5:reviewers-mismatch-passing-slices", "g5:reviewers-below-1"]),
    ("bare count without slices rejected (count != passing)",
     draft(reviewers=11, review_slices=slices(1)), False,
     ["g5:reviewers-mismatch-passing-slices"]),
    ("reviewers bool rejected", draft(reviewers=True), False,
     ["g5:reviewers-not-int"]),
    ("draft 0 slices fails", draft(reviewers=0, review_slices=[]), False,
     ["missing:review_slices"]),
    # Decision enum/text/identity/date.
    ("decision free text rejected",
     draft(decision="approved by king"), False, ["decision:not-a-dict"]),
    ("decision bad value rejected",
     draft(decision={**DEC, "value": "maybe"}), False,
     ["decision:value-not-allowlisted"]),
    ("decision missing text", draft(decision={**DEC, "text": " "}), False,
     ["decision:text-missing"]),
    ("decision missing identity", draft(decision={**DEC, "by": ""}), False,
     ["decision:identity-missing"]),
    ("decision bad date", draft(decision={**DEC, "date": "21/12/2026"}),
     False, ["decision:date-invalid"]),
    ("decision future date",
     draft(decision={**DEC, "date": "2999-01-01"}), False,
     ["decision:date-invalid"]),
    ("public with pending decision fails",
     sealed(decision={**DEC, "value": "pending"}), True,
     ["decision:approved-required-for-public"]),
    ("excluded with pending decision fails",
     final("excluded_after_king_opinion", 11,
           decision={**DEC, "value": "pending"}), False,
     ["decision:approved-required-for-exclusion"]),
    ("verified with pending decision fails",
     final("verified", 11, decision={**DEC, "value": "pending"}), False,
     ["decision:approved-required-for-final"]),
    ("rejected decision with verified status conflicts",
     final("verified", 11, decision={**DEC, "value": "rejected"}), False,
     ["decision:approved-required-for-final",
      "decision:rejected-status-conflict"]),
    ("rejected decision pending draft passes",
     draft(decision={**DEC, "value": "rejected"}), False, []),
    ("decision by owner on final fails",
     sealed(decision={**DEC, "by": " Responsible-User-A "}), True,
     ["decision:by-is-owner"]),
    # Status allowlist synonyms still rejected.
    ("synonym excluded", draft(status="Excluded"), False,
     ["status:not-allowlisted"]),
    ("synonym out_of_scope", draft(status="OUT_OF_SCOPE"), False,
     ["status:not-allowlisted"]),
    ("Arabic synonym مستبعد", draft(status="مستبعد"), False,
     ["status:not-allowlisted"]),
    ("Arabic diacritic synonym مُستبعَد", draft(status="مُستبعَد"), False,
     ["status:not-allowlisted"]),
    # Inspection enum + evidence.
    ("inspection free text rejected",
     draft(inspection={**INSP, "test": "done"}), False,
     ["inspection:not-a-dict:test"]),
    ("inspection bad enum",
     draft(inspection={**INSP, "test": {"status": "done",
                                        "evidence": "x"}}), False,
     ["inspection:value-not-allowlisted:test"]),
    ("inspection missing evidence",
     draft(inspection={**INSP, "test": {"status": "inspected",
                                        "evidence": " "}}), False,
     ["inspection:evidence-missing:test"]),
    ("uninspected pending passes", draft(inspection=UNINSP), False, []),
    ("uninspected verified fails",
     final("verified", 11, inspection=UNINSP), False,
     ["inspection:uninspected-not-pending"]),
    ("uninspected public fails", sealed(inspection=UNINSP), True,
     ["inspection:uninspected-not-pending"]),
    # License: known id or idea-only; restricted rejected.
    ("license free text rejected", draft(license="MIT"), False,
     ["license:not-a-dict"]),
    ("license unknown identifier",
     draft(license={"id": "FooBar-1.0"}), False,
     ["license:unknown-identifier"]),
    ("license BUSL id rejected", draft(license={"id": "BUSL-1.1"}), False,
     ["license:unknown-identifier"]),
    ("license BUSL stated without idea-only",
     draft(license={"stated": "BUSL-1.1"}), False,
     ["license:restricted-without-idea-only"]),
    ("license BUSL idea-only passes",
     draft(license={"idea_only": True, "stated": "BUSL-1.1 مقيد"}),
     False, []),
    ("license CC-BY-NC stated rejected",
     draft(license={"stated": "CC-BY-NC-4.0"}), False,
     ["license:restricted-without-idea-only"]),
    ("license CC BY ND separators rejected",
     draft(license={"stated": "CC_BY_ND_4.0"}), False,
     ["license:restricted-without-idea-only"]),
    ("license all rights reserved rejected",
     draft(license={"stated": "All Rights Reserved"}), False,
     ["license:restricted-without-idea-only"]),
    ("license حقوق محفوظة rejected",
     draft(license={"stated": "جميع الحقوق محفوظة"}), False,
     ["license:restricted-without-idea-only"]),
    ("license حقوق with diacritics/tatweel rejected",
     draft(license={"stated": "حُقُوقٌ مَحْفُوظَة"}), False,
     ["license:restricted-without-idea-only"]),
    ("license غير موثق with tatweel rejected",
     draft(license={"stated": "غير موثـــق"}), False,
     ["license:restricted-without-idea-only"]),
    ("license مجهول rejected", draft(license={"stated": "مجهول"}), False,
     ["license:restricted-without-idea-only"]),
    ("license closed rejected", draft(license={"stated": "closed source"}),
     False, ["license:restricted-without-idea-only"]),
    ("license no-license rejected",
     draft(license={"stated": "no-license"}), False,
     ["license:restricted-without-idea-only"]),
    ("license UNLICENSED rejected",
     draft(license={"stated": "UNLICENSED"}), False,
     ["license:restricted-without-idea-only"]),
    ("license unknown rejected", draft(license={"stated": "unknown"}),
     False, ["license:restricted-without-idea-only"]),
    ("no false positive: MIT not unknown",
     draft(license={"id": "MIT", "stated": "MIT (not unknown)"}), False, []),
    ("no false positive: MIT stated not unknown",
     draft(license={"stated": "MIT"}), False, []),
    ("license alias apache_2.0 passes",
     draft(license={"id": "apache_2.0"}), False, []),
    ("license restricted stated beside known id rejected",
     draft(license={"id": "MIT", "stated": "actually BUSL-1.1"}), False,
     ["license:restricted-without-idea-only"]),
    # Wave-3 glued / zero-width escapes beside a known identifier.
    ("escape BUSL1.1 glued beside MIT",
     draft(license={"id": "MIT", "stated": "MIT BUSL1.1"}), False,
     ["license:restricted-without-idea-only"]),
    ("escape zero-width B\\u200bUSL-1.1 beside MIT",
     draft(license={"id": "MIT", "stated": "MIT B\u200bUSL-1.1"}),
     False, ["license:restricted-without-idea-only"]),
    ("escape CC-BY-NC4.0 glued beside MIT",
     draft(license={"id": "MIT", "stated": "MIT CC-BY-NC4.0"}), False,
     ["license:restricted-without-idea-only"]),
    ("escape allrightsreserved glued beside MIT",
     draft(license={"id": "MIT", "stated": "MIT allrightsreserved"}),
     False, ["license:restricted-without-idea-only"]),
    ("escape rights reserved beside MIT",
     draft(license={"id": "MIT", "stated": "MIT rights reserved"}),
     False, ["license:restricted-without-idea-only"]),
    ("escape closed beside MIT",
     draft(license={"id": "MIT", "stated": "MIT closed"}), False,
     ["license:restricted-without-idea-only"]),
    ("escape حقوقمحفوظة glued beside MIT",
     draft(license={"id": "MIT", "stated": "MIT حقوقمحفوظة"}), False,
     ["license:restricted-without-idea-only"]),
    ("escape غيرموثق glued beside MIT",
     draft(license={"id": "MIT", "stated": "MIT غيرموثق"}), False,
     ["license:restricted-without-idea-only"]),
    ("escape zero-width unk\\u200bnown beside MIT",
     draft(license={"id": "MIT", "stated": "MIT unk\u200bnown"}),
     False, ["license:restricted-without-idea-only"]),
    ("escape license: none beside MIT",
     draft(license={"id": "MIT", "stated": "MIT license: none"}), False,
     ["license:restricted-without-idea-only"]),
    ("escape MITclosed one token",
     draft(license={"id": "MIT", "stated": "MITclosed"}), False,
     ["license:restricted-without-idea-only"]),
    ("escape restricted in extra license field",
     draft(license={"id": "MIT", "stated": "MIT", "note": "BUSL1.1"}),
     False, ["license:restricted-without-idea-only"]),
    ("escape glued restricted idea-only passes",
     draft(license={"idea_only": True, "stated": "BUSL1.1 مقيد"}),
     False, []),
    ("no false positive: Nonetheless MIT",
     draft(license={"id": "MIT", "stated": "Nonetheless MIT"}), False, []),
    ("no false positive: MIT not closed",
     draft(license={"id": "MIT", "stated": "MIT (not closed)"}), False, []),
    ("no false positive: MIT enclosed license text",
     draft(license={"id": "MIT", "stated": "MIT, enclosed license text"}),
     False, []),
    ("no false positive: Unlicense id",
     draft(license={"id": "Unlicense", "stated": "Unlicense"}), False, []),
    ("zero-width inside known id normalized",
     draft(license={"id": "M\u200bIT", "stated": "MIT"}), False, []),
    ("idea-only without stated text",
     draft(license={"idea_only": True}), False,
     ["license:idea-only-needs-stated-text"]),
    ("idea_only non-bool", draft(license={"id": "MIT", "idea_only": "yes"}),
     False, ["license:idea-only-not-bool"]),
    # Source URL hardening.
    ("source http rejected", draft(source="http://example.com/x"), False,
     ["g3:source-not-https-url"]),
    ("source IPv4 rejected", draft(source="https://93.184.216.34/x"),
     False, ["g3:source-not-https-url"]),
    ("source IPv6 rejected", draft(source="https://[2606:2800:21f:cb07::]/x"),
     False, ["g3:source-not-https-url"]),
    ("source embedded credentials rejected",
     draft(source="https://user:pass@example.com/x"), False,
     ["g3:source-not-https-url"]),
    ("source misleading @ rejected",
     draft(source="https://example.com@evil.example/x"), False,
     ["g3:source-not-https-url"]),
    ("source encoded @ in netloc rejected",
     draft(source="https://example.com%40evil.example/x"), False,
     ["g3:source-not-https-url"]),
    ("source backslash rejected",
     draft(source="https://example.com\\@evil.example/x"), False,
     ["g3:source-not-https-url"]),
    ("source localhost rejected", draft(source="https://localhost/x"),
     False, ["g3:source-not-https-url"]),
    # Allowlist approver independence.
    ("allowlist approver is owner rejected",
     sealed(allowlist_approved_by="responsible-user-a"), True,
     ["g1:allowlist-approver-is-owner"]),
    ("final without allowlist approver",
     final("verified", 11, allowlist_approved_by=""), False,
     ["g1:allowlist-approver-required"]),
    ("allowlist empty", draft(allowlist=[]), False, ["missing:allowlist"]),
    # Severity independent approval.
    ("severity classifier == approver",
     draft(severity_review={"classified_by": "b", "approved_by": " B "}),
     False, ["severity:review-not-independent"]),
    ("severity approver is owner",
     draft(severity_review={"classified_by": "b",
                            "approved_by": "responsible-user-a"}), False,
     ["severity:approver-is-owner"]),
    ("severity review missing identity",
     draft(severity_review={"classified_by": "b"}), False,
     ["severity:review-identity-missing"]),
    ("unknown severity", draft(severity="whatever"), False,
     ["severity:unknown"]),
    # Counts / hash / shapes / NaN.
    ("numerator bool", draft(numerator=True), False, ["g3:counts-not-int"]),
    ("numerator NaN rejected", {**draft(), "numerator": float("nan")},
     False, ["entry:nan-or-infinity"]),
    ("extra field Infinity rejected",
     {**draft(), "extra": math.inf}, False, ["entry:nan-or-infinity"]),
    ("numerator over denominator", draft(numerator=2000), False,
     ["g3:counts-without-valid-denominator"]),
    ("entry list", ["x"], False, ["entry:not-a-dict"]),
    ("entry None", None, False, ["entry:not-a-dict"]),
    ("prev_hash genesis word", draft(prev_hash="genesis"), False,
     ["g3:prev-hash-not-sha256"]),
    ("tampered hash", {**sealed(), "error": "edited"}, False,
     ["g3:audit-hash-mismatch"]),
    ("missing hash", {k: v for k, v in draft().items() if k != "hash"},
     False, ["g3:audit-hash-missing"]),
    ("thin rollback", draft(rollback_plan="undo"), False,
     ["g2:rollback-plan-too-thin"]),
    ("missing impact", {k: v for k, v in draft().items() if k != "impact"},
     False, ["missing:impact"]),
    # Wave-3 deep / cyclic / oversized: problems, never raises.
    ("deep nesting 5000 rejected not raised", deep_entry(), False,
     ["entry:too-deep"]),
    ("cyclic entry rejected not raised", cyclic_entry(), False,
     ["entry:cyclic"]),
    ("oversized node count rejected",
     {**draft(), "extra": list(range(30000))}, False, ["entry:too-large"]),
    ("oversized text rejected",
     {**draft(), "extra": "x" * 1000001}, False, ["entry:too-large"]),
    ("NaN at depth 30 rejected iteratively", nan_deep_entry(), False,
     ["entry:nan-or-infinity"]),
]

JSON_CASES = [
    ("invalid JSON", "{not json", False, ["json:invalid:JSONDecodeError"]),
    ("JSON NaN constant rejected",
     json.dumps(draft()).replace('"numerator": 80', '"numerator": NaN'),
     False, ["json:invalid:ValueError"]),
    ("JSON Infinity constant rejected",
     json.dumps(draft()).replace('"numerator": 80',
                                 '"numerator": Infinity'),
     False, ["json:invalid:ValueError"]),
    ("JSON duplicate keys rejected", '{"id": "a", "id": "b"}', False,
     ["json:invalid:ValueError"]),
    ("JSON list", "[1, 2]", False, ["entry:not-a-dict"]),
    ("JSON valid public passes", json.dumps(sealed(), ensure_ascii=False),
     True, []),
    ("JSON non-text", 123, False, ["json:not-text"]),
    ("JSON deep nesting rejected not raised",
     '{"a":' * 5000 + "1" + "}" * 5000, False, ["entry:too-deep"]),
    # Python 3.11+ C JSON parser handles deep nesting without RecursionError;
    # skip json:too-deep check on those versions — entry:too-deep still applies.
    ("JSON parser-deep nesting rejected not raised",
     '{"a":' * 50000 + "1" + "}" * 50000, False,
     "TOO-DEEP"),  # accept either entry:too-deep or json:too-deep
    ("JSON oversized rejected", " " * 1000001, False, ["json:too-large"]),
    ("JSON invalid bytes rejected not raised", b"\xff\xfe{", False,
     ["json:invalid:UnicodeDecodeError"]),
]

if __name__ == "__main__":
    passed = 0
    total = len(CASES) + len(JSON_CASES)
    for name, entry, public, expected in CASES:
        got = validate(entry, public=public)
        ok = got == expected
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'} {name}: {got}")
    for name, text, public, expected in JSON_CASES:
        got = validate_json(text, public=public)
        # TOO-DEEP sentinel: accept either entry:too-deep or json:too-deep
        # (behavior varies by Python version and C extension build)
        if expected == "TOO-DEEP":
            ok = bool(got) and all("too-deep" in e for e in got)
        else:
            ok = got == expected
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'} {name}: {got}")
    print(f"{passed}/{total}")
    raise SystemExit(0 if passed == total else 1)
