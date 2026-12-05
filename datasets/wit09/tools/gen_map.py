#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 / 校验 datasets/wit09/MAP.md（印刷页 → 卡片）。

用法：
    python datasets/wit09/tools/gen_map.py          # 写 MAP.md
    python datasets/wit09/tools/gen_map.py --check  # 只校验
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
CARDS = os.path.join(SET_DIR, "cards")
OUT = os.path.join(SET_DIR, "MAP.md")

TRACK_ORDER = [
    "§1",
    "§2.1", "§2.2", "§2.3", "§2.4", "§2.5", "§2.6", "§2.7", "§2.8", "§2.9",
    "§2.10", "§2.11", "§2.12",
    "§3.1", "§3.2", "§3.3", "§3.3.1", "§3.4", "§3.5",
]

TRACK_TITLES = {
    "§1": "§1 引论（pp.1–6）",
    "§2.1": "§2.1 $\\wh A$-模型与 $\\wh B$-模型（p.6）",
    "§2.2": "§2.2 Wilson 算子与 't Hooft 算子（p.7）",
    "§2.3": "§2.3 $M$ 的选取（pp.7–9）",
    "§2.4": "§2.4 带奇点的 Bogomolny 方程（pp.9–10）",
    "§2.5": "§2.5 物理态空间（p.10）",
    "§2.6": "§2.6 Nahm 方程（pp.10–12）",
    "§2.7": "§2.7 对偶边界条件（pp.12–13）",
    "§2.8": "§2.8 $\\wh B$-模型中的物理态空间（pp.13–14）",
    "§2.9": "§2.9 $\\wh A$-模型中的普遍特征类（pp.14–17）",
    "§2.10": "§2.10 一段群论插曲（pp.17–19）",
    "§2.11": "§2.11 余下的步骤（pp.19–21）",
    "§2.12": "§2.12 与融合的相容性（pp.21–23）",
    "§3.1": "§3.1 扭化（pp.23–26）",
    "§3.2": "§3.2 扭化理论中的标量场（pp.27–28）",
    "§3.3": "§3.3 三维中更一般的构造（pp.28–31）",
    "§3.3.1": "§3.3.1 某个上同调元素的消失（pp.31–32）",
    "§3.4": "§3.4 Nahm 方程解的唯一性（pp.33–34）",
    "§3.5": "§3.5 再论 Dirichlet 边界条件的对偶（pp.34–36）",
}


def collect():
    rows = []
    for sub in ("concepts", "derivations"):
        d = os.path.join(CARDS, sub)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".json"):
                with open(os.path.join(d, fn), encoding="utf-8") as f:
                    rows.append(json.load(f))
    return rows


def build(rows):
    out = ["# wit09 · 页码地图（印刷页 → 卡片）", "",
           "由 `tools/gen_map.py` 从卡片 `sources[].pages` 生成；印刷页即底本页眉，",
           "本集 `pdf_pages = pages`（底本 PDF 的第 1 页就是印刷页 1，无封面偏移）。",
           "同一张卡可覆盖多页，表中取最小页。", ""]
    for track in TRACK_ORDER:
        sub = [r for r in rows if r["track"] == track]
        if not sub:
            continue
        sub.sort(key=lambda r: (min(p for s in r["sources"] for p in s["pages"]), r["type"]))
        out.append("## " + TRACK_TITLES[track])
        out.append("")
        out.append("| 印刷页 | 卡片 | 类型 |")
        out.append("|---|---|---|")
        for r in sub:
            lo = min(p for s in r["sources"] for p in s["pages"])
            out.append("| p.%d | `%s` %s | %s |" % (lo, r["id"], r["title"], r["type"]))
        out.append("")
    return "\n".join(out)


def main():
    rows = collect()
    text = build(rows)
    check = "--check" in sys.argv
    if check:
        old = ""
        if os.path.exists(OUT):
            with open(OUT, encoding="utf-8") as f:
                old = f.read()
        if old.strip() != text.strip():
            print("MAP.md 与卡片不一致")
            sys.exit(1)
        print("MAP.md OK：%d 张卡" % len(rows))
        return
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", OUT, len(rows), "cards")


if __name__ == "__main__":
    main()
