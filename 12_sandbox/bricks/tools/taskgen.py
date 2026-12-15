#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从积木库生成任务包（v0）。

规则：
- 只从 status ∈ {reviewed, 已核, published} 的卡片里取目标；
- L1：一个目标，可用集 = 它的直接依赖（同状态）；
- L2：两个目标，且第二个目标依赖第一个；
- L3：三个目标构成链（A 依赖 B、B 依赖 C）；
- 每个任务校验：目标/可用卡都存在、状态合格、依赖闭合、无自引用。

用法：
  python taskgen.py --data data --out tasks --n 10
"""
import argparse
import glob
import json
import os


OK = {"reviewed", "已核", "published"}
KINDS = {"theorem", "lemma", "proposition", "corollary"}


def load(data_dir):
    rows = {}
    for f in sorted(glob.glob(os.path.join(data_dir, "*.jsonl"))):
        for line in open(f, encoding="utf-8"):
            r = json.loads(line)
            rows[r["brick_id"]] = r
    return rows


def usable_of(rows, goal_ids):
    """目标的所有依赖闭包（一层），只取合格状态的卡。"""
    out, stack = set(), list(goal_ids)
    while stack:
        g = stack.pop()
        for d in rows[g].get("deps", []):
            if d in rows and rows[d]["status"] in OK and d not in out and d not in goal_ids:
                out.add(d)
                stack.append(d)
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    ap.add_argument("--out", default="tasks")
    ap.add_argument("--n", type=int, default=10)
    a = ap.parse_args()

    rows = load(a.data)
    cand = [r for r in rows.values()
            if r["status"] in OK and r["kind"] in KINDS and r.get("deps")]
    cand.sort(key=lambda r: r["brick_id"])

    tasks, used = [], set()

    def add(goals, level):
        if len(tasks) >= a.n:
            return
        key = tuple(goals)
        if key in used:
            return
        for g in goals:
            if rows[g]["status"] not in OK or rows[g]["kind"] not in KINDS:
                return
        usable = usable_of(rows, set(goals))
        if not usable:
            return
        # 每个目标的依赖必须全部可满足（在 usable 或 goals 中）
        for g in goals:
            for d in rows[g].get("deps", []):
                if d not in usable and d not in goals:
                    return
        used.add(key)
        tasks.append({
            "task_id": f"T-{len(tasks)+1:04d}",
            "level": level,
            "goal": list(goals),
            "usable": usable,
            "budget": {"steps": 6 * len(goals) + 4},
            "hidden": list(goals),
            "manual": "12_sandbox/bricks/manual/manual_v0.md",
        })

    # L2 链：A 依赖 B
    for g in cand:
        if len(tasks) >= a.n:
            break
        for d in g["deps"]:
            if d in rows and rows[d]["status"] in OK and rows[d]["kind"] in KINDS:
                add([g["brick_id"], d], 2)
                break
    # L3 链：A→B→C
    for g in cand:
        if len(tasks) >= a.n:
            break
        for d in g["deps"]:
            if d in rows and rows[d]["status"] in OK and rows[d]["kind"] in KINDS:
                for e in rows[d]["deps"]:
                    if e in rows and rows[e]["status"] in OK and rows[e]["kind"] in KINDS:
                        add([g["brick_id"], d, e], 3)
                        break
                break
    # 补 L1
    for g in cand:
        if len(tasks) >= a.n:
            break
        add([g["brick_id"]], 1)

    os.makedirs(a.out, exist_ok=True)
    for t in tasks:
        with open(os.path.join(a.out, t["task_id"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(t, f, ensure_ascii=False, indent=1)

    # 校验
    errs = []
    for t in tasks:
        for cid in t["goal"] + t["usable"]:
            if cid not in rows:
                errs.append(f"{t['task_id']}: 卡片不存在 {cid}")
            elif rows[cid]["status"] not in OK:
                errs.append(f"{t['task_id']}: 卡片状态不合格 {cid}")
        if set(t["goal"]) & set(t["usable"]):
            errs.append(f"{t['task_id']}: 目标出现在可用集")
    print(f"[ok] {len(tasks)} tasks -> {a.out}")
    for t in tasks:
        print(f"  {t['task_id']} L{t['level']} goal={t['goal']} usable={len(t['usable'])}")
    if errs:
        print("ERRORS:", *errs[:10], sep="\n  ")
        raise SystemExit(1)
    print("OK: 0 errors")


if __name__ == "__main__":
    main()
