# -*- coding: utf-8 -*-
"""生成 level-0 `recall` 任务：目标是一张已审定义卡，可用集就是它本身；提交 = use 它 + conclude。
用来验证 L0/L1 判分链路能给出正例（不是数学装配题）。"""
import glob, json, os, sys

root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
data = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
tasks = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tasks")
rows = []
for f in sorted(glob.glob(os.path.join(data, "*.jsonl"))):
    rows += [json.loads(l) for l in open(f, encoding="utf-8")]
seen = set()
for f in glob.glob(os.path.join(tasks, "T-*.json")):
    t = json.load(open(f, encoding="utf-8"))
    seen.add(tuple(t["goal"]))
cands = [r for r in rows if r["kind"] == "definition" and r["status"] in ("reviewed", "已核", "published")
         and not r.get("deps") and tuple([r["brick_id"]]) not in seen]
n = 0
for r in cands:
    if n >= 10: break
    n += 1
    tid = "T-%04d" % (12 + n)
    t = {"task_id": tid, "level": 0, "type": "recall", "goal": [r["brick_id"]], "usable": [r["brick_id"]],
         "budget": {"steps": 4}, "hidden": [r["brick_id"]], "manual": "12_sandbox/bricks/manual/manual_v0.md"}
    json.dump(t, open(os.path.join(tasks, tid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(tid, r["brick_id"], r["kind"], r["statement_zh"][:40])
print("recall tasks", n)
