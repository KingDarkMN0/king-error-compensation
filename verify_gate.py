# verify_gate.py — optional shape gate, KingDarkMN 🧛
# Standard library only. No network, no writes, nothing runs it automatically.
# It checks the shape and consistency of a verification-before-closure record:
# credential/write discipline, stage evidence, regression tests, before/after
# approval, static-rule suppressions, dependency reports and i18n parity.
# It never checks the truth of claims. Malformed input is reported as a
# problem, never raised.
# Version: 1.14.0
# Original: https://github.com/KingDarkMN0/king-error-compensation
import datetime
import unicodedata

VERSION = "1.14.0"
_MAX_ITEMS = 10000
_MAX_TEXT = 2000
_HEX = set("0123456789abcdef")
STAGES = ("admit", "document", "compensate", "verify")


def _cap(problems):
    if len(problems) <= 100:
        return problems
    return problems[:100] + [f"problems_truncated_total_{len(problems)}"]


def _text(value):
    """Return NFC-normalized stripped text, or None if not usable text."""
    if type(value) is not str or len(value) > _MAX_TEXT:
        return None
    try:
        value = unicodedata.normalize("NFC", value)
    except (ValueError, TypeError):
        return None
    if len(value) > _MAX_TEXT:
        return None
    value = value.strip()
    if not any(unicodedata.category(c) not in ("Cf", "Cc", "Zl", "Zp")
               for c in value):
        return None
    return value or None


def _flag(record, key, problems, danger=False):
    """Strict boolean flag, exact types only, never calls bool() on input.

    A non-bool is flagged; for a danger flag it counts as present, for an
    approval flag it counts as absent. Either way it is never trusted.
    """
    value = record.get(key)
    if value is None:
        if danger:
            problems.append(f"{key}_missing")
            return True
        return False
    if value is False:
        return False
    if value is True:
        return True
    problems.append(f"{key}_not_bool")
    return danger


def _count(record, key, problems):
    value = record.get(key)
    if type(value) is not int or not 0 <= value <= 1000000:
        problems.append(f"{key}_not_a_count")
        return None
    return value


def _is_hash(value):
    return (type(value) is str and len(value) == 64
            and all(c in _HEX for c in value))


def check_credential_and_write(record):
    """Registered credential checked before asking for a new one; a write of
    unknown outcome is never repeated blindly; read before and after."""
    problems = []
    if type(record) is not dict:
        return ["credential_record_not_a_dict"]
    checked = _flag(record, "checked_registered", problems)
    requested = _flag(record, "requested_new", problems, danger=True)
    if requested and not checked:
        problems.append("new_credential_requested_before_checking_registered")
    if not _flag(record, "account_match", problems):
        problems.append("account_match_not_confirmed")
    if not _flag(record, "read_before_write", problems):
        problems.append("read_before_write_missing")
    if not _flag(record, "read_after_write", problems):
        problems.append("read_after_write_missing")
    if _flag(record, "unknown_outcome_repeated", problems, danger=True):
        problems.append("unknown_outcome_write_repeated")
    if _flag(record, "secret_in_public_text", problems, danger=True):
        problems.append("secret_in_public_text")
    return _cap(problems)


def check_stages(stages):
    """Stages admit -> document -> compensate -> verify, in order, each done
    stage carrying its own evidence; no stage done before its predecessor."""
    problems = []
    if type(stages) not in (list, tuple):
        return ["stages_not_a_list"]
    if len(stages) > _MAX_ITEMS:
        return ["stages_too_many"]
    seen = []
    previous_done = True
    for i, stage in enumerate(stages):
        if type(stage) is not dict:
            problems.append(f"stage_{i}_not_a_dict")
            previous_done = False
            continue
        name = _text(stage.get("name"))
        if name is None or name not in STAGES:
            problems.append(f"stage_{i}_name_unknown")
            previous_done = False
            continue
        if name in seen:
            problems.append(f"stage_{name}_duplicated")
        seen.append(name)
        done = _flag(stage, "done", problems)
        if done and not previous_done:
            problems.append(f"stage_{name}_done_before_predecessor")
        if done and _text(stage.get("evidence")) is None:
            problems.append(f"stage_{name}_evidence_missing")
        previous_done = done
    for name in STAGES:
        if name not in seen:
            problems.append(f"stage_{name}_missing")
    if seen != [s for s in STAGES if s in seen]:
        problems.append("stages_out_of_order")
    return _cap(problems)


