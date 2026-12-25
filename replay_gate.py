# replay_gate.py — optional shape gate, KingDarkMN 🧛
# Standard library only. No network, no writes, nothing runs it automatically.
# It checks the shape and consistency of replay traces, remedy-task graphs,
# provenance labels, action classes, handover briefs and atomic batches.
# It never checks the truth of claims. Malformed input is reported as a
# problem, never raised.
# Version: 1.14.0
# Original: https://github.com/KingDarkMN0/king-error-compensation
import hashlib
import json
import unicodedata

VERSION = "1.14.0"
_MAX_ITEMS = 10000
_MAX_SUB = 1000
_MAX_TEXT = 2000
_MAX_DEPTH = 20
_HEX = set("0123456789abcdef")


def _flag(record, key, problems, danger=False):
    """Strict boolean flag, exact types only, never calls bool() on input.

    A non-bool is flagged; for a danger flag it counts as present, for an
    approval flag it counts as absent. Either way it is never trusted.
    """
    value = record.get(key)
    if value is None or value is False:
        return False
    if value is True:
        return True
    problems.append(f"{key}_not_bool")
    return danger


def _is_list(value):
    return type(value) in (list, tuple)


def _cap(problems):
    if len(problems) <= 100:
        return problems
    return problems[:100] + [f"problems_truncated_total_{len(problems)}"]


def _short(value):
    if type(value) is not str:
        return "?"
    return value[:64].encode("utf-8", "replace").decode("utf-8")


def _keys_ok(record):
    return all(type(k) is str for k in record)


def _valid_json(value, depth=0, budget=None):
    if budget is None:
        budget = [_MAX_ITEMS, 200000]
    budget[0] -= 1
    if budget[0] < 0 or depth > _MAX_DEPTH:
        return False
    if value is None or type(value) is bool:
        return True
    if type(value) is int:
        return True
    if type(value) is float:
        return value == value and value not in (float("inf"), float("-inf"))
    if type(value) is str:
        if len(value) > 20000:
            return False
        try:
            cost = len(json.dumps(value, ensure_ascii=False).encode("utf-8"))
        except (UnicodeEncodeError, ValueError):
            return False
        budget[1] -= cost
        if budget[1] < 0:
            return False
        try:
            value.encode("utf-8")
        except UnicodeEncodeError:
            return False
        return True
    if type(value) is list:
        return len(value) <= _MAX_SUB and all(
            _valid_json(v, depth + 1, budget) for v in value)
    if type(value) is dict:
        return len(value) <= _MAX_SUB and all(
            type(k) is str and _valid_json(k, depth + 1, budget)
            and _valid_json(v, depth + 1, budget)
            for k, v in value.items())
    return False


def _is_hash(value):
    return (
        type(value) is str
        and len(value) == 64
        and all(c in _HEX for c in value.lower())
        and value == value.lower()
    )


def entry_hash(entry):
    """sha256 of the canonical JSON of one trace entry without its hash."""
    if type(entry) is not dict:
        return ""
    if not all(type(k) is str for k in entry):
        return ""
    body = {k: v for k, v in entry.items() if k != "hash"}
    if not _valid_json(body):
        return ""
    try:
        raw = json.dumps(body, sort_keys=True, ensure_ascii=False)
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()
    except (TypeError, ValueError, UnicodeEncodeError, RecursionError):
        return ""


