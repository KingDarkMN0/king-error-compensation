#!/usr/bin/env python3
"""
schema_validate.py — king-error-compensation v2.0.0 — KingDarkMN 🧛

> Safety note: stdlib only. No network calls, no writes. Reads only the
> ledger file you explicitly pass. — KingDarkMN 🧛

Validates any ledger.jsonl file against ledger-schema.json.
Every line must be a valid JSON object satisfying required fields:
  ts, priority (P1/P2/P3), category, description, fingerprint, resolved.

Usage:
    python3 schema_validate.py ledger.jsonl
    python3 schema_validate.py ledger.jsonl --quiet

Exit codes: 0 = all valid, 1 = errors found, 2 = usage/file error
"""

import json, sys, os, re
from typing import Any, Dict, List, Tuple

SAFETY = "schema_validate.py — stdlib only, no network, no writes. — KingDarkMN 🧛"
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_DEFAULT_SCHEMA = os.path.join(_SCRIPT_DIR, "ledger-schema.json")


class ValidationError(Exception):
    def __init__(self, path: str, message: str):
        self.path = path
        self.message = message
        super().__init__(f"{path}: {message}")


def _validate_value(value: Any, schema: Dict, path: str) -> List[ValidationError]:
    errors: List[ValidationError] = []
    expected_type = schema.get("type")
    if expected_type is not None:
        type_map = {"string": str, "boolean": bool, "integer": int,
                    "number": (int, float), "array": list, "object": dict, "null": type(None)}
        py_type = type_map.get(expected_type)
        if py_type is not None:
            if expected_type == "integer" and isinstance(value, bool):
                errors.append(ValidationError(path, "expected integer, got bool"))
            elif expected_type == "boolean" and not isinstance(value, bool):
                errors.append(ValidationError(path, f"expected boolean, got {type(value).__name__}"))
            elif expected_type not in ("integer", "boolean") and not isinstance(value, py_type):
                errors.append(ValidationError(path, f"expected {expected_type}, got {type(value).__name__}"))
    if "enum" in schema and value not in schema["enum"]:
        errors.append(ValidationError(path, f"must be one of {schema['enum']!r}, got {value!r}"))
    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            errors.append(ValidationError(path, f"minLength={schema['minLength']}, got {len(value)}"))
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            errors.append(ValidationError(path, f"maxLength={schema['maxLength']}, got {len(value)}"))
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append(ValidationError(path, f"does not match pattern {schema['pattern']!r}"))
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(ValidationError(path, f"minimum={schema['minimum']}, got {value}"))
    if isinstance(value, dict):
        for req in schema.get("required", []):
            if req not in value:
                errors.append(ValidationError(f"{path}.{req}", "required field missing"))
        for key, sub_schema in schema.get("properties", {}).items():
            if key in value:
                errors.extend(_validate_value(value[key], sub_schema, f"{path}.{key}"))
    return errors


def validate_entry(entry: Any, schema: Dict, line_num: int) -> List[ValidationError]:
    path = f"line {line_num}"
    if not isinstance(entry, dict):
        return [ValidationError(path, f"expected JSON object, got {type(entry).__name__}")]
    return _validate_value(entry, schema, path)


def load_schema(schema_path: str) -> Dict:
    if not os.path.isfile(schema_path):
        print(f"ERROR: schema file not found: {schema_path}", file=sys.stderr)
        sys.exit(2)
    with open(schema_path, encoding="utf-8") as f:
        return json.load(f)


def validate_ledger(ledger_path: str, schema: Dict, quiet: bool = False) -> Tuple[int, int, List[str]]:
    if not os.path.isfile(ledger_path):
        print(f"ERROR: ledger file not found: {ledger_path}", file=sys.stderr)
        sys.exit(2)
    total = 0
    err_count = 0
    messages: List[str] = []
    with open(ledger_path, encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.rstrip("\n")
            if not line.strip():
                continue
            total += 1
            try:
                entry = json.loads(line)
            except json.JSONDecodeError as exc:
                err_count += 1
                msg = f"  line {total}: JSON parse error — {exc}"
                messages.append(msg)
                if not quiet:
                    print(msg)
                continue
            errs = validate_entry(entry, schema, total)
            if errs:
                err_count += 1
                for e in errs:
                    msg = f"  {e}"
                    messages.append(msg)
                    if not quiet:
                        print(msg)
    return total, err_count, messages


def main() -> None:
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    quiet = "--quiet" in args
    args = [a for a in args if a != "--quiet"]
    ledger_path = args[0]
    schema_path = _DEFAULT_SCHEMA
    if "--schema" in args:
        idx = args.index("--schema")
        if idx + 1 >= len(args):
            print("ERROR: --schema requires a path argument", file=sys.stderr)
            sys.exit(2)
        schema_path = args[idx + 1]
    if not quiet:
        print(f"# {SAFETY}")
        print(f"# ledger : {ledger_path}")
        print(f"# schema : {schema_path}")
        print()
    schema = load_schema(schema_path)
    total, err_count, _ = validate_ledger(ledger_path, schema, quiet=quiet)
    if not quiet:
        print()
        if err_count == 0:
            print(f"✅  VALID — {total} entries checked, 0 errors — KingDarkMN 🧛")
        else:
            print(f"❌  INVALID — {total} entries checked, {err_count} error(s) — KingDarkMN 🧛")
    sys.exit(0 if err_count == 0 else 1)


if __name__ == "__main__":
    main()
