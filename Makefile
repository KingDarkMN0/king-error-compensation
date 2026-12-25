# Makefile — king-error-compensation v1.16.0 — KingDarkMN 🧛
#
# Safety note: All targets run stdlib-only Python; no network calls, no writes
# outside the repository directory. Running make is the user's explicit choice.
# Attribution: KingDarkMN 🧛 — https://github.com/KingDarkMN0/king-error-compensation
# — KingDarkMN 🧛

PYTHON := python3
TEST_FILES := $(wildcard test_*.py)
PY_FILES := $(wildcard *.py) $(wildcard scripts/*.py)

.PHONY: all test check checksums clean help

all: check test checksums  ## Run all checks, tests, and checksum verification

## ── Tests ────────────────────────────────────────────────────────────────────
test:  ## Run all test_*.py files
	@echo "🧪 Running all tests..."
	@failed=0; \
	for f in $(TEST_FILES); do \
		echo "--- $$f ---"; \
		$(PYTHON) "$$f" || failed=$$((failed + 1)); \
	done; \
	if [ $$failed -eq 0 ]; then \
		echo "✅ All tests passed."; \
	else \
		echo "❌ $$failed test file(s) failed." >&2; \
		exit 1; \
	fi

## ── Syntax check ─────────────────────────────────────────────────────────────
check:  ## Syntax-check all .py files with py_compile
	@echo "🔍 Checking Python syntax..."
	@failed=0; \
	for f in $(PY_FILES); do \
		$(PYTHON) -m py_compile "$$f" && echo "  OK: $$f" || { echo "  FAIL: $$f" >&2; failed=$$((failed + 1)); }; \
	done; \
	if [ $$failed -eq 0 ]; then \
		echo "✅ All files passed syntax check."; \
	else \
		echo "❌ $$failed file(s) failed syntax check." >&2; \
		exit 1; \
	fi

## ── Checksums ────────────────────────────────────────────────────────────────
checksums:  ## Verify CHECKSUMS.sha256 integrity
	@echo "🔐 Verifying CHECKSUMS.sha256..."
	@$(PYTHON) scripts/check_checksums.py

regen-checksums:  ## Regenerate CHECKSUMS.sha256 (run after adding new files)
	@echo "⚙️  Regenerating CHECKSUMS.sha256..."
	@$(PYTHON) -c " \
import hashlib, os, pathlib; \
root = pathlib.Path('.'); \
skip = {'.git', '__pycache__', '.pytest_cache', 'dist', 'CHECKSUMS.sha256'}; \
files = sorted(p for p in root.rglob('*') if p.is_file() \
    and not any(s in p.parts for s in skip) \
    and p.suffix in {'.py', '.md', '.txt', '.yml', '.yaml', '.toml', '.json', ''} \
    and p.stat().st_size > 0); \
lines = []; \
for f in files: \
    h = hashlib.sha256(f.read_bytes()).hexdigest(); \
    lines.append(f'{h}  {f}'); \
pathlib.Path('CHECKSUMS.sha256').write_text('\n'.join(lines) + '\n'); \
print(f'Generated {len(lines)} checksums.') \
"

## ── Help ─────────────────────────────────────────────────────────────────────
clean:  ## Remove Python cache files
	@find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null; \
	find . -name "*.pyc" -delete 2>/dev/null; \
	echo "🧹 Cleaned."

help:  ## Show this help message
	@echo "king-error-compensation — KingDarkMN 🧛"
	@echo ""
	@echo "Available targets:"
	@grep -E '^[a-zA-Z_-]+:.*?##' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'
