#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L0 机器裁判（v0）：对一份提交跑 12 条结构性检查。

用法：
  python judge_l0.py --data data --task tasks/T-0004.json --sub my_submission.json
  python judge_l0.py --data data --tasks tasks --selftest
"""
import argparse
import glob
import json
import os
import sys

OK = {"reviewed", "已核", "published"}
RULES = {"composition", "substitution", "adjunction", "universal_property",
         "transport", "specialization", "induction", "contradiction"}
STEP_KEYS = {"use", "derive", "subgoal", "conclude", "note"}


def load_bricks(data_dir):
    rows = {}
    for f in sorted(glob.glob(os.path.join(data_dir, "*.jsonl"))):
        for line in open(f, encoding="utf-8"):
            r = json.loads(line)
            rows[r["brick_id"]] = r
    return rows


def judge(task, sub, bricks):
    errs = []
    # 1 形状
    if not isinstance(sub, dict):
        return ["提交不是 JSON 对象"], 0
    if sub.get("task_id") != task["task_id"]:
        errs.append("task_id 不匹配")
    if set(sub.get("goal") or []) != set(task["goal"]):
        errs.append("goal 字段与任务不一致")
    steps = sub.get("steps")
    if not isinstance(steps, list):
        return errs + ["steps 必须是数组"], 0

    usable = set(task["usable"])
    goals = set(task["goal"])
    concluded = set()
    used = set()
    binds = {}
    steps_done = 0

    for idx, s in enumerate(steps, 1):
        if not isinstance(s, dict):
            errs.append(f"step{idx}: 不是对象")
            continue
        kinds = [k for k in STEP_KEYS if k in s]
        if len(kinds) != 1:
            errs.append(f"step{idx}: 必须有且只有一个步型键（use/derive/subgoal/conclude/note）")
            continue
        kind = kinds[0]
        if kind == "note":
            continue
        steps_done += 1
        if steps_done > task.get("budget", {}).get("steps", 10 ** 9):
            errs.append(f"step{idx}: 超出步数预算")
        if kind == "use":
            cid = s.get("use")
            if cid not in bricks:
                errs.append(f"step{idx}: 卡片不存在 {cid}")
                continue
            if cid in goals and task.get("type") != "recall":
                errs.append(f"step{idx}: 不能直接 use 目标卡 {cid}（目标要由 conclude 建立）")
                continue
            if cid not in usable:
                errs.append(f"step{idx}: 卡片不在可用集 {cid}")
                continue
            if bricks[cid]["status"] not in OK:
                errs.append(f"step{idx}: 卡片状态未审 {cid}")
            if cid in used:
                errs.append(f"step{idx}: 重复 use {cid}")
            used.add(cid)
            # 依赖闭合：该卡的依赖必须已在可用集或被前面的步骤建立
            for d in bricks[cid].get("deps", []):
                if d not in bricks:
                    continue  # concept id（盒外术语），不要求是卡
                if d not in usable and d not in concluded:
                    errs.append(f"step{idx}: {cid} 的依赖 {d} 未建立也不在可用集")
            b = s.get("bind", {})
            if not isinstance(b, dict):
                errs.append(f"step{idx}: bind 必须是对象")
            else:
                for k, v in b.items():
                    if not isinstance(k, str) or not isinstance(v, str):
                        errs.append(f"step{idx}: bind 键值必须是字符串")
                    if k in binds and binds[k] != v:
                        errs.append(f"step{idx}: 变量 {k} 绑定冲突")
                    binds[k] = v
        elif kind == "derive":
            d = s.get("derive")
            if not isinstance(d, dict):
                errs.append(f"step{idx}: derive 必须是对象")
                continue
            if d.get("rule") not in RULES:
                errs.append(f"step{idx}: 规则不在白名单 {d.get('rule')}")
            frm = d.get("from") or []
            if not isinstance(frm, list) or not frm:
                errs.append(f"step{idx}: derive.from 必须是非空步号数组")
            for j in frm:
                if not isinstance(j, int) or not (1 <= j < idx):
                    errs.append(f"step{idx}: derive.from 引用了无效步号 {j}")
        elif kind == "subgoal":
            cid = s.get("subgoal")
            if cid not in bricks:
                errs.append(f"step{idx}: 子目标卡片不存在 {cid}")
            elif bricks[cid]["status"] not in OK:
                errs.append(f"step{idx}: 子目标状态未审 {cid}")
        elif kind == "conclude":
            cid = s.get("conclude")
            if cid not in goals:
                errs.append(f"step{idx}: conclude 的不是目标卡 {cid}")
                continue
            if cid in concluded:
                errs.append(f"step{idx}: 目标 {cid} 重复 conclude")
            by = s.get("by") or []
            if not isinstance(by, list) or not by:
                errs.append(f"step{idx}: conclude.by 必须是非空步号数组")
            for j in by:
                if not isinstance(j, int) or not (1 <= j < idx):
                    errs.append(f"step{idx}: conclude.by 引用了无效步号 {j}")
            # 目标依赖闭合
            for d in bricks[cid].get("deps", []):
                if d not in bricks:
                    continue
                if d not in usable and d not in concluded and d not in goals:
                    errs.append(f"step{idx}: 目标 {cid} 的依赖 {d} 未建立")
                elif d in goals and d not in concluded:
                    errs.append(f"step{idx}: 目标 {cid} 依赖的目标 {d} 尚未 conclude")
            concluded.add(cid)

    # 10 所有目标必须被 conclude
    for g in goals:
        if g not in concluded:
            errs.append(f"目标 {g} 没有被 conclude")
    return errs, steps_done


def minimal_sub(task, bricks):
    """自测用：对任务构造一个最小合法提交。"""
    goals = list(task["goal"])
    # 按依赖拓扑排序目标
    ordered, seen = [], set()

    def visit(g):
        if g in seen:
            return
        seen.add(g)
        for d in bricks[g].get("deps", []):
            if d in goals:
                visit(d)
        ordered.append(g)

    for g in goals:
        visit(g)
    steps, concl_idx = [], {}
    for cid in task["usable"]:
        steps.append({"use": cid})
    for g in ordered:
        steps.append({"conclude": g, "by": [i + 1 for i in range(len(steps))]})
        concl_idx[g] = len(steps)
    return {"task_id": task["task_id"], "goal": goals, "steps": steps}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    ap.add_argument("--task")
    ap.add_argument("--sub")
    ap.add_argument("--tasks")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()

    bricks = load_bricks(a.data)
    if a.selftest:
        files = sorted(glob.glob(os.path.join(a.tasks, "T-*.json")))
        ok = bad = 0
        for f in files:
            task = json.load(open(f, encoding="utf-8"))
            sub = minimal_sub(task, bricks)
            errs, n = judge(task, sub, bricks)
            if errs:
                bad += 1
                print(f"[FAIL] {task['task_id']}: {errs[:3]}")
            else:
                ok += 1
        # 负面用例：在第一个任务上做 4 种破坏
        t0 = json.load(open(files[0], encoding="utf-8"))
        good = minimal_sub(t0, bricks)
        negs = {
            "bad_id": {**good, "steps": [{"use": "NOPE:ch00:def0.0"}]+good["steps"][1:]},
            "forward_ref": {**good, "steps": good["steps"][:-1] + [{"conclude": t0["goal"][-1], "by": [99]}]},
            "empty": {"task_id": t0["task_id"], "goal": t0["goal"], "steps": []},
            "too_many": {**good, "steps": good["steps"] + [{"note": "x"}] * 0 +
                         [{"use": c} for c in t0["usable"] * 3]},
        }
        bad_probe = 0
        for name, sub in negs.items():
            errs, _ = judge(t0, sub, bricks)
            if errs:
                bad_probe += 1
            else:
                print(f"[FAIL] negative probe accepted: {name}")
        print(f"[selftest] tasks ok {ok}/{len(files)}, bad {bad}; negatives rejected {bad_probe}/{len(negs)}")
        sys.exit(0 if bad == 0 and bad_probe == len(negs) else 1)

    task = json.load(open(a.task, encoding="utf-8"))
    sub = json.load(open(a.sub, encoding="utf-8"))
    errs, n = judge(task, sub, bricks)
    print(json.dumps({"pass": not errs, "errors": errs, "steps": n}, ensure_ascii=False))
    sys.exit(0 if not errs else 1)


if __name__ == "__main__":
    main()
