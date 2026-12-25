# test_verify_gate.py — isolated test, KingDarkMN 🧛
# Dummy data only. No network, no writes. Run: python3 test_verify_gate.py
import verify_gate as g

passed = failed = 0


def check(name, condition):
    global passed, failed
    if condition:
        passed += 1
    else:
        failed += 1
        print("FAIL", name)


def has(problems, fragment):
    return any(fragment in p for p in problems)


cred = {"checked_registered": True, "requested_new": False,
        "account_match": True, "read_before_write": True,
        "read_after_write": True, "unknown_outcome_repeated": False,
        "secret_in_public_text": False}
check("credential clean", g.check_credential_and_write(cred) == [])
check("credential not dict", g.check_credential_and_write(None) ==
      ["credential_record_not_a_dict"])
bad = dict(cred, checked_registered=False, requested_new=True)
check("new before check flagged",
      has(g.check_credential_and_write(bad), "before_checking_registered"))
bad = dict(cred, unknown_outcome_repeated=True)
check("unknown repeat flagged",
      has(g.check_credential_and_write(bad), "unknown_outcome"))
bad = dict(cred, read_after_write=False)
check("read after missing", has(g.check_credential_and_write(bad),
                                "read_after_write_missing"))
bad = dict(cred, account_match="yes")
check("non-bool account", has(g.check_credential_and_write(bad),
                              "account_match_not_bool"))
bad = dict(cred, secret_in_public_text=1)
check("secret danger non-bool",
      "secret_in_public_text" in g.check_credential_and_write(bad)
      and "secret_in_public_text_not_bool"
      in g.check_credential_and_write(bad))

stages = [{"name": n, "done": True, "evidence": "proof " + n}
          for n in g.STAGES]
check("stages clean", g.check_stages(stages) == [])
check("stages not list", g.check_stages("x") == ["stages_not_a_list"])
check("stages empty missing", has(g.check_stages([]), "stage_admit_missing"))
bad = [dict(s) for s in stages]
bad[1]["done"] = False
check("done before predecessor",
      has(g.check_stages(bad), "done_before_predecessor"))
bad = [dict(s) for s in stages]
bad[2]["evidence"] = "  "
check("evidence missing", has(g.check_stages(bad), "evidence_missing"))
bad = list(reversed([dict(s) for s in stages]))
check("out of order", has(g.check_stages(bad), "out_of_order"))
bad = [dict(s) for s in stages] + [dict(stages[0])]
check("duplicated stage", has(g.check_stages(bad), "duplicated"))
bad = [dict(s) for s in stages]
bad[0]["name"] = "publish"
check("unknown stage", has(g.check_stages(bad), "name_unknown"))
check("non-dict stage", has(g.check_stages([7]), "not_a_dict"))

tests = [{"name": "ledger keeps every entry", "assertions": 3,
          "skipped": False, "only": False, "real_timer": False},
         {"name": "closure needs verification evidence", "assertions": 1,
          "skipped": False, "only": False, "real_timer": False}]
check("regression clean", g.check_regression_tests(tests) == [])
check("regression empty", g.check_regression_tests([]) ==
      ["regression_tests_empty"])
check("regression not list", g.check_regression_tests(None) ==
      ["regression_tests_not_a_list"])
bad = [dict(tests[0], skipped=True)]
check("skipped flagged", has(g.check_regression_tests(bad), "skipped"))
bad = [dict(tests[0], only=1)]
check("only danger", has(g.check_regression_tests(bad), "only_focus"))
bad = [dict(tests[0], assertions=0)]
check("no assertions", has(g.check_regression_tests(bad), "no_assertions"))
bad = [dict(tests[0], assertions=True)]
check("bool assertions", has(g.check_regression_tests(bad),
                             "assertions_not_a_count"))
bad = [dict(tests[0], name="x")]
check("name not descriptive", has(g.check_regression_tests(bad),
                                  "name_not_descriptive"))
bad = [dict(tests[0]), dict(tests[0])]
check("name duplicated", has(g.check_regression_tests(bad), "duplicated"))
bad = [dict(tests[0], real_timer=True)]
check("real timer", has(g.check_regression_tests(bad), "real_timer"))

ba = {"before_hash": "a" * 64, "after_hash": "b" * 64,
      "diff_approved": True, "approver": "owner", "auto_approved": False}
check("before after clean", g.check_before_after(ba) == [])
check("same hash no approval needed",
      g.check_before_after({"before_hash": "a" * 64,
                            "after_hash": "a" * 64,
                            "auto_approved": False}) == [])
bad = dict(ba, diff_approved=False)
check("diff not approved", has(g.check_before_after(bad),
                               "diff_not_approved"))
