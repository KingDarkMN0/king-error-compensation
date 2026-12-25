"""example_generic.py — كيفية استخدام بروتوكول الوكيل مع أي وكيل AI عام.

How to use the AI Agent Protocol with any generic AI agent.
Three patterns: Functional API, Class API, Batch loop.

All code is stdlib-only; no external packages required.

License: Apache-2.0.  Attribution: KingDarkMN 🧛
"""
from __future__ import annotations

import sys
import os

_REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)

import agent_protocol as ap  # noqa: E402
from agent_protocol import AgentProtocol, AgentContext  # noqa: E402


def pattern_functional_api() -> None:
    """أبسط طريقة تكامل — الدوال على مستوى الوحدة."""
    print("\n[Generic Example] Pattern 1: Functional API")
    print("-" * 50)

    ctx = AgentContext(agent_id="my-agent", action_limit=5)

    allowed = ap.before_action(ctx)
    print(f"  before_action: allowed={allowed}")

    err_text = "ReadTimeoutError: request timed out after 30s"

    entry = ap.after_action(None, ctx, error_text=err_text)
    if entry:
        print(f"  after_action: priority={entry[\'priority\']}, pattern={entry[\'pattern\']}")

    decision = ap.should_retry(err_text, attempt=1)
    print(f"  should_retry: retry={decision[\'retry\']}, wait={decision[\'suggested_wait_s\']}s")

    rth = ap.report_to_human(err_text)
    print(f"  report_to_human: report={rth[\'report\']}, reason={rth[\'reason\']}")


def pattern_class_api() -> None:
    """التكامل الكامل باستخدام الكلاس — Full-control class integration."""
    print("\n[Generic Example] Pattern 2: Class API")
    print("-" * 50)

    proto = AgentProtocol(ledger_path=None, dry_run=True, verbose=True)
    ctx = AgentContext(
        agent_id="full-control-agent",
        action_limit=10,
        metadata={"framework": "custom", "version": "1.0"},
    )

    errors = [
        "PRAGMA integrity_check failed — database corrupt",
        "429 Too Many Requests: rate limit exceeded",
        "DeprecationWarning: use new_api() instead",
        None,
    ]

    for i, err in enumerate(errors, start=1):
        if not proto.before_action(ctx):
            print(f"  Action {i}: BLOCKED (limit reached)")
            break

        entry = proto.after_action(None, ctx, error_text=err)
        if entry:
            rth = proto.report_to_human(err)
            print(f"  Action {i}: priority={entry[\'priority\']}, "
                  f"pattern={entry[\'pattern\']}, "
                  f"escalate={rth[\'report\']}")
        else:
            print(f"  Action {i}: SUCCESS (no error detected)")

    print(f"  Total entries: {len(proto.get_entries())}, "
          f"P1: {len(proto.get_p1_entries())}")


def pattern_batch_loop() -> None:
    """نمط الدفعات — معالجة قائمة من المهام مع ميزانية إعادة المحاولة."""
    print("\n[Generic Example] Pattern 3: Batch loop")
    print("-" * 50)

    proto = AgentProtocol(dry_run=True)
    ctx = AgentContext(agent_id="batch-processor", action_limit=20)

    tasks = [
        ("fetch_data",   False, None),
        ("parse_json",   True,  "authentication failed: invalid API key (401)"),
        ("store_result", True,  "429 rate limit: too many requests"),
        ("summarise",    False, None),
    ]

    for task_name, should_fail, error_text in tasks:
        print(f"\n  Task: {task_name!r}")

        for attempt in range(1, 5):
            if not proto.before_action(ctx):
                print(f"    BLOCKED at attempt {attempt}")
                break

            entry = proto.after_action(
                None, ctx,
                error_text=error_text if should_fail else None
            )

            if entry is None:
                print(f"    attempt {attempt}: SUCCESS")
                break

            decision = proto.should_retry(error_text, attempt=attempt)
            print(f"    attempt {attempt}: {entry[\'priority\']}/{entry[\'pattern\']} "
                  f"→ retry={decision[\'retry\']}")

            if not decision["retry"]:
                rth = proto.report_to_human(error_text)
                if rth["report"]:
                    print(f"    ⚠️  P1 — escalating to human: {rth[\'reason\']}")
                break

    print(f"\n  Batch complete. Actions: {ctx.action_count}/{ctx.action_limit}")
    print(f"  All entries: {len(proto.get_entries())}")


def main() -> None:
    pattern_functional_api()
    pattern_class_api()
    pattern_batch_loop()
    print("\n[Generic Example] Done. — KingDarkMN 🧛")


if __name__ == "__main__":
    main()
