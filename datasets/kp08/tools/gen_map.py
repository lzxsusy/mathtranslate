#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 / 校验 datasets/kp08/MAP.md（印刷页 → 卡片）。

用法：
    python datasets/kp08/tools/gen_map.py          # 写 MAP.md
    python datasets/kp08/tools/gen_map.py --check  # 只校验
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
CARDS = os.path.join(SET_DIR, "cards")
OUT = os.path.join(SET_DIR, "MAP.md")

ORDER = ["§1", "§2", "§3", "§4", "§5", "§6", "§6.1", "§6.2", "§6.3"]

TRACK_TITLES = {
    "§1": "§1 Introduction（pp.1–3）",
    "§2": "§2 GL-twisted theory at $t=0$（pp.4–5）",
    "§3": "§3 Reduction to two dimensions（pp.5–6）",
    "§4": "§4 From A-branes to noncommutative B-branes（pp.6–9）",
    "§5": "§5 From noncommutative B-branes to twisted D-modules（pp.10–12）",
    "§6": "§6 Line and surface operators（p.13 起）",
    "§6.1": "§6.1 Line operators（p.13）",
    "§6.2": "§6.2 Surface operators（p.14）",
    "§6.3": "§6.3 Ramified quantum geometric Langlands（pp.14–16）",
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
    out = ["# kp08 · 页码地图（印刷页 → 卡片）", "",
           "由 `tools/gen_map.py` 从卡片 `sources[].pages` 生成；印刷页为底本页眉，",
           "`pdf_pages = pages + 1`（底本 PDF 第 1 页是印刷页 0 的封面）。同一张卡可覆盖多页，表中取最小页。", ""]
    for track in ORDER:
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
