# -*- coding: utf-8 -*-
"""SY02-111 施工脚本 B：把底本 LaTeX 源切成 7 个译文块 + 参考文献。

块边界按 PDF 页（p002–p042；p043–p044 是参考文献）对齐，逐块检查环境配平。
产物：source/chunks_src/ch01..ch07.tex（英文原文，供各块子代理读）
      source/chunks_src/refs.tex（参考文献，逐字录用，不译）
用法：python tools_split_source.py
"""
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "source", "tex", "Maxim-60-2.tex")
OUT = os.path.join(ROOT, "source", "chunks_src")

# (id, 起始行, 结束行, PDF 页范围)  1-based，闭区间
RANGES = [
    ("ch01", 575, 846, "p002–p006"),
    ("ch02", 847, 1426, "p007–p012"),
    ("ch03", 1427, 1830, "p013–p018"),
    ("ch04", 1831, 2327, "p019–p024"),
    ("ch05", 2328, 2915, "p025–p030"),
    ("ch06", 2916, 3397, "p031–p036"),
    ("ch07", 3398, 3837, "p037–p042"),
]
REFS = (3838, 3973, "p043–p044")


def env_balance(txt):
    bad = []
    for m in re.finditer(r"\\begin\{([^}]+)\}", txt):
        name = m.group(1)
        n1 = len(re.findall(r"\\begin\{" + re.escape(name) + r"\}", txt))
        n2 = len(re.findall(r"\\end\{" + re.escape(name) + r"\}", txt))
        if n1 != n2:
            bad.append(f"{name}: {n1} begin / {n2} end")
    for m in re.finditer(r"\\end\{([^}]+)\}", txt):
        name = m.group(1)
        if "\\begin{" + name + "}" not in txt:
            bad.append(f"{name}: 只有 end 没有 begin")
    # $ 计数（粗略，排除 \$）
    body = txt.replace("\\$", "")
    if body.count("$") % 2:
        bad.append("$ 个数为奇数")
    return bad


def main():
    lines = open(SRC, encoding="utf-8").read().split("\n")
    os.makedirs(OUT, exist_ok=True)
    ok = True
    for cid, a, b, pages in RANGES + [("refs", *REFS)]:
        txt = "\n".join(lines[a - 1:b])
        bad = env_balance(txt)
        print(f"{cid}  L{a}-{b}  {pages}  {len(txt)} chars  " + ("OK" if not bad else "!! " + "; ".join(bad)))
        if bad:
            ok = False
        open(os.path.join(OUT, cid + ".tex"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
