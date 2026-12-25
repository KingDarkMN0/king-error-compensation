"""example_cursor.py — كيفية استخدام بروتوكول الوكيل مع Cursor AI.

How to use the AI Agent Protocol with Cursor (Anysphere) or any IDE-based agent.

This file is an illustrative example only. It uses no real API calls.
All code is stdlib-only; no external packages required.

License: Apache-2.0.  Attribution: KingDarkMN 🧛
"""
from __future__ import annotations

import sys
import os

_REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)

from agent_protocol import AgentProtocol, AgentContext  # noqa: E402


def cursor_run_terminal(command: str, _fail: bool = False) -> dict:
    """Simulate a Cursor terminal tool call."""
    if _fail:
        return {
            "error": (
                "Traceback (most recent call last):\n"
                "  File \'main.py\', line 42, in <module>\n"
                "    result = compute()\nRuntimeError: out of memory — OOM killer triggered"
            )
        }
    return {"stdout": "Tests passed: 42/42", "exit_code": 0}


def run_cursor_agent_example() -> None:
    """مثال: وكيل Cursor يستخدم البروتوكول لاتخاذ قرار إعادة المحاولة والتبليغ."""
    proto = AgentProtocol(dry_run=True, verbose=False)
    ctx = AgentContext(
        agent_id="cursor-coding-agent",
        action_limit=20,
        metadata={"project": "my-python-app", "editor": "cursor"},
    )

    print("\n[Cursor Example] Running terminal command with error handling")
    print("-" * 60)

    if not proto.before_action(ctx):
        print("  [BLOCKED] action limit reached")
        return

    result = cursor_run_terminal("pytest", _fail=True)
    entry = proto.after_action(result, ctx)

    if entry:
        print(f"  [ERROR] priority={entry[\'priority\']}, pattern={entry[\'pattern\']}")
        print(f"  [FIX]   {entry[\'fix_suggestion\']}")

        decision = proto.should_retry(result, attempt=1)
        print(f"  [RETRY?] retry={decision[\'retry\']}, reason={decision[\'reason\']}")

        rth = proto.report_to_human(result)
        print(f"  [ESCALATE?] report={rth[\'report\']}, reason={rth[\'reason\']}")

        if rth["report"]:
            print("  ⚠️  Cursor: opening inline error report for human review")
    else:
        print(f"  [SUCCESS] {result}")

    print("-" * 60)

    if not proto.before_action(ctx):
        print("  [BLOCKED] action limit reached")
        return

    result2 = cursor_run_terminal("pytest")
    entry2 = proto.after_action(result2, ctx)
    if entry2 is None:
        print(f"  [SUCCESS] {result2}")

    print("-" * 60)
    print(f"[Cursor Example] Actions used: {ctx.action_count}/{ctx.action_limit}")
    p1_entries = proto.get_p1_entries()
    print(f"[Cursor Example] P1 entries this session: {len(p1_entries)}")


if __name__ == "__main__":
    run_cursor_agent_example()
