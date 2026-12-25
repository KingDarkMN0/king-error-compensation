# constants.py — v1.17.0 type-hints, KingDarkMN 🧛
# Standard library only. No network, no writes.
# Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation

HEX_CHARS: str = "0123456789abcdef"
GENESIS_PREV_HASH: str = "0" * 64
HASH_LENGTH: int = 64
REQUIRED_REVIEWERS: dict[str, int] = {"critical": 11, "high": 11, "medium": 5, "low": 3}
CLOSURE_STAGES: tuple[str, ...] = ("admit", "document", "compensate", "verify")
SEVERITIES: frozenset[str] = frozenset({"critical", "high", "medium", "low"})
MAX_ITEMS: int = 10000
MAX_SUB_ITEMS: int = 1000
MAX_TEXT_LONG: int = 2000
MAX_TEXT_SHORT: int = 200