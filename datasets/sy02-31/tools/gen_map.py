#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 / 校验 datasets/sy02-31/MAP.md（印刷页 → 卡片）。

用法：
    python datasets/sy02-31/tools/gen_map.py          # 写 MAP.md
    python datasets/sy02-31/tools/gen_map.py --check  # 只校验
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
CARDS = os.path.join(SET_DIR, "cards")
OUT = os.path.join(SET_DIR, "MAP.md")

TRACK_TITLES = {
    "§1": "§1 Dat：局部 Langlands 参数的模空间（pp.3–37）",
    "§2": "§2 Zhu：参数叠上的凝聚层（pp.39–123）",
    "§3": "§3 Fargues–Scholze：曲线上的丛模空间与 Langlands 纲领（pp.125–165）",
    "§4": "§4 Emerton–Gee–Hellmann：范畴 $p$-进 Langlands（pp.167–419）",
    "§5": "§5 Ben-Zvi–Chen–Helm–Nadler：凝聚与可构造局部 Langlands 之间（pp.421–470）",
    "§6": "§6 Feng–Harris：Langlands 对应中的导出结构（pp.471–568）",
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
    out = ["# sy02-31 · 页码地图（印刷页 → 卡片）", "",
           "由 `tools/gen_map.py` 从卡片 `sources[].pages` 生成；印刷页为底本页眉，",
           "`pdf_pages = pages + 13`。同一张卡可覆盖多页，表中取最小页。", ""]
    for track in sorted(TRACK_TITLES):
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
