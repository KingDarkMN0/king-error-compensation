"""plugin_scaffold.py — kec_plugin.json scaffold generator (v2.1.0).

Generates a ready-to-use ``kec_plugin.json`` file with best-practice
example patterns.  Projects drop this file next to their ``ledger.jsonl``
so that ``plugin_loader.py`` can discover and load it automatically.

Original stdlib-only implementation: json, os, sys, argparse — no network,
no writes outside the specified output path.  Ideas in original wording;
no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — template only, not truth (قالب فقط لا حقيقة):
The generated file contains illustrative patterns.  Replace the example
regexes and fixes with patterns that match your project's real log format.
Human review of every pattern is required before use in production.

Usage
-----
::

    python3 plugin_scaffold.py --name myproject --out ./kec_plugin.json
    python3 plugin_scaffold.py --name myproject --out ./kec_plugin.json --mode append
    python3 plugin_scaffold.py --name myproject --out ./kec_plugin.json --force

Options
-------
  --name   Project / plugin name (required)
  --out    Output path for kec_plugin.json (required)
  --mode   merge_mode: prepend | append | replace  (default: prepend)
  --force  Overwrite the output file if it already exists

— KingDarkMN 🧛
"""
from __future__ import annotations

import argparse
import json
import os
import sys

# ---------------------------------------------------------------------------
# Safety banner (بوابة الأمان)
# ---------------------------------------------------------------------------
SAFETY_BANNER = (
    "Safety note: stdlib-only (json, os, sys, argparse), no network; "
    "writes only to the path the user explicitly provides via --out. "
    "Nothing runs automatically.  Human review required for all patterns. "
    "— KingDarkMN \U0001f9db"
)

ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "2.1.0"

# ---------------------------------------------------------------------------
# Template patterns — illustrative best-practice examples
# ---------------------------------------------------------------------------
TEMPLATE_PATTERNS = [
    # --- P1 — project-critical ---
    {
        "priority": "P1",
        "name": "deploy_failed",
        "regex": r"(?i)(deploy(ment)?\s+(fail|error|abort)|rollback\s+trigger"
                 r"|pipeline\s+(crash|aborted)|CI\s+FAIL)",
        "fix": (
            "Halt further deploys immediately; collect the pipeline log; "
            "roll back to the last known-good artifact; "
            "open a P1 incident and notify the team lead."
        ),
    },
    {
        "priority": "P1",
        "name": "queue_overflow",
        "regex": r"(?i)(queue\s+(full|overflow|saturated)|backlog\s+limit\s+exceeded"
                 r"|message\s+queue\s+(error|fail)|broker\s+disconnect)",
        "fix": (
            "Pause message producers; drain or dead-letter the queue; "
            "scale consumers before resuming; "
            "investigate root cause in the broker metrics dashboard."
        ),
    },
    # --- P2 — recoverable with action ---
    {
        "priority": "P2",
        "name": "cache_miss_spike",
        "regex": r"(?i)(cache\s+(miss|cold|evict(ion)?|flush)|memcache\s+error"
                 r"|redis\s+(timeout|unavailable|NOAUTH))",
        "fix": (
            "Verify cache service health; warm up cache with critical keys; "
            "increase TTL or adjust eviction policy; "
            "check Redis AUTH credentials if NOAUTH appears."
        ),
    },
    {
        "priority": "P2",
        "name": "external_api_error",
        "regex": r"(?i)(external\s+api\s+(error|fail|timeout)"
                 r"|upstream\s+(service\s+)?unavailable"
                 r"|bad\s+gateway|502|503\s+service\s+unavailable)",
        "fix": (
            "Implement or extend circuit-breaker for the upstream call; "
            "switch to a fallback endpoint if available; "
            "wait for upstream recovery and monitor status page."
        ),
    },
    {
        "priority": "P2",
        "name": "config_missing",
        "regex": r"(?i)(config(uration)?\s+(not\s+found|missing|invalid)"
                 r"|env(ironment)?\s+var(iable)?\s+not\s+set"
                 r"|missing\s+required\s+config)",
        "fix": (
            "Check that all required environment variables and config files "
            "are present in the deployment environment; "
            "compare against .env.example; "
            "restart the service after providing the missing config."
        ),
    },
    # --- P3 — informational ---
    {
        "priority": "P3",
        "name": "slow_query",
        "regex": r"(?i)(slow\s+query|query\s+took\s+\d+\s*m?s"
                 r"|long\s+running\s+query|explain\s+plan\s+warning"
                 r"|missing\s+index)",
        "fix": (
            "Review the query plan (EXPLAIN ANALYZE); "
            "add or update an index if the full table scan is unnecessary; "
            "cache the result if the data is relatively static."
        ),
    },
    {
        "priority": "P3",
        "name": "retry_succeeded",
        "regex": r"(?i)(retry\s+(succeeded|success|ok)|recovered\s+after\s+retry"
                 r"|attempt\s+\d+\s+succeeded)",
        "fix": (
            "No immediate action required — the retry succeeded. "
            "Track retry frequency over time; "
            "if retries become frequent, investigate the underlying flakiness."
        ),
    },
]