def check_regression_tests(tests):
    """Descriptive names, at least one assertion each, and verification never
    hidden behind a skip or an only-focus flag."""
    problems = []
    if type(tests) not in (list, tuple):
        return ["regression_tests_not_a_list"]
    if len(tests) > _MAX_ITEMS:
        return ["regression_tests_too_many"]
    if not tests:
        return ["regression_tests_empty"]
    names = set()
    for i, test in enumerate(tests):
        if type(test) is not dict:
            problems.append(f"test_{i}_not_a_dict")
            continue
        name = _text(test.get("name"))
        if name is None or len(name) < 12 or " " not in name:
            problems.append(f"test_{i}_name_not_descriptive")
        elif " ".join(name.split()) in names:
            problems.append(f"test_{i}_name_duplicated")
        else:
            names.add(" ".join(name.split()))
        assertions = _count(test, "assertions", problems)
        if assertions == 0:
            problems.append(f"test_{i}_no_assertions")
        if _flag(test, "skipped", problems, danger=True):
            problems.append(f"test_{i}_skipped")
        if _flag(test, "only", problems, danger=True):
            problems.append(f"test_{i}_only_focus")
        if _flag(test, "real_timer", problems, danger=True):
            problems.append(f"test_{i}_real_timer")
    return _cap(problems)


def check_before_after(record):
    """Reference before/after fingerprints; any difference needs explicit
    human approval of that exact difference before closure."""
    problems = []
    if type(record) is not dict:
        return ["before_after_not_a_dict"]
    before, after = record.get("before_hash"), record.get("after_hash")
    if not _is_hash(before):
        problems.append("before_hash_malformed")
    if not _is_hash(after):
        problems.append("after_hash_malformed")
    if _is_hash(before) and _is_hash(after) and before != after:
        if not _flag(record, "diff_approved", problems):
            problems.append("diff_not_approved")
        elif _text(record.get("approver")) is None:
            problems.append("diff_approver_missing")
    if _flag(record, "auto_approved", problems, danger=True):
        problems.append("diff_auto_approved")
    return _cap(problems)


def check_suppressions(suppressions, baseline_count=0, today=None):
    """Every static-rule suppression carries a rule id, a written
    justification and an expiry; the known baseline is counted, not hidden,
    and the worst single severity is reported separately from any total."""
    problems = []
    if type(baseline_count) is not int or baseline_count < 0:
        problems.append("baseline_count_not_a_count")
    if type(suppressions) not in (list, tuple):
        return _cap(problems + ["suppressions_not_a_list"])
    if len(suppressions) > _MAX_ITEMS:
        return _cap(problems + ["suppressions_too_many"])
    if type(baseline_count) is int and baseline_count < len(suppressions):
        problems.append("baseline_smaller_than_suppressions")
    today_date = None
    if today is not None:
        try:
            today_date = datetime.date.fromisoformat(today)
            if today_date.isoformat() != today:
                raise ValueError
        except (ValueError, TypeError):
            problems.append("today_not_iso_date")
    for i, item in enumerate(suppressions):
        if type(item) is not dict:
            problems.append(f"suppression_{i}_not_a_dict")
            continue
        if _text(item.get("rule_id")) is None:
            problems.append(f"suppression_{i}_rule_id_missing")
        if _text(item.get("justification")) is None:
            problems.append(f"suppression_{i}_justification_missing")
        expiry = _text(item.get("expiry"))
        if expiry is None:
            problems.append(f"suppression_{i}_expiry_missing")
        else:
            try:
                expiry_date = datetime.date.fromisoformat(expiry)
                if expiry_date.isoformat() != expiry:
                    raise ValueError
            except ValueError:
                problems.append(f"suppression_{i}_expiry_not_iso_date")
            else:
                if today_date is not None and expiry_date < today_date:
                    problems.append(f"suppression_{i}_expiry_passed")
        severity = item.get("severity")
        if type(severity) not in (int, float) or not 0 <= severity <= 100:
            problems.append(f"suppression_{i}_severity_out_of_range")
    return _cap(problems)


