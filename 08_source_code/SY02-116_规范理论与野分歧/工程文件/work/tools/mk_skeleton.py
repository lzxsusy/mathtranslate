# -*- coding: utf-8 -*-
"""SY02-116：生成 源码/refs.tex 与占位 chunk（英文原文，图路径改写）。

译文 chunk 由后续逐块翻译替换，此脚本只在初次搭骨架时用。
"""
import os
import re

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(WORK))
SRCDIR = os.path.join(ROOT, "源码")
L = open(os.path.join(WORK, "wild_utf8.tex"), encoding="utf-8").read().split("\n")

CHUNKS = [
    ("ch01", 95, 276), ("ch02", 277, 523), ("ch03", 524, 752), ("ch04", 753, 887),
    ("ch05", 888, 1095), ("ch06", 1096, 1273), ("ch07", 1274, 1567), ("ch08", 1568, 1891),
    ("ch09", 1892, 2078), ("ch10", 2079, 2330), ("ch11", 2331, 2555), ("ch12", 2556, 2681),
    ("ch13", 2682, 2905), ("ch14", 2906, 3209), ("ch15", 3210, 3448), ("ch16", 3449, 3642),
    ("ch17", 3643, 3780), ("ch18", 3781, 3981), ("ch19", 3982, 4177),
]

FIG = re.compile(r"\{\\epsfxsize=3in\\epsfbox\{(wild\d)\.eps\}\}")


def rewrite(txt):
    return FIG.sub(lambda m: r"\includegraphics[width=3in]{图/%s.pdf}" % m.group(1), txt)


def main():
    # refs：第 4178 行 \bibliographystyle + 4179–4325
    refs = "\n".join(L[4177:])
    with open(os.path.join(SRCDIR, "refs.tex"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("% 参考文献（原文照录，标题不译）\n")
        fh.write(refs)
    print("refs.tex", len(L[4177:]), "行")

    cdir = os.path.join(SRCDIR, "chunks")
    os.makedirs(cdir, exist_ok=True)
    for cid, a, b in CHUNKS:
        body = rewrite("\n".join(L[a - 1:b]))
        with open(os.path.join(cdir, f"{cid}.tex"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(f"% {cid} 占位（英文原文，行 {a}–{b}）\n" + body + "\n")
        print(" ", cid, b - a + 1, "行")

    fdir = os.path.join(SRCDIR, "front")
    os.makedirs(fdir, exist_ok=True)
    p = os.path.join(fdir, "导读.tex")
    if not os.path.exists(p):
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\\section*{译者导读}（待写）\n")
        print("占位", p)


if __name__ == "__main__":
    main()
