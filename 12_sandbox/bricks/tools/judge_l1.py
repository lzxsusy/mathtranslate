#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L1 双裁判的「取证 + 打分」脚手架（不直接调模型）。

流程：
  1) build_packet：把一份提交拆成逐步证据包（步型、引用的卡片陈述、依赖的卡片陈述、目标陈述）；
  2) make_prompts：给两个裁判各生成一份提示词（J1 严格逻辑 / J2 译文忠实）；
  3) aggregate：汇总两份裁判 JSON，算逐步通过、双裁判一致性、Cohen kappa。

裁判回包格式（每步 0/1/2：0=错，1=部分/可接受有小缺口，2=对）：
  {"step_scores": {"1": 2, "2": 1}, "goal_ok": true, "reason": "..."}

用法：
  python judge_l1.py --data data --task tasks/T-0003.json --sub tasks/ref/T-0003.json --out-dir l1_packets
  python judge_l1.py --aggregate j1.json j2.json
"""
import argparse
import glob
import json
import os
import sys


def load_bricks(data_dir):
    rows = {}
    for f in sorted(glob.glob(os.path.join(data_dir, "*.jsonl"))):
        for line in open(f, encoding="utf-8"):
            r = json.loads(line)
            rows[r["brick_id"]] = r
    return rows


def _card(rows, cid):
    r = rows.get(cid)
    if not r:
        return {"brick_id": cid, "missing": True}
    return {"brick_id": cid, "kind": r["kind"], "status": r["status"],
            "statement_zh": r["statement_zh"], "anchors": r["anchors"]}


def build_packet(task, sub, rows):
    steps = []
    for i, s in enumerate(sub.get("steps", []), 1):
        kind = next((k for k in ("use", "derive", "subgoal", "conclude", "note") if k in s), "?")
        cards = []
        if kind in ("use", "subgoal"):
            cards.append(_card(rows, s[kind]))
        elif kind == "conclude":
            cards.append(_card(rows, s["conclude"]))
        steps.append({"index": i, "kind": kind, "raw": s, "cards": cards})
    return {
        "task_id": task["task_id"],
        "level": task.get("level"),
        "goal": [_card(rows, g) for g in task["goal"]],
        "usable": [_card(rows, u) for u in task.get("usable", [])],
        "steps": steps,
        "budget": task.get("budget"),
    }


RUBRIC = """你是一位证明裁判。只依据给你的卡片陈述与步骤打分，不引入盒外知识。
对每一步给 0/1/2：
  2 = 该步合法且其结论在卡片陈述下成立；
  1 = 方向对但有可补的小缺口（例如只给出对象层面、省略显然的验证）；
  0 = 错误、循环、或引用的卡片并不支持这一步。
只输出 JSON：{"step_scores": {"<步号>": 0|1|2, ...}, "goal_ok": true|false, "reason": "<=120字"}"""

PROMPTS = {
    "J1": "【裁判 J1 · 严格逻辑】关注：步型是否合规、依赖是否被真正建立、有无循环或跳跃。\n" + RUBRIC,
    "J2": "【裁判 J2 · 译文忠实】关注：每一步是否忠实于所引卡片的原文陈述，有没有夸大结论/偷换条件。\n" + RUBRIC,
}


def make_prompts(packet):
    body = json.dumps(packet, ensure_ascii=False, indent=1)
    return {k: v + "\n\n===== 取证包 =====\n" + body for k, v in PROMPTS.items()}


def aggregate(j1, j2):
    s1, s2 = j1.get("step_scores", {}), j2.get("step_scores", {})
    keys = sorted(set(s1) | set(s2), key=lambda x: int(x))
    per = {}
    for k in keys:
        a, b = s1.get(k), s2.get(k)
        per[k] = {"J1": a, "J2": b, "merge": min(a, b) if a is not None and b is not None else None}
    # Cohen kappa（step 层面：>=1 记通过）
    vals = [(1 if s1[k] >= 1 else 0, 1 if s2.get(k, 0) >= 1 else 0) for k in keys if k in s1 and k in s2]
    n = len(vals)
    if n:
        po = sum(1 for a, b in vals if a == b) / n
        p1 = sum(a for a, _ in vals) / n
        p2 = sum(b for _, b in vals) / n
        pe = p1 * p2 + (1 - p1) * (1 - p2)
        kappa = (po - pe) / (1 - pe) if pe != 1 else 1.0
    else:
        po, kappa = 0.0, 0.0
    goal_ok = bool(j1.get("goal_ok")) and bool(j2.get("goal_ok"))
    return {"steps": per, "goal_ok": goal_ok, "agreement": round(po, 3), "kappa": round(kappa, 3),
            "n_steps": n}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    ap.add_argument("--task")
    ap.add_argument("--sub")
    ap.add_argument("--out-dir", default="l1_packets")
    ap.add_argument("--aggregate", nargs=2, metavar=("J1_JSON", "J2_JSON"))
    a = ap.parse_args()

    if a.aggregate:
        j1 = json.load(open(a.aggregate[0], encoding="utf-8"))
        j2 = json.load(open(a.aggregate[1], encoding="utf-8"))
        print(json.dumps(aggregate(j1, j2), ensure_ascii=False, indent=1))
        return

    rows = load_bricks(a.data)
    task = json.load(open(a.task, encoding="utf-8"))
    sub = json.load(open(a.sub, encoding="utf-8"))
    packet = build_packet(task, sub, rows)
    prompts = make_prompts(packet)
    os.makedirs(a.out_dir, exist_ok=True)
    tid = task["task_id"]
    json.dump(packet, open(os.path.join(a.out_dir, tid + ".packet.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    for k, v in prompts.items():
        open(os.path.join(a.out_dir, tid + "." + k + ".txt"), "w", encoding="utf-8").write(v)
    print(f"[ok] {tid}: packet + J1/J2 prompts -> {a.out_dir}")


if __name__ == "__main__":
    main()