def worst_severity(suppressions):
    """Highest single severity, or None when there is nothing usable.
    Never an average: one grave item must not hide inside a mean."""
    worst = None
    if type(suppressions) not in (list, tuple):
        return None
    if len(suppressions) > _MAX_ITEMS:
        return None
    for item in suppressions[:_MAX_ITEMS]:
        if type(item) is dict:
            severity = item.get("severity")
            if type(severity) in (int, float) and 0 <= severity <= 100:
                worst = severity if worst is None else max(worst, severity)
    return worst


def check_dependencies(dependencies):
    """Report-only dependency and license gate: every dependency states its
    license or discloses it unknown, counts are explicit, and no automatic
    fix is applied without review."""
    problems = []
    if type(dependencies) not in (list, tuple):
        return ["dependencies_not_a_list"]
    if len(dependencies) > _MAX_ITEMS:
        return ["dependencies_too_many"]
    dep_names = set()
    for i, dep in enumerate(dependencies):
        if type(dep) is not dict:
            problems.append(f"dependency_{i}_not_a_dict")
            continue
        dep_name = _text(dep.get("name"))
        if dep_name is None:
            problems.append(f"dependency_{i}_name_missing")
        elif dep_name in dep_names:
            problems.append(f"dependency_{i}_name_duplicated")
        else:
            dep_names.add(dep_name)
        license_text = _text(dep.get("license"))
        license_stated = (license_text is not None
                          and license_text.lower() not in ("unknown", "none"))
        unknown_disclosed = _flag(dep, "license_unknown_disclosed", problems)
        if not license_stated and not unknown_disclosed:
            problems.append(f"dependency_{i}_license_undisclosed")
        _count(dep, "vulnerabilities", problems)
        if _flag(dep, "auto_fixed", problems, danger=True):
            problems.append(f"dependency_{i}_auto_fixed")
    return _cap(problems)


def check_i18n_parity(source_placeholders, target_placeholders,
                      ai_translated=False, ai_label=False):
    """Placeholder parity between source and translation, and an AI label
    beside AI-translated text, never stripped."""
    problems = []
    for label, value in (("source", source_placeholders),
                         ("target", target_placeholders)):
        if type(value) not in (list, tuple):
            problems.append(f"{label}_placeholders_not_a_list")
        elif len(value) > _MAX_ITEMS:
            problems.append(f"{label}_placeholders_too_many")
        elif any(_text(v) is None for v in value):
            problems.append(f"{label}_placeholder_not_text")
    if not problems:
        source = sorted(_text(v) for v in source_placeholders)
        target = sorted(_text(v) for v in target_placeholders)
        if source != target:
            problems.append("placeholder_parity_broken")
    if type(ai_label) is not bool:
        problems.append("ai_label_not_bool")
    if type(ai_translated) is not bool:
        problems.append("ai_translated_not_bool")
    elif ai_translated and ai_label is not True:
        problems.append("ai_label_missing")
    return _cap(problems)


def check_closure(record):
    """Whole verification-before-closure record, shape only."""
    if type(record) is not dict:
        return ["closure_record_not_a_dict"]
    problems = []
    problems += check_credential_and_write(record.get("credential"))
    problems += check_stages(record.get("stages"))
    problems += check_regression_tests(record.get("regression_tests"))
    problems += check_before_after(record.get("before_after"))
    problems += check_suppressions(record.get("suppressions"),
                                   record.get("baseline_count", 0),
                                   record.get("today"))
    problems += check_dependencies(record.get("dependencies"))
    i18n = record.get("i18n")
    if type(i18n) is not dict:
        problems.append("i18n_not_a_dict")
    else:
        problems += check_i18n_parity(i18n.get("source_placeholders"),
                                      i18n.get("target_placeholders"),
                                      i18n.get("ai_translated", False),
                                      i18n.get("ai_label", False))
    if _flag(record, "closed", problems):
        stages = record.get("stages")
        if type(stages) in (list, tuple):
            done = {s.get("name") for s in stages
                    if type(s) is dict and s.get("done") is True}
            for name in STAGES:
                if name not in done:
                    problems.append(f"stage_{name}_not_done_at_closure")
        if problems:
            problems.insert(0, "closed_with_open_problems")
    return _cap(problems)
