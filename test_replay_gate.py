# test_replay_gate.py — isolated test, KingDarkMN 🧛
# Dummy data only. No network, no writes. Run: python3 test_replay_gate.py
import replay_gate as g

passed = failed = 0


def check(name, condition):
    global passed, failed
    if condition:
        passed += 1
    else:
        failed += 1
        print("FAIL", name)


def make_trace(kinds):
    entries, prev = [], ""
    for i, kind in enumerate(kinds):
        e = {"seq": i, "kind": kind, "prev": prev, "redacted": True}
        e["hash"] = g.entry_hash(e)
        prev = e["hash"]
        entries.append(e)
    return entries


trace = make_trace(["start", "tool", "close"])
hashes = [e["hash"] for e in trace]
check("valid trace", g.check_trace(trace) == [])
check("valid trace expected", g.check_trace(trace, hashes) == [])
check("drift flagged", g.check_trace(trace, hashes[::-1]) == ["replay_drift_at_0"])
check("empty trace", g.check_trace([]) == ["trace_empty"])
check("not a list", g.check_trace("x") == ["trace_not_a_list"])
check("none trace", g.check_trace(None) == ["trace_not_a_list"])
bad = make_trace(["a", "b"])
bad[1]["seq"] = 5
check("seq gap", any("seq_not_dense" in p for p in g.check_trace(bad)))
bad = make_trace(["a", "b"])
bad[1]["prev"] = "0" * 64
bad[1]["hash"] = g.entry_hash(bad[1])
check("prev mismatch", any("prev_mismatch" in p for p in g.check_trace(bad)))
bad = make_trace(["a"])
bad[0]["prev"] = "f" * 64
bad[0]["hash"] = g.entry_hash(bad[0])
check("genesis prev", "entry_0_prev_not_genesis" in g.check_trace(bad))
bad = make_trace(["a"])
bad[0]["redacted"] = False
bad[0]["hash"] = g.entry_hash(bad[0])
check("unredacted flagged", any("redacted" in p for p in g.check_trace(bad)))
bad = make_trace(["a"])
bad[0]["kind"] = "  "
bad[0]["hash"] = g.entry_hash(bad[0])
check("kind missing", any("kind_missing" in p for p in g.check_trace(bad)))
bad = make_trace(["a"])
bad[0]["hash"] = "Z" * 64
check("hash malformed", any("hash_malformed" in p for p in g.check_trace(bad)))
bad = make_trace(["a"])
bad[0]["hash"] = "a" * 64
check("hash mismatch", any("hash_mismatch" in p for p in g.check_trace(bad)))
check("non-object entry", g.check_trace([7]) != [])
check("bool seq rejected", any("seq" in p for p in g.check_trace(
    [{"seq": True, "kind": "a", "prev": "", "redacted": True,
      "hash": "a" * 64}])))
check("expected not list", "expected_hashes_not_a_list" in g.check_trace(trace, "x"))
check("entry_hash non-dict", g.entry_hash(7) == "")
check("entry_hash stable", g.entry_hash({"a": 1}) == g.entry_hash({"a": 1}))

tasks = [
    {"id": "a", "status": "done", "depends_on": []},
    {"id": "b", "status": "open", "depends_on": ["a"]},
    {"id": "c", "status": "open", "depends_on": ["b"]},
    {"id": "d", "status": "open", "depends_on": []},
]
problems, ready, blocked, critical = g.check_task_graph(tasks)
check("graph clean", problems == [])
check("graph ready", ready == ["b", "d"])
check("graph blocked", blocked == ["c"])
check("graph critical path", critical == 3)
check("graph empty", g.check_task_graph([]) == ([], [], [], 0))
check("graph not list", g.check_task_graph(None)[0] == ["tasks_not_a_list"])
cyc = [{"id": "a", "status": "open", "depends_on": ["b"]},
       {"id": "b", "status": "open", "depends_on": ["a"]}]
p, r, b, c = g.check_task_graph(cyc)
check("cycle flagged", "task_graph_cycle" in p and c == 0)
check("cycle none ready", r == [] and sorted(b) == ["a", "b"])
p, *_ = g.check_task_graph([{"id": "a", "status": "open", "depends_on": ["zz"]}])
check("unknown dep", any("unknown_dependency" in x for x in p))
p, *_ = g.check_task_graph([{"id": "a", "status": "open", "depends_on": ["a"]}])
check("self dep", any("itself" in x for x in p))
p, *_ = g.check_task_graph([{"id": "a", "status": "open"},
                            {"id": "a", "status": "done"}])