def check_trace(entries, expected_hashes=None):
    """Offline replay trace: dense seq, hash chain, redaction, drift.

    Each entry: {seq:int, kind:str, prev:str, hash:str, redacted:bool}.
    The first entry's prev must be "" or 64 zeros. Returns problem codes.
    """
    problems = []
    if not _is_list(entries):
        return ["trace_not_a_list"]
    if len(entries) > _MAX_ITEMS:
        return ["trace_too_large"]
    if not entries:
        return ["trace_empty"]
    prev_hash = None
    for i, entry in enumerate(entries):
        if type(entry) is not dict or not _keys_ok(entry):
            problems.append(f"entry_{i}_not_object")
            prev_hash = None
            continue
        if type(entry.get("seq")) is not int or entry.get("seq") != i:
            problems.append(f"entry_{i}_seq_not_dense")
        kind = entry.get("kind")
        if type(kind) is not str or not kind.strip() or len(kind) > _MAX_TEXT:
            problems.append(f"entry_{i}_kind_missing")
        if entry.get("redacted") is not True:  # strict: 1 is not True
            problems.append(f"entry_{i}_not_marked_redacted")
        prev = entry.get("prev")
        if type(prev) is not str:
            problems.append(f"entry_{i}_prev_not_string")
            prev = None
        if i == 0:
            if prev not in ("", "0" * 64):
                problems.append("entry_0_prev_not_genesis")
        elif prev_hash is not None and prev != prev_hash:
            problems.append(f"entry_{i}_prev_mismatch")
        h = entry.get("hash")
        if not _is_hash(h):
            problems.append(f"entry_{i}_hash_malformed")
            prev_hash = None
        else:
            if h != entry_hash(entry):
                problems.append(f"entry_{i}_hash_mismatch")
            prev_hash = h
    if expected_hashes is not None:
        if not _is_list(expected_hashes):
            problems.append("expected_hashes_not_a_list")
        elif len(expected_hashes) > _MAX_ITEMS:
            problems.append("expected_hashes_too_large")
        else:
            actual = [
                (e.get("hash") if type(e.get("hash")) is str else None)
                if type(e) is dict and _keys_ok(e) else None
                for e in entries
            ]
            expected = [x if type(x) is str else None
                        for x in expected_hashes]
            if expected != actual:
                at = next((i for i, (a, b) in enumerate(
                    zip(expected, actual)) if a != b),
                    min(len(expected), len(actual)))
                problems.append(f"replay_drift_at_{at}")
    return _cap(problems)


