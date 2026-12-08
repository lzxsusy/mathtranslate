# -*- coding: utf-8 -*-
r"""结构自检：分块顺序、页锚覆盖与单调性、条目编号、英文残留。

用法：
    python 工程文件/tools/check_sections.py            # 检查（0 问题 exit 0）
    python 工程文件/tools/check_sections.py --json 工程文件/reports/check_sections.json

检查项
  S1 main.tex 的 \input 顺序 = 分块清单，文件都存在；
  S2 每个分块内 \srcpage{N} 严格递增；
  S3 全书页锚覆盖底本 1–44 页（重复只允许出现在节边界页）；
  S4 每节首块的首个页锚 = items.json 里该节的起始页；
  S5 条目编号：main.aux 的 \newlabel 与 items.json 逐条一致；
  S6 英文残留：正文段落（非文献、非公式）连续 ≥2 句且无 CJK → 报告。
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
PROJ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(PROJ, "源码")
CH = os.path.join(SRC, "chunks")
WORK = os.path.join(PROJ, "工程文件", "work")
NPAGES = 44

# 分块 → (底本节号, 该节起始页)  —— 起始页以底本 PDF 为准（items.json pages[0]）
SECTIONS = [
    ("s01.tex", "1", 2), ("s02.tex", "2", 9), ("s03.tex", "3", 13), ("s04.tex", "4", 16),
    ("s05a.tex", "5", 20), ("s05b.tex", "5", 20), ("s05c.tex", "5", 20), ("s05d.tex", "5", 20),
    ("s06a.tex", "6", 31), ("s06b.tex", "6", 31), ("s07.tex", "7", 35), ("s08a.tex", "8", 37),
    ("s08b.tex", "8", 37), ("s09.tex", "A", 39), ("s10.tex", "B", 41),
]
FIRST_OF_SECTION = {"1": "s01.tex", "2": "s02.tex", "3": "s03.tex", "4": "s04.tex", "5": "s05a.tex",
                    "6": "s06a.tex", "7": "s07.tex", "8": "s08a.tex", "A": "s09.tex", "B": "s10.tex"}
BOUNDARY_DUP_OK = {9, 35}  # §1/§2、§6/§7 交界页两侧各有页锚，属合法重复
CJK = re.compile(r"[\u3400-\u9fff]")


def anchors_of(name):
    p = os.path.join(CH, name)
    if not os.path.exists(p):
        return None
    t = open(p, encoding="utf-8").read()
    return [int(x) for x in re.findall(r"\\srcpage\{(\d+)\}", t)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default="")
    args = ap.parse_args()
    issues = []

    # S1 分块顺序
    maintex = open(os.path.join(SRC, "main.tex"), encoding="utf-8").read()
    order = [x if x.endswith(".tex") else x + ".tex" for x in re.findall(r"\\input\{chunks/([^}]+)\}", maintex)]
    expect = [n for n, _, _ in SECTIONS] + ["refs.tex"]
    if order != expect:
        issues.append(f"S1 分块顺序不符：main.tex={order} 期望={expect}")
    for n in expect:
        if not os.path.exists(os.path.join(CH, n)):
            issues.append(f"S1 缺分块 {n}")

    # S2/S3 页锚
    seen = {}
    all_pages = []
    for n in order:
        a = anchors_of(n)
        if a is None:
            continue
        if a != sorted(a) or len(set(a)) != len(a):
            issues.append(f"S2 {n} 页锚非严格递增：{a}")
        for p in a:
            seen.setdefault(p, []).append(n)
        all_pages += a
    # 标题页页锚写在 main.tex 里
    for p in [int(x) for x in re.findall(r"\\srcpage\{(\d+)\}", maintex)]:
        seen.setdefault(p, []).append("main.tex")
        all_pages.append(p)
    missing = [p for p in range(1, NPAGES + 1) if p not in seen]
    if missing:
        issues.append(f"S3 缺页锚：{missing}")
    dups = {p: v for p, v in seen.items() if len(v) > 1}
    bad_dups = {p: v for p, v in dups.items() if p not in BOUNDARY_DUP_OK}
    if bad_dups:
        issues.append(f"S3 非法重复页锚：{bad_dups}")
    extra = sorted(p for p in seen if p < 1 or p > NPAGES)
    if extra:
        issues.append(f"S3 越界页锚：{extra}")

    # S4 每节首块首锚
    items = json.load(open(os.path.join(WORK, "items.json"), encoding="utf-8"))
    sec_pages = {s["num"]: s["page"] for s in items["sections"]}
    for sec, first in FIRST_OF_SECTION.items():
        a = anchors_of(first) or []
        if not a:
            issues.append(f"S4 {first} 无页锚")
        elif a[0] != sec_pages.get(sec, -1):
            issues.append(f"S4 {first} 首锚 {a[0]} ≠ {sec} 节起始页 {sec_pages.get(sec)}")

    # S5 条目编号
    aux = open(os.path.join(SRC, "main.aux"), encoding="utf-8", errors="replace").read()
    nums = dict(re.findall(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}", aux))
    eq_only = {"conjugatefunctor"}
    nlab = 0
    for s in items["sections"]:
        for it in s["items"]:
            for lb in it["labels"]:
                if lb in eq_only:
                    continue
                nlab += 1
                if lb not in nums:
                    issues.append(f"S5 缺 label {lb}（应为 {it['num']}）")
                elif nums[lb] != it["num"]:
                    issues.append(f"S5 {lb} 编号 {nums[lb]} ≠ items.json {it['num']}")

    # S6 英文残留
    for n in order:
        if n == "refs.tex":
            continue
        lines = open(os.path.join(CH, n), encoding="utf-8").read().splitlines()
        for i, l in enumerate(lines, 1):
            s = l.strip()
            if not s or s.startswith("%") or s.startswith("\\") or s.startswith("$"):
                continue
            if CJK.search(s):
                continue
            if len(re.findall(r"[A-Za-z]{3,}", s)) >= 12 and s.count(".") >= 2:
                issues.append(f"S6 {n}:{i} 疑似英文整段：{s[:60]}…")

    report = {"chunks": len(order), "anchors": len(all_pages), "pages_covered": len(seen),
              "labels_checked": nlab, "issues": issues}
    print(f"chunks={len(order)} anchors={len(all_pages)} pages_covered={len(seen)}/{NPAGES} labels={nlab}")
    for x in issues:
        print("  -", x)
    print("check_sections:", "OK（0 问题）" if not issues else f"{len(issues)} 个问题")
    if args.json:
        p = args.json if os.path.isabs(args.json) else os.path.join(PROJ, args.json)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        json.dump(report, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.exit(0 if not issues else 1)


if __name__ == "__main__":
    main()
