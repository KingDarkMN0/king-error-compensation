# validators.py — v1.17.0 type-hints, KingDarkMN 🧛
# Standard library only. No network, no writes.
# Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation

from __future__ import annotations


def cap_problems(problems: list[str]) -> list[str]:
    if len(problems) <= 100:
        return problems
    return problems[:100] + [f"problems_truncated_total_{len(problems)}"]


def is_hash(value) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(c in "0123456789abcdef" for c in value)
        and value == value.lower()
    )


def flag(
    record,
    key,
    problems: list[str],
    danger: bool = False,
    report_missing: bool = False,
) -> bool:
    value = record.get(key)
    if value is None:
        if danger and report_missing:
            problems.append(f"{key}_missing")
            return True
        if danger and not report_missing:
            return False
        return False
    if value is False:
        return False
    if value is True:
        return True
    problems.append(f"{key}_not_bool")
    return danger


def count_field(record, key, problems: list[str]) -> int | None:
    value = record.get(key)
    if type(value) is not int or not (0 <= value <= 1000000):
        problems.append(f"{key}_not_a_count")
        return None
    return value