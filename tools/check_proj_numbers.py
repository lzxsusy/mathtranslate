#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""核对「_meta/每日翻译计划.tsv 里的工程号」与「08_source_code 下已建目录」是否撞号。

背景：多个并行会话各自认领号段，曾出现「队列表里的 SY02-65 是 Math 224，
而磁盘上 SY02-65_扭子族与几何Langlands谱簇 已经是另一篇」这种撞号。
规划号只是占位，**开工前必须核**；本脚本把这件事变成一条命令。

用法：
    python tools/check_proj_numbers.py            # 人读报告
    python tools/check_proj_numbers.py --strict   # 有疑似撞号时退出码 1

判据：同号且标题相似度 < 0.35 → 判「疑似撞号」；同号且相似度 ≥ 0.35 → 判「同号同题」（正常，工程已立项）。
已完成的行只提示，不计入失败。
"""
import argparse
import csv
import difflib
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "_meta", "每日翻译计划.tsv")
SRC = os.path.join(ROOT, "08_source_code")
NUM_RE = re.compile(r"SY(\d{2})-(\d{1,3})")


def load_dirs():
    out = {}
    if not os.path.isdir(SRC):
        return out
    for name in os.listdir(SRC):
        m = NUM_RE.match(name)
        if m and m.group(1) == "02":          # 只看 SY02 号段
            out[f"SY02-{int(m.group(2)):02d}"] = name
    return out


def load_queue():
    rows = []
    with io.open(QUEUE, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            r["_num"] = r["code"] if NUM_RE.fullmatch(r["code"] or "") else None
            rows.append(r)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()

    dirs = load_dirs()
    rows = load_queue()

    used = {}
    for r in rows:
        if r["_num"]:
            used.setdefault(r["_num"], []).append(r)

    print(f"磁盘上已建 SY02 工程：{len(dirs)} 个（最大号 {max(dirs, key=lambda k: int(k.split('-')[1]))}）")
    print(f"队列表条目：{len(rows)} 行，涉及 {len(used)} 个号")

    conflicts, same, planned_only = [], [], []
    for num in sorted(used, key=lambda k: int(k.split("-")[1])):
        rs = used[num]
        title = "；".join(r["title_zh"] for r in rs)
        if num not in dirs:
            planned_only.append((num, title))
            continue
        ratio = difflib.SequenceMatcher(None, title, dirs[num]).ratio()
        if ratio < 0.35:
            done = all(r["status"] == "已完成" for r in rs)
            conflicts.append((num, title, dirs[num], ratio, done))
        else:
            same.append((num, ratio))

    print(f"\n[正常] 计划号与目录同名同题：{len(same)} 个")
    print(f"[待建] 只有计划、磁盘还没建目录：{len(planned_only)} 个")
    for num, title in planned_only:
        print(f"   {num}  {title[:48]}")

    print(f"\n[撞号] 同号但题目对不上：{len(conflicts)} 个")
    bad = 0
    for num, title, d, ratio, done in conflicts:
        tag = "已完成(仅提示)" if done else "需要改号"
        if not done:
            bad += 1
        print(f"  !! {num}  {tag}")
        print(f"       队列表：{title[:60]}")
        print(f"       磁盘上：{d[:60]}")
        print(f"       相似度：{ratio:.2f}")

    # 号段空洞/重号检查
    nums = sorted(int(k.split("-")[1]) for k in dirs)
    holes = [n for n in range(1, max(nums) + 1) if n not in nums]
    print(f"\n[号段] SY02 已用 {len(nums)} 个，最大 {max(nums)}，空号：{holes}")

    if a.strict and bad:
        print(f"\n失败：{bad} 个号需要改号（--strict）")
        return 1
    print("\n完成" + ("" if not bad else f"；{bad} 个待改号"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
