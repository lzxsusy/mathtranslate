# -*- coding: utf-8 -*-
"""比较 src 与译文的数学内容多重集，找出被改动/漏掉的公式。
用法: python mathdiff.py [块 ...]   (省略块则全部)
"""
import re, sys, os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
NAME = {"00a":"00a_intro","00b":"00b_intro","01":"01_prelim","02":"02_local","03":"03_dual",
        "04a":"04a_global","04b":"04b_global","05":"05_compare","06":"06_ran","07":"07_general",
        "08":"08_appA","09":"09_appB","10":"10_appC","11":"11_appD"}
BLOCKS = list(NAME)

def strip_comments(s):
    out = []
    for line in s.split("\n"):
        cut = len(line)
        for i, ch in enumerate(line):
            if ch == "%" and (i == 0 or line[i-1] != "\\"):
                cut = i
                break
        out.append(line[:cut])
    return "\n".join(out)

ENVS = r"equation\*?|align\*?|multline\*?|gather\*?|eqnarray\*?|CD"

def segments(text):
    text = strip_comments(text)
    segs = []
    for m in re.finditer(r"\\begin\{(" + ENVS + r")\}(.*?)\\end\{\1\}", text, re.S):
        segs.append(("env", m.group(2)))
    t = re.sub(r"\\begin\{(" + ENVS + r")\}.*?\\end\{\1\}", " ", text, flags=re.S)
    for m in re.finditer(r"\$\$(.*?)\$\$", t, re.S):
        segs.append(("display", m.group(1)))
    t = re.sub(r"\$\$.*?\$\$", " ", t, flags=re.S)
    for m in re.finditer(r"\\\[(.*?)\\\]", t, re.S):
        segs.append(("bracket", m.group(1)))
    t = re.sub(r"\\\[.*?\\\]", " ", t, flags=re.S)
    for m in re.finditer(r"\$([^$]+)\$", t):
        segs.append(("inline", m.group(1)))
    return segs

SRC = {"00a": ("00_intro.tex", 1, 126), "00b": ("00_intro.tex", 127, 682),
       "04a": ("04_global.tex", 1, 350), "04b": ("04_global.tex", 351, 842)}

def norm(x):
    x = re.sub(r"\s+", "", x)
    x = x.replace("\\text{and}", "\\text{与}")
    x = re.sub(r"[.,;:，。；：]+$", "", x)
    return x

def main():
    blocks = sys.argv[1:] or BLOCKS
    total = 0
    for b in blocks:
        f = NAME[b] + ".tex"
        if b in SRC:
            sf, a, z = SRC[b]
            srcp = os.path.join(ROOT, "工程文件", "work", "src", sf)
        else:
            srcp = os.path.join(ROOT, "工程文件", "work", "src", f)
        texp = os.path.join(ROOT, "源码", "chapters", f)
        if not os.path.exists(srcp) or not os.path.exists(texp):
            print("[%s] 缺文件" % b)
            total += 1
            continue
        if not open(texp, encoding="utf-8").read().strip():
            print("[%s] 译文为空" % b)
            continue
        raw = open(srcp, encoding="utf-8").read()
        if b in SRC:
            raw = "\n".join(raw.split("\n")[SRC[b][1]-1:SRC[b][2]])
        ss, st = segments(raw), segments(open(texp, encoding="utf-8").read())
        cs, ct = Counter(norm(x) for _, x in ss), Counter(norm(x) for _, x in st)
        miss, extra = cs - ct, ct - cs
        nm, ne = sum(miss.values()), sum(extra.values())
        total += nm + ne
        print("[%s] src %d 段 / tex %d 段 ; 缺 %d 增 %d" % (b, len(ss), len(st), nm, ne))
        for k in list(miss)[:5]:
            print("   缺:", k[:170])
        for k in list(extra)[:5]:
            print("   增:", k[:170])
    print("=== 差异段合计:", total)

main()