check("duplicate id", any("duplicate_id" in x for x in p))
p, *_ = g.check_task_graph([{"id": "a", "status": "maybe"}])
check("bad status", any("status_invalid" in x for x in p))
p, *_ = g.check_task_graph([{"status": "open"}])
check("missing id", any("id_missing" in x for x in p))
p, *_ = g.check_task_graph([7])
check("task not object", any("not_object" in x for x in p))
p, *_ = g.check_task_graph([{"id": "a", "status": "open", "depends_on": "b"}])
check("deps invalid", any("depends_on_invalid" in x for x in p))
deep = [{"id": str(i), "status": "open",
         "depends_on": [str(i - 1)] if i else []} for i in range(500)]
p, r, b, c = g.check_task_graph(deep)
check("deep chain no recursion error", p == [] and c == 500)

check("provenance clean", g.check_provenance(
    {"ai_generated": True, "label": "ai_generated",
     "manifest_sha256": "a" * 64}) == [])
check("provenance human clean", g.check_provenance({"ai_generated": False}) == [])
check("label stripped", "provenance_label_stripped" in g.check_provenance(
    {"label_stripped": True}))
check("ai unlabelled", "ai_content_unlabelled" in g.check_provenance(
    {"ai_generated": True, "manifest_sha256": "a" * 64}))
check("ai edited unlabelled", "ai_content_unlabelled" in g.check_provenance(
    {"ai_edited_substantially": True, "manifest_sha256": "a" * 64}))
check("manifest malformed", "manifest_hash_malformed" in g.check_provenance(
    {"manifest_sha256": "xyz"}))
check("manifest missing unexplained",
      "manifest_missing_unexplained" in g.check_provenance(
          {"ai_generated": True, "label": "ai_generated"}))
check("manifest unavailable disclosed", g.check_provenance(
    {"ai_generated": True, "label": "ai_generated",
     "manifest_unavailable": True}) == [])
check("provenance not object", g.check_provenance([]) == ["provenance_not_object"])

check("read free", g.check_action({"class": "read"}) == [])
check("write approved", g.check_action(
    {"class": "write", "approved": True}) == [])
check("write unapproved", g.check_action({"class": "write"}) ==
      ["write_without_approval"])
check("destructive unapproved", "destructive_without_approval" in
      g.check_action({"class": "destructive", "rollback_plan": "restore"}))
check("destructive no rollback", "destructive_without_rollback_plan" in
      g.check_action({"class": "destructive", "approved": True}))
check("destructive ok", g.check_action(
    {"class": "destructive", "approved": True,
     "rollback_plan": "restore snapshot"}) == [])
check("settings no dry run", "settings_change_without_dry_run" in
      g.check_action({"class": "write", "approved": True,
                      "changes_settings": True}))
check("settings dry run ok", g.check_action(
    {"class": "write", "approved": True, "changes_settings": True,
     "dry_run_done": True, "least_privilege": True}) == [])
check("settings no least privilege", "settings_change_without_least_privilege"
      in g.check_action({"class": "write", "approved": True,
                         "changes_settings": True, "dry_run_done": True}))
check("bad class", g.check_action({"class": "admin"}) == ["action_class_invalid"])
check("third party scope", "action_scope_not_own_or_authorized" in
      g.check_action({"class": "read", "scope": "third_party"}))
check("action not object", g.check_action(None) == ["action_not_object"])

brief = {"task": "t", "checkpoint_path": "c.md", "done_list": ["a"],
         "next_step": "b"}
check("handover clean", g.check_handover(brief) == [])
check("handover missing task", "handover_task_missing" in
      g.check_handover({**brief, "task": " "}))
check("handover missing checkpoint", "handover_checkpoint_path_missing" in
      g.check_handover({**brief, "checkpoint_path": None}))
check("handover missing next", "handover_next_step_missing" in
      g.check_handover({**brief, "next_step": ""}))
check("handover done invalid", "handover_done_list_invalid" in
      g.check_handover({**brief, "done_list": "a"}))
check("handover repeat", "handover_repeats_completed_work" in
      g.check_handover({**brief, "repeat_completed": True}))
