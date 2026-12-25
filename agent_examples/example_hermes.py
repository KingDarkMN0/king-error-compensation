"""example_hermes.py — كيفية استخدام بروتوكول الوكيل مع Hermes/Claude.

How to use the AI Agent Protocol with Hermes (Nous Research) or Claude (Anthropic).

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


def hermes_tool_call(tool_name: str, args: dict) -> dict:
    """Simulate a Hermes/Claude tool call result."""
    if tool_name == "web_search" and args.get("_attempt", 1) == 1:
        return {
            "error": "429 Too Many Requests: rate limit exceeded, retry-after: 15"
        }
    return {"results": [{"title": "Example result", "url": "https://example.com"}]}


def run_hermes_agent_example() -> None:
    """مثال: وكيل Hermes يستخدم بروتوكول الوكيل في كل إجراء.

    Example: a Hermes-style agent using the protocol hooks around every action.
    """
    proto = AgentProtocol(dry_run=True, verbose=True)
    ctx = AgentContext(
        agent_id="hermes-subagent",
        session_id="session-example-001",
        action_limit=10,
        metadata={"model": "claude-sonnet", "task": "web research"},
    )

    tool_name = "web_search"
    args: dict = {"query": "king-error-compensation protocol", "_attempt": 1}

    print(f"\n[Hermes Example] Starting agent loop for: {tool_name!r}")
    print("-" * 60)

    for attempt in range(1, 4):
        args["_attempt"] = attempt

        if not proto.before_action(ctx):
            print(f"  [BLOCKED] Action limit reached at attempt {attempt}.")
            break

        print(f"  [Attempt {attempt}] Invoking {tool_name!r}...")
        result = hermes_tool_call(tool_name, args)

        entry = proto.after_action(result, ctx)
        if entry is None:
            print(f"  [SUCCESS] {result}")
            break

        print(f"  [ERROR] priority={entry[\'priority\']}, pattern={entry[\'pattern\']}")
        print(f"  [FIX]   {entry[\'fix_suggestion\']}")

        decision = proto.should_retry(result, attempt=attempt)
        print(f"  [RETRY?] retry={decision[\'retry\']}, reason={decision[\'reason\']}")

        if not decision["retry"]:
            rth = proto.report_to_human(result)
            if rth["report"]:
                print(f"  [ESCALATE] Reporting P1 error to human: {rth[\'reason\']}")
            else:
                print(f"  [NO ESCALATE] {rth[\'reason\']}")
            break

        wait_s = decision["suggested_wait_s"]
        print(f"  [WAIT] Suggested back-off: {wait_s}s (not actually sleeping in example)")

    print("-" * 60)
    print(f"[Hermes Example] Actions used: {ctx.action_count}/{ctx.action_limit}")
    print(f"[Hermes Example] Ledger entries: {len(proto.get_entries())}")


if __name__ == "__main__":
    run_hermes_agent_example()