def check_task_graph(tasks):
    """Remedy-task dependency graph: ready, blocked, cycles, critical path.

    Each task: {id:str, status:'done'|'open', depends_on:[id,...]}.
    Returns (problems, ready_ids, blocked_ids, critical_path_length).
    A cycle or unknown dependency is a problem, never silently dropped.
    """
    if not _is_list(tasks):
        return ["tasks_not_a_list"], [], [], 0
    if len(tasks) > _MAX_ITEMS:
        return ["tasks_too_large"], [], [], 0
    problems = []
    by_id = {}
    seen_norm = set()
    edge_total = 0
    for i, task in enumerate(tasks):
        if type(task) is not dict or not _keys_ok(task):
            problems.append(f"task_{i}_not_object")
            continue
        tid = task.get("id")
        if type(tid) is not str or not tid.strip() or len(tid) > _MAX_TEXT:
            problems.append(f"task_{i}_id_missing")
            continue
        if tid != tid.strip():
            problems.append(f"task_{_short(tid)}_id_not_trimmed")
        if tid in by_id:
            problems.append(f"task_{_short(tid)}_duplicate_id")
            continue
        if type(task.get("status")) is not str or task.get("status") not in ("done", "open"):
            problems.append(f"task_{_short(tid)}_status_invalid")
        deps = task.get("depends_on", [])
        if (not _is_list(deps) or len(deps) > _MAX_SUB
                or not all(type(d) is str and len(d) <= _MAX_TEXT
                           for d in deps)):
            problems.append(f"task_{_short(tid)}_depends_on_invalid")
            deps = []
        deps = list(dict.fromkeys(deps))
        edge_total += len(deps)
        if edge_total > 100000:
            problems.append("task_graph_too_many_edges")
            return _cap(problems), [], [], 0
        if tid in deps:
            problems.append(f"task_{_short(tid)}_depends_on_itself")
        try:
            tid.encode("utf-8")
        except UnicodeEncodeError:
            problems.append(f"task_{i}_id_not_utf8")
            continue
        norm = unicodedata.normalize("NFC", tid)
        if norm in seen_norm:
            problems.append(f"task_{_short(tid)}_duplicate_id_nfc")
        seen_norm.add(norm)
        status = task.get("status")
        by_id[tid] = {"status": status if type(status) is str else None, "deps": list(deps)}
    total_edges = sum(len(task["deps"]) for task in by_id.values())
    if total_edges > 100000:
        problems.append("task_graph_too_many_edges")
        return _cap(problems), [], [], 0
    unknown = 0
    for tid, task in by_id.items():
        for dep in task["deps"]:
            if dep not in by_id:
                unknown += 1
                if unknown <= 20:
                    problems.append(
                        f"task_{_short(tid)}_unknown_dependency_{_short(dep)}")
    if unknown > 20:
        problems.append(f"task_unknown_dependencies_total_{unknown}")
    # Cycle detection + longest path by iterative DFS with colours.
    colour = {}
    longest = {}
    has_cycle = False
    for start in by_id:
        if colour.get(start) == 2:
            continue
        stack = [(start, iter(by_id[start]["deps"]))]
        colour[start] = 1
        path = [start]
        while stack:
            node, it = stack[-1]
            advanced = False
            for dep in it:
                if dep not in by_id:
                    continue
                if colour.get(dep) == 1:
                    has_cycle = True
                    continue
                if colour.get(dep, 0) == 0:
                    colour[dep] = 1
                    stack.append((dep, iter(by_id[dep]["deps"])))
                    path.append(dep)
                    advanced = True
                    break
            if not advanced:
                stack.pop()
                path.pop()
                colour[node] = 2
                known = [longest[d] for d in by_id[node]["deps"] if d in longest]
                longest[node] = 1 + (max(known) if known else 0)
    if has_cycle:
        problems.append("task_graph_cycle")
    ready, blocked = [], []
    for tid in sorted(by_id):
        task = by_id[tid]
        if task["status"] != "open":
            continue
        deps_done = all(
            dep in by_id and by_id[dep]["status"] == "done"
            for dep in task["deps"]
        )
        (ready if deps_done else blocked).append(tid)
    critical = 0 if has_cycle else (max(longest.values()) if longest else 0)
    return _cap(problems), ready, blocked, critical


def check_provenance(record):
    """Provenance/AI label: never stripped, AI-made content stays labelled."""
    if type(record) is not dict or not _keys_ok(record):
        return ["provenance_not_object"]
    problems = []
    if _flag(record, "label_stripped", problems, danger=True):
        problems.append("provenance_label_stripped")
    ai_made = _flag(record, "ai_generated", problems, danger=True) or _flag(
        record, "ai_edited_substantially", problems, danger=True)
    label = record.get("label")
    if ai_made and (type(label) is not str
                    or label not in ("ai_generated", "ai_edited")):
        problems.append("ai_content_unlabelled")
    manifest = record.get("manifest_sha256")
    if manifest is not None and not _is_hash(manifest):
        problems.append("manifest_hash_malformed")
    if ai_made and manifest is None and not _flag(
            record, "manifest_unavailable", problems):
        problems.append("manifest_missing_unexplained")
    return _cap(problems)


