"""plugin_loader.py — Plugin system for king-error-compensation (v2.1.0).

Any project can place a ``kec_plugin.json`` file next to its ``ledger.jsonl``
to define project-specific error patterns.  This module loads that file,
validates it, compiles its patterns, and merges them with the built-in
P1/P2/P3 patterns from ``error_detector.py``.

Original stdlib-only implementation: json, re, os, importlib — no network,
no writes, no third-party packages.  Ideas in original wording; no upstream
code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

IMPORTANT — shape validation, not truth verification (تحقق من الشكل لا الصدق):
This module validates the shape of ``kec_plugin.json`` (required fields,
types, regex compilability).  It cannot verify that the patterns correctly
detect real errors, that priority assignments are appropriate, or that fix
suggestions are actionable.  Human review remains essential.

``kec_plugin.json`` format
--------------------------
::

    {
      "name":        "myproject",           # required str — project name
      "version":     "1.0.0",               # required str — plugin version
      "description": "...",                 # optional str
      "attribution": "...",                 # optional str — credit to plugin author
      "merge_mode":  "prepend",             # optional: "prepend" (default) | "append" | "replace"
      "patterns": [
        {
          "priority": "P1",                 # required: "P1" | "P2" | "P3"
          "name":     "my_error",           # required str — unique within plugin
          "regex":    "(?i)(my pattern)",   # required str — valid Python regex
          "fix":      "How to fix it"       # required str — human-readable suggestion
        }
      ]
    }

merge_mode controls how plugin patterns are combined with the built-in ones:
  "prepend"  — plugin patterns are checked BEFORE built-ins (default)
  "append"   — plugin patterns are checked AFTER built-ins
  "replace"  — only plugin patterns are used (built-ins disabled)

Usage
-----
::

    from plugin_loader import load_plugin, merge_patterns
    from error_detector import PATTERNS as BUILTIN_PATTERNS

    # Auto-discover kec_plugin.json next to a ledger file:
    plugin = load_plugin("/path/to/project/ledger.jsonl")
    merged = merge_patterns(plugin, BUILTIN_PATTERNS)

    # Or load from an explicit path:
    plugin = load_plugin(plugin_path="/path/to/kec_plugin.json")
    merged = merge_patterns(plugin, BUILTIN_PATTERNS)

Each element of the returned list is a 4-tuple:
    (priority: str, name: str, regex: re.Pattern, fix: str)

The fix field is populated from the plugin; for built-in patterns the fix
string is "see auto_fix_gate.py for fix suggestions".

— KingDarkMN 🧛
"""
from __future__ import annotations

import importlib
import json
import os
import re
import sys

# ---------------------------------------------------------------------------
# Safety banner (بوابة الأمان)
# ---------------------------------------------------------------------------
SAFETY_BANNER = (
    "Safety note: stdlib-only (json, re, os, importlib), no network, no writes; "
    "nothing runs automatically.  Human review required for pattern and priority "
    "decisions.  — KingDarkMN \U0001f9db"
)

ATTRIBUTION = "KingDarkMN \U0001f9db — https://github.com/KingDarkMN0/king-error-compensation"
VERSION = "2.1.0"

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
PLUGIN_FILENAME = "kec_plugin.json"
VALID_PRIORITIES = {"P1", "P2", "P3"}
VALID_MERGE_MODES = {"prepend", "append", "replace"}
REQUIRED_PATTERN_FIELDS = {"priority", "name", "regex", "fix"}
BUILTIN_FIX_NOTE = "see auto_fix_gate.py for fix suggestions"


# ---------------------------------------------------------------------------
# Validation helpers
# ---------------------------------------------------------------------------

class PluginValidationError(ValueError):
    """Raised when kec_plugin.json fails validation.

    خطأ التحقق من صحة ملف الإضافة.
    """


