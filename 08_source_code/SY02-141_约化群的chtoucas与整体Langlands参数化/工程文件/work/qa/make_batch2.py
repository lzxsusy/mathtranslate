#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二班续译装配（ch09–ch16，§1–§3，源行 2079–3242）。

只在本机 worktree 写非 L4 的分块计划、页锚与 work/src_chunks/ 源切片。
底本 PDF、source_fr.tex、fulltext、pages/ 与 src_chunks/ 均不入库。
"""
import json
import re
from pathlib import Path

PROJ = Path(__file__).resolve().parents[3]
WORK = PROJ / "工程文件" / "work"
SRC = PROJ / "源码" / "chunks"
SRCC = WORK / "src_chunks"

# PDF 页起始源行（1-based；p1–41 沿前班，p42–64 经逐页 PDF 首句回查校正）。
PAGE_START = {
    1: 1, 2: 207, 3: 252, 4: 299, 5: 353, 6: 394, 7: 435, 8: 487, 9: 548,
    10: 574, 11: 603, 12: 633, 13: 689, 14: 748, 15: 804, 16: 840, 17: 888,
    18: 941, 19: 1000, 20: 1055, 21: 1095, 22: 1156, 23: 1201, 24: 1260,
    25: 1304, 26: 1349, 27: 1407, 28: 1468, 29: 1522, 30: 1586, 31: 1633,
    32: 1690, 33: 1748, 34: 1795, 35: 1848, 36: 1897, 37: 1941, 38: 1979,
    39: 2022, 40: 2057, 41: 2079, 42: 2129, 43: 2168, 44: 2237, 45: 2278,
    46: 2332, 47: 2386, 48: 2448, 49: 2497, 50: 2535, 51: 2567, 52: 2607,
    53: 2666, 54: 2715, 55: 2763, 56: 2818, 57: 2864, 58: 2900, 59: 2938,
    60: 2999, 61: 3060, 62: 3110, 63: 3171, 64: 3229,
}

# 闭区间 [a,b]；切点均为环境栈、花括号、数学模式均平衡的行首。
CHUNKS = [
    ("ch09", 2079, 2236, "§1 开篇：Bun_G 与 Hecke 叠、Beilinson–Drinfeld 仿射 Grassmann 形定义前奏"),
    ("ch10", 2237, 2385, "§1：形式圆盘邻域、仿射 Grassmann 形、Hecke 叠与 β 同构"),
    ("ch11", 2386, 2490, "§1：Hecke 叠的定义、光滑性引理与局部消失引理"),
    ("ch12", 2491, 2610, "§1：几何 Satake 定理（一个方向）及若干注记"),
    ("ch13", 2611, 2747, "§2：G-chtoucas 叠的定义与基本性质命题"),
    ("ch14", 2748, 2923, "§2：Chtoucas/Grassmann 光滑性命题、一般变体与局部同构定理"),
    ("ch15", 2924, 3137, "§2：局部同构的变体引理、IC 层的推论与 Hecke 对应构造"),
    ("ch16", 3138, 3242, "§3：部分 Frobenius 态射、截断引理与张量积相容性（含 p64 页首尾）"),
]


def main():
    lines = (WORK / "source_fr.tex").read_text(encoding="utf-8").split("\n")
    assert len(lines) == 9820, len(lines)
    # 仅允许在定义好的安全切点写新块；逐块确认源行为预期首句。
    plan = json.loads((WORK / "chunks.json").read_text(encoding="utf-8"))
    old = {c["id"]: c for c in plan if c["id"] not in {x[0] for x in CHUNKS}}
    new = []
    SRCC.mkdir(parents=True, exist_ok=True)
    for cid, a, b, section in CHUNKS:
        body = "\n".join(lines[a - 1:b]) + "\n"
        chars = len(body.replace("\n", ""))
        pages = [p for p, st in PAGE_START.items() if a <= st <= b]
        first = max(p for p, st in PAGE_START.items() if st <= a)
        last = max(p for p, st in PAGE_START.items() if st <= b)
        head = [
            f"% {cid} | source lines {a}-{b} | PDF p{first}-p{last} | {len(body)} chars",
            "% 底本: Vincent Lafforgue, Chtoucas pour les groupes réductifs et paramétrisation de Langlands globale,",
            "%       arXiv:1209.5352v10 (10 Jan 2018), 184 pp., French. 电子源：作者 LaTeX 单文件 tout-cht-francais.tex（latin-1 转 UTF-8）。",
            "% 只译本文件。公式、环境名、label、ref、cite、作者宏一律逐字保留；法语散文改写为中文数学语序。",
            "% % ===== PDF PAGE n ===== 是页锚标记：在该页起始处（其所在或最近的段首）插一条 \\ysrc{n}。",
            "",
        ]
        out = []
        for n in range(a, b + 1):
            for p, st in PAGE_START.items():
                if st == n and p in pages:
                    out.append(f"% ===== PDF PAGE {p} (source line {st}) =====")
            out.append(lines[n - 1])
        (SRCC / f"{cid}.src.tex").write_text("\n".join(head + out) + "\n", encoding="utf-8", newline="\n")
        new.append({
            "id": cid, "from": first, "to": last, "chars": chars,
            "tokens": round(chars / 3.4), "lines": f"{a}-{b}", "section": section,
        })
        print(cid, f"{a}-{b}", f"p{first}-p{last}", "chars", chars, "markers", pages,
              "first", lines[a - 1].strip()[:58])
    plan2 = [old[f"ch{i:02d}"] for i in range(1, 9)] + new
    (WORK / "chunks.json").write_text(json.dumps(plan2, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    # 页锚表：p1–41 保持；p42–64 回写经 PDF 首句核对的起点（若干页起点在源行中段，锚放该行行首）。
    lines2 = ["pdf_page\tsource_line_start"] + [f"{p}\t{PAGE_START[p]}" for p in sorted(PAGE_START)]
    (WORK / "page_anchors.tsv").write_text("\n".join(lines2) + "\n", encoding="utf-8", newline="\n")
    print("wrote chunks.json entries", len(plan2), "page_anchors through p64")


if __name__ == "__main__":
    main()