bad = dict(ba, approver="")
check("approver missing", has(g.check_before_after(bad), "approver_missing"))
bad = dict(ba, before_hash="Z" * 64)
check("hash malformed", has(g.check_before_after(bad), "malformed"))
bad = dict(ba, auto_approved=True)
check("auto approved", has(g.check_before_after(bad), "auto_approved"))
check("before after not dict", g.check_before_after(7) ==
      ["before_after_not_a_dict"])

supp = [{"rule_id": "R1", "justification": "known false positive",
         "expiry": "2027-01-01", "severity": 40},
        {"rule_id": "R2", "justification": "accepted with owner approval",
         "expiry": "2027-06-01", "severity": 90}]
check("suppressions clean", g.check_suppressions(supp, 12) == [])
check("suppressions empty ok", g.check_suppressions([], 0) == [])
bad = [dict(supp[0], justification="")]
check("justification missing", has(g.check_suppressions(bad),
                                   "justification_missing"))
bad = [dict(supp[0], expiry=None)]
check("expiry missing", has(g.check_suppressions(bad), "expiry_missing"))
bad = [dict(supp[0], rule_id=" ")]
check("rule id missing", has(g.check_suppressions(bad), "rule_id_missing"))
bad = [dict(supp[0], severity=101)]
check("severity range", has(g.check_suppressions(bad), "out_of_range"))
bad = [dict(supp[0], severity=True)]
check("severity bool rejected", has(g.check_suppressions(bad),
                                    "out_of_range"))
check("baseline bad", has(g.check_suppressions([], -1), "baseline"))
check("worst severity", g.worst_severity(supp) == 90)
check("worst empty", g.worst_severity([]) is None)
check("worst not list", g.worst_severity("x") is None)
check("worst ignores junk",
      g.worst_severity([{"severity": "high"}, {"severity": 5}]) == 5)

deps = [{"name": "lib-a", "license": "MIT", "vulnerabilities": 0,
         "auto_fixed": False},
        {"name": "lib-b", "license": None,
         "license_unknown_disclosed": True, "vulnerabilities": 2,
         "auto_fixed": False}]
check("dependencies clean", g.check_dependencies(deps) == [])
check("dependencies empty ok", g.check_dependencies([]) == [])
bad = [dict(deps[1], license_unknown_disclosed=False)]
check("license undisclosed", has(g.check_dependencies(bad), "undisclosed"))
bad = [dict(deps[0], auto_fixed=True)]
check("auto fixed flagged", has(g.check_dependencies(bad), "auto_fixed"))
bad = [dict(deps[0], vulnerabilities=-1)]
check("vuln count", has(g.check_dependencies(bad),
                        "vulnerabilities_not_a_count"))
bad = [dict(deps[0], name="")]
check("dep name missing", has(g.check_dependencies(bad), "name_missing"))
check("deps not list", g.check_dependencies(None) ==
      ["dependencies_not_a_list"])

check("i18n clean", g.check_i18n_parity(["{name}", "{count}"],
                                         ["{count}", "{name}"],
                                         True, True) == [])
check("i18n parity broken",
      has(g.check_i18n_parity(["{name}"], ["{name}", "{x}"]),
          "parity_broken"))
check("i18n ai label missing",
      has(g.check_i18n_parity([], [], True, False), "ai_label_missing"))
check("i18n human no label ok", g.check_i18n_parity([], [], False, False)
      == [])
check("i18n not list", has(g.check_i18n_parity("x", []), "not_a_list"))
check("i18n non-text", has(g.check_i18n_parity([7], [7]), "not_text"))
check("i18n ai flag type", has(g.check_i18n_parity([], [], "yes"),
                               "ai_translated_not_bool"))

record = {"credential": cred, "stages": stages, "regression_tests": tests,
          "before_after": ba, "suppressions": supp, "baseline_count": 12,
          "dependencies": deps,
          "i18n": {"source_placeholders": ["{name}"],
                   "target_placeholders": ["{name}"],
                   "ai_translated": True, "ai_label": True},
          "closed": True}
check("closure clean", g.check_closure(record) == [])
check("closure not dict", g.check_closure(None) ==
      ["closure_record_not_a_dict"])
bad = dict(record, regression_tests=[])
check("closed with problems",
      has(g.check_closure(bad), "closed_with_open_problems"))
bad = dict(record, closed=False, regression_tests=[])
open_problems = g.check_closure(bad)
check("open with problems no closure flag",
      open_problems != []
      and not has(open_problems, "closed_with_open_problems"))
check("version", g.VERSION == "1.14.0")
capped = g.check_stages([{}] * 500)
check("problems capped", len(capped) == 101
      and capped[-1].startswith("problems_truncated_total_"))

