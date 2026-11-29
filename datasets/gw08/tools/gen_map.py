#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 / 校验 datasets/gw08/MAP.md（印刷页 → 卡片）。

用法：
    python datasets/gw08/tools/gen_map.py          # 写 MAP.md
    python datasets/gw08/tools/gen_map.py --check  # 只校验
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
CARDS = os.path.join(SET_DIR, "cards")
OUT = os.path.join(SET_DIR, "MAP.md")

TRACK_TITLES = {
    "§1": "§1 引言（pp.3–4）",
    "§2": "§2 半 BPS 边界条件（pp.5–30）",
    "§3": "§3 Nahm 方程解的模空间（pp.30–72）",
    "§4": "§4 无洛伦兹不变性的超对称（pp.72–86）",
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


def chapter_of(track):
    for key in TRACK_TITLES:
        if track == key or track.startswith(key + "."):
            return key
    return track


def build(rows):
    out = ["# gw08 · 页码地图（印刷页 → 卡片）", "",
           "由 `tools/gen_map.py` 从卡片 `sources[].pages` 生成；印刷页为底本页眉，",
           "`pdf_pages = pages + 1`（底本 PDF 第 4 页 = 印刷页 3）。同一张卡可覆盖多页，表中取最小页。", ""]
    for track in sorted(TRACK_TITLES):
        sub = [r for r in rows if chapter_of(r["track"]) == track]
        if not sub:
            continue
        sub.sort(key=lambda r: (min(p for s in r["sources"] for p in s["pages"]), r["type"], r["id"]))
        out.append("## " + TRACK_TITLES[track])
        out.append("")
        out.append("| 印刷页 | 轨道 | 卡片 | 类型 |")
        out.append("|---|---|---|---|")
        for r in sub:
            lo = min(p for s in r["sources"] for p in s["pages"])
            out.append("| p.%d | %s | `%s` %s | %s |" % (lo, r["track"], r["id"], r["title"], r["type"]))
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
