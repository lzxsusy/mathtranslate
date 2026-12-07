# -*- coding: utf-8 -*-
import re, os, sys, glob

BASE = r"C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks"

envs = ["equation", "align", "gather", "multline", "eqnarray", "alignat", "figure", "table", "thebibliography"]
label_re = re.compile(r"\\label\{([^}]*)\}")
ref_re = re.compile(r"\\(?:eq)?ref\{([^}]*)\}")
cite_re = re.compile(r"\\cite\{([^}]*)\}")
zh_re = re.compile(r"[\u4e00-\u9fff]")

def split_eqs(text):
    # 统计 equation-like 环境开始与编号行（简单近似：环境 begin 数 + 非星号 align 的 \\ 行）
    out = {}
    for e in envs:
        out[e] = len(re.findall(r"\\begin\{%s\*?\}" % e, text))
    return out

rows = []
for i in range(1, 9):
    name = "ch%02d" % i
    src = os.path.join(BASE, "orig_%s.tex" % name)
    dst = os.path.join(BASE, "%s.tex" % name)
    if not os.path.exists(dst):
        continue
    s = open(src, encoding="utf-8").read()
    d = open(dst, encoding="utf-8").read()
    sl, dl = set(label_re.findall(s)), set(label_re.findall(d))
    sc, dc = set(), set()
    for m in cite_re.findall(s): sc |= set(x.strip() for x in m.split(","))
    for m in cite_re.findall(d): dc |= set(x.strip() for x in m.split(","))
    sr = set(ref_re.findall(s)); dr = set(ref_re.findall(d))
    zh = len(zh_re.findall(d))
    rows.append((name, os.path.getsize(dst), zh, split_eqs(s), split_eqs(d),
                 len(sl), len(dl), len(sl - dl), len(dl - sl),
                 len(sc), len(dc), len(sc - dc), len(dc - sc),
                 len(sr), len(dr), len(sr - dr), len(dr - sr),
                 sorted(sl - dl), sorted(dl - sl), sorted(sc - dc), sorted(dc - sc)))

print("chunk bytes zh | eq orig/new | labels orig/new miss/extra | cites miss/extra | refs miss/extra")
for r in rows:
    name, size, zh, se, de, sl, dl, lm, le, sc, dc, cm, ce, sr, dr, rm, re_, lmiss, lextra, cmiss, cextra = r
    print(f"{name} {size} {zh} | eq {se['equation']}/{de['equation']} align {se['align']}/{de['align']} | labels {sl}/{dl} -{lm}/+{le} | cites {sc}/{dc} -{cm}/+{ce} | refs {sr}/{dr} -{rm}/+{re_}")
    if lmiss: print("   MISSING labels:", lmiss[:12])
    if lextra: print("   EXTRA labels:", lextra[:12])
    if cmiss: print("   MISSING cites:", cmiss[:10])
    if cextra: print("   EXTRA cites:", cextra[:10])
