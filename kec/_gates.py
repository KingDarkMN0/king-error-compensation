"""
kec/_gates.py — imports all KEC gate modules in one place (v3.0.0).

> Safety note: All gates are stdlib-only. No network calls, no data transmitted,
> no automatic execution. Human review required for P1 decisions. — KingDarkMN 🧛

Usage:
    from kec._gates import governance_gate, debrief_gate, evidence_gate
    from kec._gates import replay_gate, verify_gate

This module re-exports the five gate modules from the top-level package so
library consumers can access them under the ``kec`` namespace without knowing
the original file names.
"""

# ── Safety banner ──────────────────────────────────────────────────────────────
# Stdlib only. No third-party dependencies. Nothing runs automatically.
# — KingDarkMN 🧛
# ──────────────────────────────────────────────────────────────────────────────

from __future__ import annotations

# Primary gates (shape validators — read-only, no network, no writes)
try:
    from kec import _detector as detector_gate
    from kec import _fixer as fixer_gate
    from kec import _viewer as viewer_gate
    from kec import _validator as validator_gate
except ImportError as _e:  # pragma: no cover
    raise ImportError(
        f"kec sub-module import failed: {_e}. "
        "Ensure the kec package is correctly installed."
    ) from _e

__all__ = [
    "detector_gate",
    "fixer_gate",
    "viewer_gate",
    "validator_gate",
]
