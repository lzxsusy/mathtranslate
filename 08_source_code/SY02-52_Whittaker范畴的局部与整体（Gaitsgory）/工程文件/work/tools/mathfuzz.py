# -*- coding: utf-8 -*-
"""模糊配对 src 与译文的数学片段，列出真正对不上的地方。
用法: python mathfuzz.py 块...
"""
import os
import re
import sys
import difflib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
NAME = {"00a": "00a_intro", "00b": "00b_intro", "01": "01_prelim", "02": "02_local",
        "03": "03_dual", "04a": "04a_global", "04b": "04b_global", "05": "05_compare",
        "06": "06_ran", "07": "07_general", "08": "08_appA", "09": "09_appB",
        "10": "10_appC", "11": "11_appD"}
SRC = {"00a": ("00_intro.tex", 1, 126), "00b": ("00_intro.tex", 127, 682),
       "04a": ("04_global.tex", 1, 350), "04b": ("04_global.tex", 351, 842)}
ENVS = r"equation\*?|align\*?|multline\*?|gather\*?|eqnarray\*?|CD"


def strip_comments(s):
    out = []
    for line in s.split("\n"):
        cut = len(line)
        for i, ch in enumerate(line):
            if ch == "%" and (i == 0 or line[i - 1] != "\\"):
                cut = i
                break
        out.append(line[:cut])
    return "\n".join(out)


def segments(text):
    text = strip_comments(text)
    segs = []
    for m in re.finditer(r"\\begin\{(" + ENVS + r")\}(.*?)\\end\{\1\}", text, re.S):
        segs.append(m.group(2))
    t = re.sub(r"\\begin\{(" + ENVS + r")\}.*?\\end\{\1\}", " ", text, flags=re.S)
    for m in re.finditer(r"\$\$(.*?)\$\$", t, re.S):
        segs.append(m.group(1))
    t = re.sub(r"\$\$.*?\$\$", " ", t, flags=re.S)
    for m in re.finditer(r"\\\[(.*?)\\\]", t, re.S):
        segs.append(m.group(1))
    t = re.sub(r"\\\[.*?\\\]", " ", t, flags=re.S)
    for m in re.finditer(r"\$([^$]+)\$", t):
        segs.append(m.group(1))
    return segs


def norm(x):
    x = re.sub(r"\s+", "", x)
    x = x.replace("\\text{and}", "\\text{与}")
    x = re.sub(r"[.,;:，。；：]+$", "", x)
    return x


def main():
    blocks = sys.argv[1:] or list(NAME)
    for b in blocks:
        f = NAME[b] + ".tex"
        sf, a, z = SRC.get(b, (f, 0, 0))
        raw = open(os.path.join(ROOT, "工程文件", "work", "src", sf), encoding="utf-8").read()
        if sf != f:
            raw = "\n".join(raw.split("\n")[a - 1:z])
        ss = [norm(x) for x in segments(raw)]
        st = [norm(x) for x in segments(open(os.path.join(ROOT, "源码", "chapters", f), encoding="utf-8").read())]
        used = [False] * len(st)
        left = []
        for s in ss:
            best, bi = -1.0, -1
            for i, t in enumerate(st):
                if used[i]:
                    continue
                r = difflib.SequenceMatcher(None, s, t).ratio()
                if r > best:
                    best, bi = r, i
            if best >= 0.9:
                used[bi] = True
            else:
                left.append((round(best, 2), s, st[bi] if bi >= 0 else ""))
        extra = [st[i] for i in range(len(st)) if not used[i]]
        print("[%s] src %d / tex %d | 未对上 src %d tex %d" % (b, len(ss), len(st), len(left), len(extra)))
        for r, s, close in left[:6]:
            print("   src?", r, s[:110])
            print("   near ", close[:110])
        for s in extra[:8]:
            print("   tex+ ", s[:110])


main()
