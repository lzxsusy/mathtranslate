#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 12 章 wrapper（可重复运行，覆盖）。"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "src" / "vol1"

CHAPTERS = [
    ("ch01", "一些高等代数", [f"{i:02d}" for i in range(1, 11)]),
    ("ch02", "导出代数几何基础", [f"{i:02d}" for i in range(1, 5)]),
    ("ch03", "预栈上的拟凝聚层", [f"{i:02d}" for i in range(1, 4)]),
    ("ch04", "概形上的 Ind-凝聚层", [f"{i:02d}" for i in range(1, 8)]),
    ("ch05", "Ind-凝聚层作为对应范畴上的函子", [f"{i:02d}" for i in range(1, 6)]),
    ("ch06", "QCoh 与 IndCoh 的相互作用", [f"{i:02d}" for i in range(1, 5)]),
    ("ch07", "对应 (∞,2)-范畴", [f"{i:02d}" for i in range(1, 6)]),
    ("ch08", "对应范畴的延拓定理", [f"{i:02d}" for i in range(1, 7)]),
    ("ch09", "对应范畴上的（对称）幺半结构", [f"{i:02d}" for i in range(1, 5)]),
    ("ch10", "2-范畴基础", [f"{i:02d}" for i in range(1, 7)]),
    ("ch11", "(∞,2)-范畴的直化与 Yoneda", [f"{i:02d}" for i in range(1, 6)] + ["A", "B"]),
    ("ch12", "(∞,2)-范畴中的伴随", [f"{i:02d}" for i in range(1, 5)]),
]


def main() -> None:
    for ch, title, secs in CHAPTERS:
        d = BASE / ch
        d.mkdir(parents=True, exist_ok=True)
        num = int(ch[2:])
        lines = [
            f"% {ch} wrapper —— 由 tools/gen_wrappers.py 生成",
            f"\\chapter{{{title}}}\\label{{ch:{num}}}",
            f"\\inputif{{src/vol1/{ch}/sec-{num:02d}-intro}}",
        ]
        for s in secs:
            lines.append(f"\\inputif{{src/vol1/{ch}/sec-{num:02d}-{s}}}")
        (d / f"{ch}.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(d / f"{ch}.tex")


if __name__ == "__main__":
    main()
