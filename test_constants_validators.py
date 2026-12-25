"""test_constants_validators.py — 12 isolated tests for constants.py and validators.py.
KingDarkMN 🧛 v1.17.0 — stdlib only, no network, no writes.
Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation
"""
from __future__ import annotations
import sys

# ─── import modules under test ────────────────────────────────────────────────────────
import constants as C
import validators as V

cases = []

def case(fn):
    """Register a named test case."""
    cases.append((fn.__name__, fn))

# ═══════════════════════════════════════════════════════
# Constants tests (1–6)
# ═══════════════════════════════════════════════════════

@case
def test_01_hex_chars_has_all_lowercase_hex():
    """ثوابت hex تحتوي على 16 حرفاً صغيرة فقط. HEX_CHARS = exactly 16 lowercase hex chars."""
    assert len(C.HEX_CHARS) == 16
    assert all(c.islower() or c.isdigit() for c in C.HEX_CHARS)
    assert "a" in C.HEX_CHARS and "f" in C.HEX_CHARS
    assert "A" not in C.HEX_CHARS  # uppercase excluded

@case
def test_02_genesis_prev_hash_is_64_zeros():
    """البصمة الأولى 64 صفراً. GENESIS_PREV_HASH is exactly 64 zero chars."""
    assert C.GENESIS_PREV_HASH == "0" * 64
    assert len(C.GENESIS_PREV_HASH) == C.HASH_LENGTH

@case
def test_03_required_reviewers_quorum():
    """نصاب 11 لحرجة/عالية، 5 لمتوسطة، 3 لمنخفضة. Quorum by severity: 11/11/5/3."""
    assert C.REQUIRED_REVIEWERS["critical"] == 11
    assert C.REQUIRED_REVIEWERS["high"] == 11
    assert C.REQUIRED_REVIEWERS["medium"] == 5
    assert C.REQUIRED_REVIEWERS["low"] == 3

@case
def test_04_closure_stages_ordered():
    """مراحل الإغلاق بالترتيب الصحيح. CLOSURE_STAGES order: admit, document, compensate, verify."""
    assert C.CLOSURE_STAGES == ("admit", "document", "compensate", "verify")
    assert len(C.CLOSURE_STAGES) == 4

@case
def test_05_severities_set_contains_four():
    """مجموعة الخطورة تحتوي أربعة عناصر. SEVERITIES contains exactly critical/high/medium/low."""
    assert C.SEVERITIES == frozenset({"critical", "high", "medium", "low"})

@case
def test_06_max_items_larger_than_max_sub():
    """حد العناصر أكبر من حد العناصر الفرعية. MAX_ITEMS (10000) > MAX_SUB_ITEMS (1000)."""
    assert C.MAX_ITEMS > C.MAX_SUB_ITEMS
    assert C.MAX_TEXT_LONG > C.MAX_TEXT_SHORT

# ═══════════════════════════════════════════════════════
# Validators tests (7–12)
# ═══════════════════════════════════════════════════════

@case
def test_07_cap_problems_truncates_above_limit():
    """تقليم قائمة أكبر من الحد مع إشعار. cap_problems truncates and appends summary."""
    p = ["err"] * 150
    result = V.cap_problems(p)
    assert len(result) == 101  # 100 + 1 summary
    assert result[-1] == "problems_truncated_total_150"
    # Short list unchanged
    short = ["a", "b"]
    assert V.cap_problems(short) is short

@case
def test_08_is_hash_accepts_valid_sha256():
    """فحص بصمة SHA-256 صحيحة. is_hash accepts valid lowercase hex."""
    good = "a" * 64
    assert V.is_hash(good) is True
    assert V.is_hash("A" * 64) is False      # uppercase rejected
    assert V.is_hash("a" * 63) is False       # wrong length
    assert V.is_hash("a" * 65) is False       # too long
    assert V.is_hash("g" * 64) is False       # not hex
    assert V.is_hash(123) is False             # not str

@case
def test_09_flag_strict_boolean_replay_style():
    """فحص علم منطقي صارم — أسلوب بوابة الإعادة. flag: strict bool, replay-gate style."""
    problems: list[str] = []
    r = {"key": True}
    assert V.flag(r, "key", problems) is True
    r2 = {"key": False}
    assert V.flag(r2, "key", problems) is False
    r3 = {}
    assert V.flag(r3, "key", problems, danger=True) is False  # missing, no report_missing
    assert not any("missing" in p for p in problems)
    r4 = {"key": "oops"}
    assert V.flag(r4, "key", problems, danger=True) is True   # non-bool danger = True
    assert "key_not_bool" in problems

@case
def test_10_flag_verify_style_reports_missing_danger():
    """فحص علم — أسلوب بوابة التحقق: الغياب مع danger يُبلغ. flag with report_missing=True appends missing for danger key."""
    problems: list[str] = []
    r = {}
    result = V.flag(r, "approved", problems, danger=True, report_missing=True)
    assert result is True                            # treated as present (dangerous)
    assert "approved_missing" in problems

    # Non-danger key: missing = False, no report
    p2: list[str] = []
    result2 = V.flag({}, "optional", p2, danger=False, report_missing=True)
    assert result2 is False
    assert not p2

@case
def test_11_count_field_validates_range():
    """فحص حقل عدد صحيح مع فحص النطاق. count_field returns int on valid, None on invalid."""
    p: list[str] = []
    assert V.count_field({"n": 5}, "n", p) == 5
    assert not p
    V.count_field({"n": -1}, "n", p)
    assert "n_not_a_count" in p
    p2: list[str] = []
    V.count_field({"n": "x"}, "n", p2)
    assert "n_not_a_count" in p2

@case
def test_12_cap_problems_and_is_hash_used_by_gates():
    """بوابات الإعادة والتحقق تستخدم validators من خلال دوالها الداخلية. Shared helpers produce consistent results across gates."""
    # replay_gate uses _cap which delegates to validators.cap_problems
    import replay_gate as rg
    p101 = ["x"] * 101
    capped = rg._cap(p101)
    assert len(capped) == 101
    assert capped[-1].startswith("problems_truncated")

    # verify_gate._is_hash delegates to validators.is_hash
    import verify_gate as vg
    assert vg._is_hash("b" * 64) is True
    assert vg._is_hash("Z" * 64) is False

# ─── runner ─────────────────────────────────────────────────────────────────────
passed = 0
for name, fn in cases:
    try:
        fn()
        print(f"PASS {name}: {fn.__doc__.split(chr(10))[0].strip()}")
        passed += 1
    except Exception as exc:
        print(f"FAIL {name}: {exc}")

print(f"\n{passed}/{len(cases)}")
raise SystemExit(0 if passed == len(cases) else 1)