def _validate_plugin_data(data: object, source: str) -> dict:
    """Validate the parsed JSON data from a plugin file."""
    if not isinstance(data, dict):
        raise PluginValidationError(
            f"{source}: top-level value must be a JSON object, got {type(data).__name__}"
        )

    for field in ("name", "version"):
        if field not in data:
            raise PluginValidationError(f"{source}: missing required field '{field}'")
        if not isinstance(data[field], str) or not data[field].strip():
            raise PluginValidationError(
                f"{source}: field '{field}' must be a non-empty string"
            )

    if "description" in data and not isinstance(data["description"], str):
        raise PluginValidationError(f"{source}: 'description' must be a string")
    if "attribution" in data and not isinstance(data["attribution"], str):
        raise PluginValidationError(f"{source}: 'attribution' must be a string")

    merge_mode = data.get("merge_mode", "prepend")
    if merge_mode not in VALID_MERGE_MODES:
        raise PluginValidationError(
            f"{source}: 'merge_mode' must be one of {sorted(VALID_MERGE_MODES)}, "
            f"got '{merge_mode}'"
        )

    patterns = data.get("patterns", [])
    if not isinstance(patterns, list):
        raise PluginValidationError(f"{source}: 'patterns' must be a JSON array")

    seen_names: set[str] = set()
    for idx, pat in enumerate(patterns):
        if not isinstance(pat, dict):
            raise PluginValidationError(
                f"{source}: patterns[{idx}] must be a JSON object"
            )
        missing = REQUIRED_PATTERN_FIELDS - pat.keys()
        if missing:
            raise PluginValidationError(
                f"{source}: patterns[{idx}] missing required fields: {sorted(missing)}"
            )
        prio = pat["priority"]
        if prio not in VALID_PRIORITIES:
            raise PluginValidationError(
                f"{source}: patterns[{idx}]['priority'] must be one of "
                f"{sorted(VALID_PRIORITIES)}, got '{prio}'"
            )
        pname = pat["name"]
        if not isinstance(pname, str) or not pname.strip():
            raise PluginValidationError(
                f"{source}: patterns[{idx}]['name'] must be a non-empty string"
            )
        if pname in seen_names:
            raise PluginValidationError(
                f"{source}: duplicate pattern name '{pname}' at patterns[{idx}]"
            )
        seen_names.add(pname)
        raw_regex = pat["regex"]
        if not isinstance(raw_regex, str):
            raise PluginValidationError(
                f"{source}: patterns[{idx}]['regex'] must be a string"
            )
        try:
            re.compile(raw_regex)
        except re.error as exc:
            raise PluginValidationError(
                f"{source}: patterns[{idx}]['regex'] failed to compile: {exc}"
            ) from exc
        if not isinstance(pat["fix"], str):
            raise PluginValidationError(
                f"{source}: patterns[{idx}]['fix'] must be a string"
            )

    return data


# ---------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------

def _find_plugin_path(ledger_path: str) -> str | None:
    """Return the path to kec_plugin.json beside *ledger_path*, or None."""
    directory = os.path.dirname(os.path.abspath(ledger_path))
    candidate = os.path.join(directory, PLUGIN_FILENAME)
    return candidate if os.path.isfile(candidate) else None


def load_plugin(
    ledger_path: str | None = None,
    plugin_path: str | None = None,
) -> dict | None:
    """Load and validate a kec_plugin.json.

    Pass either *ledger_path* (the sibling ledger.jsonl; the function
    looks for kec_plugin.json in the same directory) or an explicit
    *plugin_path*.  If both are given, *plugin_path* takes precedence.
    If neither is given, or the file is not found, returns ``None``.

    Returns
    -------
    dict | None
        Validated plugin data dict, or ``None`` if no plugin was found.

    Raises
    ------
    PluginValidationError
        If the plugin file exists but fails validation.
    OSError
        If the plugin file exists but cannot be read.
    json.JSONDecodeError
        If the plugin file contains invalid JSON.
    """
    if plugin_path is None and ledger_path is not None:
        plugin_path = _find_plugin_path(ledger_path)

    if plugin_path is None or not os.path.isfile(plugin_path):
        return None

    with open(plugin_path, "r", encoding="utf-8", errors="replace") as fh:
        raw = fh.read()

    data = json.loads(raw)
    _validate_plugin_data(data, plugin_path)
    return data


# ---------------------------------------------------------------------------
# Merging
# ---------------------------------------------------------------------------

def _compile_plugin_patterns(
    plugin: dict,
) -> list[tuple[str, str, re.Pattern, str]]:
    """Compile plugin patterns into 4-tuples (priority, name, regex, fix)."""
    compiled = []
    for pat in plugin.get("patterns", []):
        compiled.append((
            pat["priority"],
            pat["name"],
            re.compile(pat["regex"]),
            pat["fix"],
        ))
    return compiled