check("handover next done", "handover_next_already_done" in
      g.check_handover({**brief, "next_step": "a"}))
check("handover not object", g.check_handover(7) == ["handover_not_object"])

check("batch clean", g.check_atomic_batch([{"id": "a"}, {"id": "b"}], eviction_disclosed=True) == ([], 2))
check("batch eviction undisclosed", g.check_atomic_batch([{"id": "a"}]) == (["storage_eviction_not_disclosed"], 0))
check("batch empty", g.check_atomic_batch([]) == ([], 0))
p, applied = g.check_atomic_batch([{"id": "a"}, {"id": "a"}], eviction_disclosed=True)
check("batch duplicate rolls back", applied == 0 and p != [])
p, applied = g.check_atomic_batch([{"id": "a"}], existing_ids=["a"], eviction_disclosed=True)
check("batch existing rolls back", applied == 0 and p != [])
p, applied = g.check_atomic_batch([{"id": "a"}, {"name": "x"}], eviction_disclosed=True)
check("batch invalid rolls back all", applied == 0 and p != [])
check("batch not list", g.check_atomic_batch("x") == (["batch_not_a_list"], 0))
check("batch row not object", g.check_atomic_batch([7], eviction_disclosed=True)[1] == 0)
check("version", g.VERSION == "1.13.0")

# Hardening after review slice 2: strict bools, caps, no raised exceptions.
check("surrogate hash empty", g.entry_hash({"a": "\ud800"}) == "")
deep = cur = {}
for _ in range(60):
    cur["x"] = {}; cur = cur["x"]
check("deep nesting hash empty", g.entry_hash(deep) == "")
check("set value rejected", g.entry_hash({"a": {1, 2}}) == "")
check("tuple value rejected", g.entry_hash({"a": (1, 2)}) == "")
check("int key rejected", g.entry_hash({1: "x"}) == "")
check("bytes rejected", g.entry_hash({"a": b"x"}) == "")
check("float seq rejected", any("seq" in x for x in g.check_trace(
    [{"seq": 0.0, "kind": "a", "prev": "", "redacted": True,
      "hash": "a" * 64}])))
check("ai_generated 1 flagged", g.check_provenance({"ai_generated": 1}) != [])
check("label_stripped 1 flagged", g.check_provenance({"label_stripped": 1}) != [])
check("changes_settings 1 flagged", g.check_action(
    {"class": "read", "changes_settings": 1}) != [])
check("repeat_completed 1 flagged", g.check_handover(
    {**brief, "repeat_completed": 1}) != [])
check("approved 1 flagged", g.check_action(
    {"class": "write", "approved": 1}) != [])
for plan in (False, 0, {}, "   ", [""], "ab"):
    check(f"empty rollback {plan!r}", "destructive_without_rollback_plan" in
          g.check_action({"class": "destructive", "approved": True,
                          "rollback_plan": plan}))
check("rollback list ok", g.check_action(
    {"class": "destructive", "approved": True,
     "rollback_plan": ["restore"]}) == [])
check("kind too long", any("kind_missing" in x for x in g.check_trace(
    [{"seq": 0, "kind": "k" * 3000, "prev": "", "redacted": True,
      "hash": "a" * 64}])))
p, *_ = g.check_task_graph([{"id": "a", "status": "open",
                            "depends_on": ["b"] * 2000}])
check("deps too many", any("depends_on_invalid" in x for x in p))
p, r, b, c = g.check_task_graph([{"id": "a", "status": "done"},
                                 {"id": "b", "status": "open",
                                  "depends_on": ["a", "a"]}])
check("deps deduped", p == [] and r == ["b"])
check("expected too large", "expected_hashes_too_large" in
      g.check_trace(trace, ["a" * 64] * 10001))
check("done_list too large", "handover_done_list_invalid" in
      g.check_handover({**brief, "done_list": ["x"] * 1001}))
check("untrimmed row id", g.check_atomic_batch([{"id": " a"}], eviction_disclosed=True)[1] == 0)

# Hardening round 2: exact types, byte/edge/problem budgets.
class EvilEq:
    def __eq__(self, other): raise RuntimeError("eq")
    __hash__ = object.__hash__
class EvilBool:
    def __bool__(self): raise RuntimeError("bool")
class EvilDict(dict):
    def get(self, *a): raise RuntimeError("get")
