#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 / 校验 datasets/dg02/MAP.md（印刷页 → 卡片）。

用法：
    python datasets/dg02/tools/gen_map.py          # 写 MAP.md
    python datasets/dg02/tools/gen_map.py --check  # 只校验
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
CARDS = os.path.join(SET_DIR, "cards")
OUT = os.path.join(SET_DIR, "MAP.md")

TRACK_ORDER = ["§%d" % i for i in range(0, 19)]

TRACK_TITLES = {
    "§0": r"§0 引言（pp.2–9）",
    "§1": r"§1 正则中心化子（pp.9–10）",
    "§2": r"§2 Higgs 丛与 cameral 覆盖（pp.11–12）",
    "§3": r"§3 Gerbe（pp.13–15）",
    "§4": r"§4 $\Higgs_{\wt X}$ 是一个 gerbe（pp.15–16）",
    "§5": r"§5 分歧（pp.16–18）",
    "§6": r"§6 主结果（pp.18–20）",
    "§7": r"§7 普遍例子（pp.20–21）",
    "§8": r"§8 几个简单情形（pp.21–22）",
    "§9": r"§9 谱覆盖与 cameral 覆盖（pp.22–24）",
    "§10": r"§10 $G/N$ 的结构（pp.24–27）",
    "§11": r"§11 中心化子的群概形（pp.27–30）",
    "§12": r"§12 定理 11.6 的证明（pp.30–33）",
    "§13": r"§13 定理 11.8 的证明（pp.33–35）",
    "§14": r"§14 定理 4.4 的证明（pp.35–36）",
    "§15": r"§15 定理 7.3 的证明（pp.36–37）",
    "§16": r"§16 定理 6.4 的证明（pp.37–40）",
    "§17": r"§17 $K$ 值 Higgs 丛（pp.41–43）",
    "§18": r"§18 椭圆纤维化（pp.43–46）",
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
    out = ["# dg02 · 页码地图（印刷页 → 卡片）", "",
           "由 `tools/gen_map.py` 从卡片 `sources[].pages` 生成；印刷页即底本页眉，",
           "本集 `pdf_pages = pages`（底本 PDF 第 1 页即印刷页 1）。",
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