def _wrap_builtin_patterns(
    builtin_patterns: list[tuple[str, str, re.Pattern]],
) -> list[tuple[str, str, re.Pattern, str]]:
    """Add a fix placeholder to each built-in 3-tuple → 4-tuple."""
    return [
        (priority, name, regex, BUILTIN_FIX_NOTE)
        for priority, name, regex in builtin_patterns
    ]


def merge_patterns(
    plugin: dict | None,
    builtin_patterns: list[tuple[str, str, re.Pattern]],
) -> list[tuple[str, str, re.Pattern, str]]:
    """Merge plugin patterns with built-in patterns.

    Parameters
    ----------
    plugin:
        Validated plugin data (from :func:`load_plugin`), or ``None``
        to use only built-in patterns.
    builtin_patterns:
        The ``PATTERNS`` list from ``error_detector.py``.

    Returns
    -------
    list[tuple[str, str, re.Pattern, str]]
        Merged list of ``(priority, name, regex, fix)`` 4-tuples.
    """
    builtins_4 = _wrap_builtin_patterns(builtin_patterns)

    if plugin is None:
        return builtins_4

    plugin_4 = _compile_plugin_patterns(plugin)
    merge_mode = plugin.get("merge_mode", "prepend")

    if merge_mode == "prepend":
        return plugin_4 + builtins_4
    if merge_mode == "append":
        return builtins_4 + plugin_4
    if merge_mode == "replace":
        return plugin_4
    return plugin_4 + builtins_4


# ---------------------------------------------------------------------------
# Convenience: classify a line with merged patterns
# ---------------------------------------------------------------------------

def classify_line(
    line: str,
    merged_patterns: list[tuple[str, str, re.Pattern, str]],
) -> tuple[str, str, str] | None:
    """Return (priority, name, fix) for the first matching pattern, else None.

    يعيد (الأولوية، الاسم، الإصلاح) لأول نمط مطابق، أو None.
    """
    for priority, name, regex, fix in merged_patterns:
        if regex.search(line):
            return priority, name, fix
    return None


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    """نقطة الدخول من سطر الأوامر لفحص الإضافة.

    CLI entry point for plugin inspection.

    Usage:
        python3 plugin_loader.py <kec_plugin.json>
        python3 plugin_loader.py --ledger <ledger.jsonl>
    """
    if argv is None:
        argv = sys.argv[1:]

    if not argv or argv[0] in ("-h", "--help"):
        print(
            "Usage:\n"
            "  python3 plugin_loader.py <kec_plugin.json>\n"
            "  python3 plugin_loader.py --ledger <ledger.jsonl>\n"
            "\n"
            "Loads and validates kec_plugin.json, then prints a summary.\n"
            "\n" + ATTRIBUTION
        )
        return 0

    if argv[0] == "--ledger" and len(argv) >= 2:
        ledger_path = argv[1]
        plugin_path = None
    else:
        ledger_path = None
        plugin_path = argv[0]

    try:
        plugin = load_plugin(ledger_path=ledger_path, plugin_path=plugin_path)
    except PluginValidationError as exc:
        print(json.dumps({
            "error": "plugin_validation_error",
            "detail": str(exc),
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }, ensure_ascii=False, indent=2))
        return 1
    except (OSError, json.JSONDecodeError) as exc:
        print(json.dumps({
            "error": f"cannot_load_plugin: {exc}",
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }, ensure_ascii=False, indent=2))
        return 1

    if plugin is None:
        print(json.dumps({
            "plugin": None,
            "message": "No kec_plugin.json found.",
            "version": VERSION,
            "attribution": ATTRIBUTION,
        }, ensure_ascii=False, indent=2))
        return 0

    try:
        ed = importlib.import_module("error_detector")
        builtin_patterns = ed.PATTERNS
    except ImportError:
        builtin_patterns = []

    merged = merge_patterns(plugin, builtin_patterns)

    summary = {
        "plugin_name": plugin.get("name"),
        "plugin_version": plugin.get("version"),
        "plugin_description": plugin.get("description", ""),
        "merge_mode": plugin.get("merge_mode", "prepend"),
        "plugin_pattern_count": len(plugin.get("patterns", [])),
        "builtin_pattern_count": len(builtin_patterns),
        "merged_pattern_count": len(merged),
        "patterns": [
            {"priority": p, "name": n, "fix": f}
            for p, n, _, f in merged
        ],
        "safety_banner": SAFETY_BANNER,
        "version": VERSION,
        "attribution": ATTRIBUTION,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