def check_action(action):
    """Capability class gate: read free, write/destructive need approval,
    a settings change needs a dry run first. Flag only, never execute."""
    if type(action) is not dict or not _keys_ok(action):
        return ["action_not_object"]
    problems = []
    cls = action.get("class")
    if type(cls) is not str or cls not in ("read", "write", "destructive"):
        return ["action_class_invalid"]
    if cls in ("write", "destructive") and not _flag(
            action, "approved", problems):
        problems.append(f"{cls}_without_approval")
    plan = action.get("rollback_plan")
    plan_ok = (type(plan) is str and 3 <= len(plan.strip())
               and len(plan) <= _MAX_TEXT) or (
        _is_list(plan) and 0 < len(plan) <= 100 and all(
            type(x) is str and len(x.strip()) >= 3 and len(x) <= _MAX_TEXT
            for x in plan))
    if cls == "destructive" and not plan_ok:
        problems.append("destructive_without_rollback_plan")
    if _flag(action, "changes_settings", problems, danger=True):
        if not _flag(action, "dry_run_done", problems):
            problems.append("settings_change_without_dry_run")
        if not _flag(action, "least_privilege", problems):
            problems.append("settings_change_without_least_privilege")
    scope = action.get("scope")
    if scope is not None and (type(scope) is not str or scope not in
                              ("own", "explicitly_authorized")):
        problems.append("action_scope_not_own_or_authorized")
    return _cap(problems)


def check_handover(brief):
    """Session/driver-change brief: task, checkpoint, done, next, no repeat."""
    if type(brief) is not dict or not _keys_ok(brief):
        return ["handover_not_object"]
    problems = []
    for field in ("task", "checkpoint_path", "next_step"):
        value = brief.get(field)
        if (type(value) is not str or not value.strip()
                or len(value) > _MAX_TEXT):
            problems.append(f"handover_{field}_missing")
    done = brief.get("done_list")
    if (not _is_list(done) or len(done or []) > _MAX_SUB
            or not all(type(x) is str and len(x) <= _MAX_TEXT
                       for x in (done or []))):
        problems.append("handover_done_list_invalid")
        done = []
    if _flag(brief, "repeat_completed", problems, danger=True):
        problems.append("handover_repeats_completed_work")
    next_step = brief.get("next_step")
    if type(next_step) is str and next_step in done:
        problems.append("handover_next_already_done")
    return _cap(problems)


def check_atomic_batch(rows, existing_ids=(), eviction_disclosed=False):
    """All-or-nothing local batch: any invalid/duplicate row rolls back all.

    Returns (problems, applied_count). applied_count is 0 on any problem,
    so a half-applied ledger batch is never reported as done. A local store
    can also be evicted under storage pressure: that risk is disclosed by
    the caller, never treated as proof of permanence.
    """
    if not _is_list(rows):
        return ["batch_not_a_list"], 0
    if rows and eviction_disclosed is not True:
        return ["storage_eviction_not_disclosed"], 0
    if len(rows) > _MAX_ITEMS:
        return ["batch_too_large"], 0
    if type(existing_ids) not in (list, tuple, set, frozenset):
        return ["existing_ids_invalid"], 0
    if not all(type(x) is str for x in existing_ids):
        return ["existing_ids_invalid"], 0
    try:
        for x in existing_ids:
            x.encode("utf-8")
    except UnicodeEncodeError:
        return ["existing_ids_invalid"], 0
    if len(existing_ids) > _MAX_ITEMS:
        return ["existing_ids_too_large"], 0
    problems = []
    seen = set()
    existing = {unicodedata.normalize("NFC", x) for x in existing_ids}
    for i, row in enumerate(rows):
        if type(row) is not dict or not _keys_ok(row):
            problems.append(f"row_{i}_not_object")
            continue
        rid = row.get("id")
        if type(rid) is not str or not rid.strip() or len(rid) > _MAX_TEXT:
            problems.append(f"row_{i}_id_missing")
            continue
        if rid != rid.strip():
            problems.append(f"row_{_short(rid)}_id_not_trimmed")
        try:
            rid.encode("utf-8")
        except UnicodeEncodeError:
            problems.append(f"row_{i}_id_not_utf8")
            continue
        norm = unicodedata.normalize("NFC", rid)
        if norm in seen:
            problems.append(f"row_{_short(rid)}_duplicate_in_batch")
        if norm in existing:
            problems.append(f"row_{_short(rid)}_already_exists")
        seen.add(norm)
    if problems:
        return _cap(problems), 0
    return [], len(rows)
