"""
king-error-compensation (kec) — AI agent error ledger by KingDarkMN 🧛

> Safety note: This package is stdlib-only. No network calls, no data transmitted,
> no automatic execution. Use is optional and user-invoked.
> Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation
> — KingDarkMN 🧛

Usage:
    from kec import detect, fix, view, validate

    # Detect errors in a log file
    result = detect("/path/to/app.log", dry_run=True)

    # Get fix suggestions from a ledger
    fixes = fix("/path/to/ledger.jsonl", unresolved_only=True)

    # View ledger entries
    view("/path/to/ledger.jsonl", priority="P1", unresolved=True)

    # Validate a ledger file against the schema
    ok, errors = validate("/path/to/ledger.jsonl")

CLI entry points (after pip install king-error-compensation):
    kec           → ledger viewer
    kec-detect    → error detector
    kec-fix       → auto-fix gate

Version: 3.0.0
License: CC-BY-4.0 (texts) / Apache-2.0 (code)
"""

# ── Safety banner ──────────────────────────────────────────────────────────────
# This package uses Python standard library only. No third-party dependencies.
# It makes no network calls and writes nothing unless explicitly invoked.
# Human review is required for all P1 decisions. — KingDarkMN 🧛
# ──────────────────────────────────────────────────────────────────────────────

from __future__ import annotations

__version__ = "3.0.0"
__author__ = "KingDarkMN 🧛"
__license__ = "CC-BY-4.0"

from typing import Any

import sys
import io


def detect(
    log_path: str,
    ledger_path: str | None = None,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Scan *log_path* for error patterns and return a summary dict.

    Parameters
    ----------
    log_path:
        Path to the log file to scan.
    ledger_path:
        Optional explicit path for the output ledger.jsonl.
        Defaults to ``ledger.jsonl`` next to *log_path*.
    dry_run:
        If True, findings are returned but NOT written to ledger.jsonl.

    Returns
    -------
    dict
        ``{"found": int, "written": int, "entries": [...]}``
    """
    from kec import _detector  # noqa: F401 — imported for side-effect check

    # Build argv for the module's main()
    args = [log_path]
    if dry_run:
        args.append("--dry-run")
    if ledger_path:
        args.extend(["--ledger", ledger_path])

    old_argv = sys.argv
    old_stdout = sys.stdout
    sys.argv = ["kec-detect"] + args
    buf = io.StringIO()
    sys.stdout = buf
    try:
        _detector.main()
    except SystemExit:
        pass
    finally:
        sys.stdout = old_stdout
        sys.argv = old_argv

    import json
    output = buf.getvalue().strip()
    try:
        return json.loads(output) if output else {}
    except json.JSONDecodeError:
        return {"raw": output}


def fix(
    ledger_path: str,
    unresolved_only: bool = False,
) -> dict[str, Any]:
    """Return auto-fix suggestions from *ledger_path*.

    Parameters
    ----------
    ledger_path:
        Path to the ledger.jsonl file.
    unresolved_only:
        If True, only process unresolved entries.

    Returns
    -------
    dict
        ``{"suggestions": [...], "count": int}``

    Note: Suggestions are NEVER applied automatically.
    Every suggestion requires explicit user approval before action.
    """
    from kec import _fixer  # noqa: F401

    args = [ledger_path]
    if unresolved_only:
        args.append("--unresolved-only")

    old_argv = sys.argv
    old_stdout = sys.stdout
    sys.argv = ["kec-fix"] + args
    buf = io.StringIO()
    sys.stdout = buf
    try:
        _fixer.main()
    except SystemExit:
        pass
    finally:
        sys.stdout = old_stdout
        sys.argv = old_argv

    import json
    output = buf.getvalue().strip()
    try:
        return json.loads(output) if output else {}
    except json.JSONDecodeError:
        return {"raw": output}


def view(
    ledger_path: str,
    priority: str | None = None,
    unresolved: bool = False,
    stats: bool = False,
    as_json: bool = False,
) -> None:
    """Print ledger entries from *ledger_path* to stdout.

    Parameters
    ----------
    ledger_path:
        Path to the ledger.jsonl file.
    priority:
        Filter to P1, P2, or P3 only.
    unresolved:
        Show only unresolved entries.
    stats:
        Show statistics summary instead of entry list.
    as_json:
        Output structured JSON instead of coloured text.
    """
    from kec import _viewer  # noqa: F401

    args = ["--file", ledger_path]
    if priority:
        args += ["--priority", priority]
    if unresolved:
        args.append("--unresolved")
    if stats:
        args.append("--stats")
    if as_json:
        args.append("--json")

    old_argv = sys.argv
    sys.argv = ["kec"] + args
    try:
        _viewer.main()
    except SystemExit:
        pass
    finally:
        sys.argv = old_argv


def validate(
    ledger_path: str,
    schema_path: str | None = None,
    quiet: bool = False,
) -> tuple[bool, list[str]]:
    """Validate *ledger_path* against the ledger JSON schema.

    Parameters
    ----------
    ledger_path:
        Path to the ledger.jsonl file.
    schema_path:
        Optional explicit path to ledger-schema.json.
        Defaults to the bundled schema.
    quiet:
        Suppress output; return values only.

    Returns
    -------
    tuple[bool, list[str]]
        ``(valid, error_messages)`` — valid is True when all entries pass.
    """
    from kec import _validator  # noqa: F401

    args = [ledger_path]
    if schema_path:
        args += ["--schema", schema_path]
    if quiet:
        args.append("--quiet")

    old_argv = sys.argv
    old_stdout = sys.stdout
    sys.argv = ["kec-validate"] + args
    buf = io.StringIO()
    if quiet:
        sys.stdout = buf
    try:
        _validator.main()
        valid = True
        errors: list[str] = []
    except SystemExit as exc:
        valid = exc.code == 0
        errors = [buf.getvalue().strip()] if buf.getvalue().strip() else []
    finally:
        sys.stdout = old_stdout
        sys.argv = old_argv

    return valid, errors


__all__ = ["detect", "fix", "view", "validate", "__version__"]
