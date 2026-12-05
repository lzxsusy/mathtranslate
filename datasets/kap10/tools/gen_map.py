#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 / 校验 datasets/kap10/MAP.md（印刷页 → 卡片）。

用法：
    python datasets/kap10/tools/gen_map.py          # 写 MAP.md
    python datasets/kap10/tools/gen_map.py --check  # 只校验
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
CARDS = os.path.join(SET_DIR, "cards")
OUT = os.path.join(SET_DIR, "MAP.md")

TRACK_ORDER = ["§1", "§2.1", "§2.2", "§2.3", "§3.1", "§3.2", "§4.1", "§4.2", "§5"]

TRACK_TITLES = {
    "§1": "§1 引言（pp.1–3）",
    "§2.1": "§2.1 二维中的扩展 TFT（pp.3–5）",
    "§2.2": "§2.2 三维中的扩展 TFT（pp.5–9）",
    "§2.3": "§2.3 $n$ 维中的扩展 TFT（pp.9–10）",
    "§3.1": "§3.1 定义与基本性质（pp.10–13）",
    "§3.2": "§3.2 凝聚层导出范畴的幺半形变（pp.13–16）",
    "§4.1": "§4.1 电磁对偶与拓扑规范理论（pp.16–17）",
    "§4.2": "§4.2 从拓扑规范理论到几何 Langlands 对偶（pp.17–18）",
    "§5": "§5 开放问题（pp.18–20）",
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
    out = ["# kap10 · 页码地图（印刷页 → 卡片）", "",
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
