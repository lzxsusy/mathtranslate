#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成第二卷章 wrapper（lead 专用，subagent 不跑）。"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOL = ROOT / "src" / "vol2"

CHAPTERS = {
    "ch01": ("形变理论", ["INTRO"] + [f"{i:02d}" for i in range(1, 11)]),
    "ch02": ("ind-概形与 inf-概形", ["INTRO"] + [f"{i:02d}" for i in range(1, 5)]),
    "ch03": ("ind-inf-概形上的 IndCoh", ["INTRO"] + [f"{i:02d}" for i in range(1, 7)]),
    "ch04": ("应用：晶体", ["INTRO"] + [f"{i:02d}" for i in range(1, 5)]),
    "ch05": ("形式模", ["INTRO"] + [f"{i:02d}" for i in range(1, 3)]),
    "ch06": ("李代数与余交换余代数", ["INTRO"] + [f"{i:02d}" for i in range(1, 8)] + ["A", "B", "C"]),
    "ch07": ("形式群与李代数", ["INTRO"] + [f"{i:02d}" for i in range(1, 7)]),
    "ch08": ("李代数胚", ["INTRO"] + [f"{i:02d}" for i in range(1, 10)] + ["A"]),
    "ch09": ("无穷小微分几何", ["INTRO"] + [f"{i:02d}" for i in range(1, 8)] + ["A"]),
}

for ch, (title, units) in CHAPTERS.items():
    d = VOL / ch
    d.mkdir(parents=True, exist_ok=True)
    lines = [f"% {ch} wrapper —— 由 tools/gen_wrappers2.py 生成",
             f"\\chapter{{{title}}}\\label{{ch:{int(ch[2:])}}}"]
    for u in units:
        name = "intro" if u == "INTRO" else u
        lines.append("\\inputif{src/vol2/%s/sec-%s-%s}" % (ch, ch[2:], name))
    (d / f"{ch}.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrapper", ch, len(units), "units")
