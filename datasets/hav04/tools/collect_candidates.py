# -*- coding: utf-8 -*-
"""汇总 candidates_S*.md → 工程文件/candidates.md（按 track 分组、去重）。

用法：python tools/collect_candidates.py
输入：工程文件/candidates_S*.md，每行形如
  - [1] 一句话主张 | anchor=源码/chapters/p01a.tex:L1-L20 | 印刷页=3 | 为何值得卡
输出：工程文件/candidates.md（track 分组）+ 控制台统计。
"""
from __future__ import annotations

import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, "工程文件")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    rows = []
    for fp in sorted(glob.glob(os.path.join(WORK, "candidates_S*.md"))):
        src = os.path.basename(fp).replace("candidates_", "").replace(".md", "")
        for ln in open(fp, encoding="utf-8"):
            ln = ln.strip()
            m = re.match(r"^-\s*\[([128A])\]\s*(.+)$", ln)
            if not m:
                continue
            track, body = m.group(1), m.group(2)
            parts = [p.strip() for p in body.split("|")]
            rows.append((track, parts[0], " | ".join(parts[1:]), src))
    seen, uniq = set(), []
    for r in rows:
        key = (r[0], r[1])
        if key in seen:
            continue
        seen.add(key)
        uniq.append(r)
    order = {"1": 0, "2": 1, "8": 2, "A": 3}
    uniq.sort(key=lambda r: (order.get(r[0], 9), r[1]))
    out = ["# 候选卡清单（三篇读者产出汇总）", "",
           "由 `candidates_S*.md` 汇总；track：1=迹公式、2=志村簇、8=基本引理、A=跨篇基础。", ""]
    cur = None
    for t, claim, rest, src in uniq:
        if t != cur:
            cur = t
            out.append(f"## 轨道 {t}")
            out.append("")
        out.append(f"- [{src}] {claim} | {rest}")
    out.append("")
    with open(os.path.join(WORK, "candidates.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    from collections import Counter
    c = Counter(r[0] for r in uniq)
    print(f"candidates={len(uniq)} by_track={dict(c)}")


if __name__ == "__main__":
    main()