# --- review wave fixes: closure completeness and boundary branches ---
undone = [dict(s, done=False, evidence="") for s in stages]
check("undone stages shape ok", g.check_stages(undone) == [])
bad = dict(record, stages=undone)
check("closed undone stages flagged",
      has(g.check_closure(bad), "not_done_at_closure"))
check("closed problem first",
      g.check_closure(bad)[0] == "closed_with_open_problems")
bad = dict(cred)
del bad["secret_in_public_text"]
check("danger flag missing explicit",
      has(g.check_credential_and_write(bad), "secret_in_public_text_missing"))
bad = dict(cred, read_before_write=False)
check("read before missing", has(g.check_credential_and_write(bad),
                                 "read_before_write_missing"))
bad = dict(cred, account_match=False)
check("account mismatch", has(g.check_credential_and_write(bad),
                              "account_match_not_confirmed"))
check("credential empty record", g.check_credential_and_write({}) != [])
bad = [dict(s, evidence="\u200b") for s in stages]
check("invisible evidence rejected", has(g.check_stages(bad),
                                         "evidence_missing"))
check("stages too many", g.check_stages([{}] * 10001) ==
      ["stages_too_many"])
check("regression too many", g.check_regression_tests([{}] * 10001) ==
      ["regression_tests_too_many"])
check("regression non-dict", has(g.check_regression_tests([7]),
                                 "not_a_dict"))
bad = [dict(tests[0]), dict(tests[0], name="ledger  keeps   every entry")]
check("name dup whitespace", has(g.check_regression_tests(bad),
                                 "duplicated"))
bad = [dict(tests[0], assertions=10 ** 9)]
check("assertions capped", has(g.check_regression_tests(bad),
                               "assertions_not_a_count"))
bad = dict(ba, after_hash="B" * 64)
check("after hash uppercase malformed",
      has(g.check_before_after(bad), "after_hash_malformed"))
bad = dict(ba, diff_approved="yes")
check("diff approved non-bool", has(g.check_before_after(bad),
                                    "diff_approved_not_bool"))
check("suppressions not list", has(g.check_suppressions("x"),
                                   "suppressions_not_a_list"))
check("suppressions too many", has(g.check_suppressions([{}] * 10001),
                                   "suppressions_too_many"))
check("suppression non-dict", has(g.check_suppressions([7], 1),
                                  "not_a_dict"))
bad = [dict(supp[0], expiry="never")]
check("expiry not iso", has(g.check_suppressions(bad, 1),
                            "expiry_not_iso_date"))
bad = [dict(supp[0], expiry="2000-01-01")]
check("expiry passed", has(g.check_suppressions(bad, 1, "2026-12-25"),
                           "expiry_passed"))
check("expiry future ok", g.check_suppressions(supp, 12, "2026-12-25")
      == [])
check("baseline smaller", has(g.check_suppressions(supp, 1),
                              "baseline_smaller"))
bad = [dict(supp[0], severity=-1)]
check("severity negative", has(g.check_suppressions(bad, 1),
                               "out_of_range"))
bad = [dict(supp[0], severity=float("nan"))]
check("severity nan", has(g.check_suppressions(bad, 1), "out_of_range"))
check("worst over cap none",
      g.worst_severity([{"severity": 1}] * 10000
                       + [{"severity": 100}]) is None)
check("dependencies too many", has(g.check_dependencies([{}] * 10001),
                                   "dependencies_too_many"))
check("dependency non-dict", has(g.check_dependencies([7]), "not_a_dict"))
bad = [dict(deps[0]), dict(deps[0])]
check("dependency dup", has(g.check_dependencies(bad), "duplicated"))
bad = [dict(deps[0], license="unknown",
            license_unknown_disclosed=False)]
check("license unknown word", has(g.check_dependencies(bad),
                                  "undisclosed"))
check("i18n target not list", has(g.check_i18n_parity([], "x"),
                                  "target_placeholders_not_a_list"))
check("i18n dup placeholder parity",
      has(g.check_i18n_parity(["{a}", "{a}"], ["{a}"]), "parity_broken"))
check("i18n ai label type", has(g.check_i18n_parity([], [], False, "yes"),
                                "ai_label_not_bool"))
bad = dict(record, i18n="x")
check("closure i18n not dict", has(g.check_closure(bad), "i18n_not_a_dict"))
bad = dict(record, closed="yes")
check("closed non-bool", has(g.check_closure(bad), "closed_not_bool"))
check("tuple stages accepted", g.check_stages(tuple(stages)) == [])

print(f"{passed}/{passed + failed}")
raise SystemExit(0 if failed == 0 else 1)