# ---------------------------------------------------------------------------
# Scaffold builder
# ---------------------------------------------------------------------------

def build_scaffold(name: str, merge_mode: str = "prepend") -> dict:
    """Build a scaffold plugin dict for *name* and *merge_mode*.

    بناء قالب إضافة لـ *name* و *merge_mode*.
    """
    valid_modes = {"prepend", "append", "replace"}
    if merge_mode not in valid_modes:
        raise ValueError(
            f"merge_mode must be one of {sorted(valid_modes)}, got '{merge_mode}'"
        )

    return {
        "name": name,
        "version": "1.0.0",
        "description": (
            f"Project-specific error patterns for {name}. "
            f"Generated by plugin_scaffold.py v{VERSION}. "
            "Edit the patterns to match your project's log format."
        ),
        "attribution": f"Generated by plugin_scaffold.py v{VERSION} — {ATTRIBUTION}",
        "merge_mode": merge_mode,
        "patterns": TEMPLATE_PATTERNS,
        "_scaffold_note": (
            "REVIEW BEFORE USE: replace the example regexes and fixes with "
            "patterns that match your project's actual log output. "
            "Human review of every pattern is required. "
            "— KingDarkMN \U0001f9db"
        ),
    }


def write_scaffold(
    scaffold: dict,
    out_path: str,
    force: bool = False,
) -> dict:
    """Serialise *scaffold* to *out_path* as indented JSON.

    كتابة القالب إلى *out_path* بتنسيق JSON منظّم.

    Raises
    ------
    FileExistsError
        If *out_path* exists and *force* is ``False``.
    """
    abs_out = os.path.abspath(out_path)
    if os.path.exists(abs_out) and not force:
        raise FileExistsError(
            f"{abs_out} already exists; use --force to overwrite."
        )
    with open(abs_out, "w", encoding="utf-8") as fh:
        json.dump(scaffold, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    return {
        "written": True,
        "path": abs_out,
        "pattern_count": len(scaffold.get("patterns", [])),
        "merge_mode": scaffold.get("merge_mode", "prepend"),
        "safety_banner": SAFETY_BANNER,
        "version": VERSION,
        "attribution": ATTRIBUTION,
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def _build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="plugin_scaffold.py",
        description=(
            "Generate a kec_plugin.json scaffold for king-error-compensation.\n"
            "توليد ملف kec_plugin.json جاهز لمشروعك.\n\n"
            + ATTRIBUTION
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--name",
        required=True,
        help="Project / plugin name (e.g. myproject)",
    )
    parser.add_argument(
        "--out",
        required=True,
        help="Output path for kec_plugin.json (e.g. ./kec_plugin.json)",
    )
    parser.add_argument(
        "--mode",
        default="prepend",
        choices=["prepend", "append", "replace"],
        help="merge_mode: how plugin patterns are merged with built-ins (default: prepend)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        default=False,
        help="Overwrite output file if it already exists",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """نقطة الدخول من سطر الأوامر لمولّد القالب.

    CLI entry point for the scaffold generator.
    """
    if argv is None:
        argv = sys.argv[1:]

    parser = _build_arg_parser()
    args = parser.parse_args(argv)

    try:
        scaffold = build_scaffold(name=args.name, merge_mode=args.mode)
        result = write_scaffold(scaffold, out_path=args.out, force=args.force)
    except FileExistsError as exc:
        print(json.dumps({
            "error": "file_exists",
            "detail": str(exc),
            "hint": "Pass --force to overwrite.",
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }, ensure_ascii=False, indent=2))
        return 1
    except (OSError, ValueError) as exc:
        print(json.dumps({
            "error": f"scaffold_error: {exc}",
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }, ensure_ascii=False, indent=2))
        return 1

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
