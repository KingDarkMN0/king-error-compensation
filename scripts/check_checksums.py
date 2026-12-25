"""scripts/check_checksums.py — CHECKSUMS.sha256 integrity verifier (v1.16.0).

Reads CHECKSUMS.sha256 at the repository root and verifies every listed file
against its recorded SHA-256 digest.  Intentionally skips
.pre-commit-config.yaml because a pre-commit hook that verifies
CHECKSUMS.sha256 runs before the file is in its final committed state,
which would cause false positives.

Original stdlib-only implementation, no network, no writes.
Ideas in original wording, no upstream code or text copied.

License: Apache-2.0 for this code; CC BY 4.0 for accompanying texts.
Attribution: KingDarkMN 🧛 — required when reusing.
Published with decision-maker approval; optional — nothing installs or
runs it automatically.

Safety note: this script reads files and writes nothing. It makes no
network calls and does not modify any file. Running it is the user's
explicit choice only. — KingDarkMN 🧛
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

# Files excluded from checksum verification.
# .pre-commit-config.yaml is excluded because a pre-commit hook that
# verifies CHECKSUMS.sha256 runs *before* the file is in its final
# committed state, so the recorded hash would not match during the hook run.
EXCLUDED: frozenset[str] = frozenset(
    [
        ".pre-commit-config.yaml",
    ]
)

CHECKSUMS_FILE = "CHECKSUMS.sha256"
REPO_ROOT = Path(__file__).parent.parent


def sha256_file(path: Path) -> str:
    """Compute the SHA-256 hex digest of *path*."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_checksums(path: Path) -> list[tuple[str, str]]:
    """Parse ``sha256sum``-style checksum file into ``[(digest, filename)]``."""
    entries: list[tuple[str, str]] = []
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            print(f"  WARN  line {lineno}: unexpected format, skipping: {raw!r}")
            continue
        digest, filename = parts[0], parts[1].lstrip("*")
        entries.append((digest, filename))
    return entries


def main() -> int:
    """Verify CHECKSUMS.sha256; return 0 on success, 1 on any failure."""
    checksums_path = REPO_ROOT / CHECKSUMS_FILE
    if not checksums_path.exists():
        print(f"ERROR  {CHECKSUMS_FILE} not found at {REPO_ROOT}", file=sys.stderr)
        return 1

    entries = parse_checksums(checksums_path)
    if not entries:
        print(f"WARN   {CHECKSUMS_FILE} is empty or contains no valid entries.")
        return 0

    failures: list[str] = []
    skipped: list[str] = []
    ok_count = 0

    for expected_digest, filename in entries:
        if filename in EXCLUDED:
            skipped.append(filename)
            continue
        file_path = REPO_ROOT / filename
        if not file_path.exists():
            print(f"  MISS  {filename}  (file not found)")
            failures.append(filename)
            continue
        actual_digest = sha256_file(file_path)
        if actual_digest == expected_digest:
            print(f"  OK    {filename}")
            ok_count += 1
        else:
            print(f"  FAIL  {filename}")
            print(f"        expected: {expected_digest}")
            print(f"        actual:   {actual_digest}")
            failures.append(filename)

    print()
    print(f"Results: {ok_count} OK, {len(failures)} FAILED, {len(skipped)} skipped.")
    if skipped:
        print(f"Skipped (intentionally excluded): {', '.join(skipped)}")
    if failures:
        print(f"FAILED files: {', '.join(failures)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
