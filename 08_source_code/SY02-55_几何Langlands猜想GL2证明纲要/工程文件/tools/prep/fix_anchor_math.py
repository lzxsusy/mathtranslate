# -*- coding: utf-8 -*-
"""把落在行间公式内的 \\srcpage 行整行上移到公式开始之前。"""
import io
import re
import sys
from pathlib import Path

ANCHOR = re.compile(r"^\s*\\srcpage\{\d+\}\s*$")


def display_regions(s):
    """返回 [(start_char, end_char)] 字符级行间公式区间。"""
    regs = []
    i = 0
    n = len(s)
    while i < n:
        c = s[i]
        if c == "\\":
            if s.startswith("\\\\", i):
                i += 2
                continue
            if s.startswith("\\[", i):
                j = s.find("\\]", i + 2)
                if j < 0:
                    break
                regs.append((i, j + 2))
                i = j + 2
                continue
            m = re.match(r"\\begin\{(equation\*?|multline\*?|gather\*?|align\*?|eqnarray\*?)\}", s[i:])
            if m:
                endtag = "\\end{%s}" % m.group(1)
                j = s.find(endtag, i)
                if j < 0:
                    break
                regs.append((i, j + len(endtag)))
                i = j + len(endtag)
                continue
            i += 1
            continue
        if s.startswith("$$", i):
            j = s.find("$$", i + 2)
            if j < 0:
                break
            regs.append((i, j + 2))
            i = j + 2
            continue
        if c == "%":
            j = s.find("\n", i)
            i = n if j < 0 else j
            continue
        i += 1
    return regs


def fix(text):
    regs = display_regions(text)
    if not regs:
        return text, 0
    lines = text.split("\n")
    offs = []
    pos = 0
    for ln in lines:
        offs.append(pos)
        pos += len(ln) + 1
    moves = {}  # 目标行号 -> [锚行内容]
    drop = set()
    for k, ln in enumerate(lines):
        if not ANCHOR.match(ln):
            continue
        a = offs[k]
        b = a + len(ln)
        for (s0, e0) in regs:
            if s0 < a and b <= e0:
                tgt = text.count("\n", 0, s0)
                if tgt == k:
                    break
                moves.setdefault(tgt, []).append(ln.strip())
                drop.add(k)
                break
    if not drop:
        return text, 0
    out = []
    for k, ln in enumerate(lines):
        if k in moves:
            out.extend(moves[k])
        if k in drop:
            continue
        out.append(ln)
    return "\n".join(out), len(drop)


def main():
    total = 0
    for root in sys.argv[1:]:
        for p in sorted(Path(root).glob("s*.tex")) + sorted(Path(root).glob("refs.tex")):
            t = io.open(p, encoding="utf-8").read()
            nt, n = fix(t)
            if n:
                io.open(p, "w", encoding="utf-8", newline="\n").write(nt)
                print("%s: 上移 %d 个锚点" % (p.name, n))
                total += n
    print("合计", total)


if __name__ == "__main__":
    main()