class EvilList(list):
    def __iter__(self): raise RuntimeError("iter")
check("evil eq class", g.check_action({"class": EvilEq()}) == ["action_class_invalid"])
check("evil bool approved", "approved_not_bool" in g.check_action(
    {"class": "write", "approved": EvilBool()}))
check("evil dict provenance", g.check_provenance(EvilDict()) == ["provenance_not_object"])
check("evil list trace", g.check_trace(EvilList()) == ["trace_not_a_list"])
check("approved false-string", "write_without_approval" in g.check_action(
    {"class": "write", "approved": "false"}))
s = "x" * 20000
check("byte budget", g.entry_hash({f"k{i}": [s] * 9 for i in range(800)}) == "")
check("rollback huge list", "destructive_without_rollback_plan" in g.check_action(
    {"class": "destructive", "approved": True, "rollback_plan": ["restore"] * 200}))
check("rollback thin item", "destructive_without_rollback_plan" in g.check_action(
    {"class": "destructive", "approved": True, "rollback_plan": ["x"]}))
deps = [f"unknown-{j}" for j in range(1000)]
p, *_ = g.check_task_graph([{"id": f"t{i}", "status": "open",
                            "depends_on": deps} for i in range(200)])
check("problems capped", len(p) <= 25 and "task_graph_too_many_edges" in p)
check("nfc duplicate batch", g.check_atomic_batch(
    [{"id": "\u00e9"}, {"id": "e\u0301"}], eviction_disclosed=True)[1] == 0)
check("existing non-str", g.check_atomic_batch(
    [{"id": "a"}], existing_ids=[1], eviction_disclosed=True)[1] == 0)

# Hardening round 3: eq-safe, byte budget, caps, NFC order, surrogates.
check("evil eq key", g.entry_hash({EvilEq(): 1}) == "")
check("evil eq prev", g.check_trace(
    [{"seq": 0, "kind": "a", "prev": EvilEq(), "redacted": True,
      "hash": "a" * 64}]) != [])
check("evil eq expected", g.check_trace(trace, [EvilEq()]) != [])
check("evil eq status", g.check_task_graph(
    [{"id": "a", "status": EvilEq()}])[0] != [])
check("evil eq label", g.check_provenance(
    {"ai_generated": True, "label": EvilEq(),
     "manifest_sha256": "a" * 64}) != [])
check("byte budget emoji", g.entry_hash(
    {f"k{i}": "\U0001f600" * 20000 for i in range(9)}) == "")
p, *_ = g.check_task_graph([{"id": "t" * 2000, "status": "bad"}] * 1 +
                           [{"id": f"t{i}", "status": "bad"}
                            for i in range(9999)])
check("problems capped global", len(p) <= 101)
p, r, b, c = g.check_task_graph(
    [{"id": f"t{i}", "status": "open", "depends_on": deps}
     for i in range(200)])
check("edges early reject", "task_graph_too_many_edges" in p and r == [])
check("nfc reverse order", g.check_task_graph(
    [{"id": "e\u0301", "status": "open"},
     {"id": "\u00e9", "status": "open"}])[0] != [])
check("surrogate task id", g.check_task_graph(
    [{"id": "\ud800", "status": "open"}])[0] != [])
check("surrogate row id", g.check_atomic_batch(
    [{"id": "\ud800"}], eviction_disclosed=True)[1] == 0)

# Hardening round 4: eq-safe actual/keys, surrogate existing.
check("evil eq actual hash", g.check_trace(
    [{"seq": 0, "kind": "a", "prev": "", "redacted": True,
      "hash": EvilEq()}], ["a" * 64]) != [])
class Collide:
    def __hash__(self): return hash("seq")
    def __eq__(self, other): raise RuntimeError("eq")
check("colliding key trace", g.check_trace([{Collide(): 1}]) != [])
check("colliding key action", g.check_action({Collide(): 1}) != [])
check("surrogate existing", g.check_atomic_batch(
    [{"id": "a"}], existing_ids=["\ud800"],
    eviction_disclosed=True)[1] == 0)
p, *_ = g.check_task_graph([{"id": "a", "status": "open",
                            "depends_on": ["\ud800"]}])
check("surrogate dep problem encodable",
      all(x.encode("utf-8") for x in p) and p != [])

print(f"{passed}/{passed + failed}")
raise SystemExit(1 if failed else 0)
