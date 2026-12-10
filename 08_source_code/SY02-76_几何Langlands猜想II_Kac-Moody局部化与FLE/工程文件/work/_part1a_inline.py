# -*- coding: utf-8 -*-
"""Multiset comparison of ALL math fragments (inline+display) to catch content corruption."""
import re, sys, io, collections, difflib

ROOT = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE"
SRC = ROOT + r"\工程文件\work\source_sections\%s.tex"
TGT = ROOT + r"\源码\chunks\%s.tex"

def load(p): return io.open(p, encoding="utf-8").read().replace("\r\n", "\n")

def strip_comments(s):
    out = []
    for line in s.split("\n"):
        res = []; i = 0
        while i < len(line):
            c = line[i]
            if c == "\\" and i + 1 < len(line):
                res.append(line[i:i+2]); i += 2; continue
            if c == "%": break
            res.append(c); i += 1
        out.append("".join(res))
    return "\n".join(out)

def allmath(s):
    s = strip_comments(s)
    s = re.sub(r"\$\$(.+?)\$\$", lambda m: " @@D " + m.group(1) + " @@ ", s, flags=re.S)
    s = re.sub(r"\\begin\{equation\*?\}(.+?)\\end\{equation\*?\}", lambda m: " @@D " + m.group(1) + " @@ ", s, flags=re.S)
    s = re.sub(r"\\begin\{multline\*?\}(.+?)\\end\{multline\*?\}", lambda m: " @@D " + m.group(1) + " @@ ", s, flags=re.S)
    out = []
    for m in re.finditer(r"\$([^$]+?)\$", s, flags=re.S):
        out.append(m.group(1))
    return out

def norm(c):
    c = re.sub(r"\s+", "", c)
    c = re.sub(r"\\text\{[^}]*\}", "", c)
    c = re.sub(r"\\on\{[^}]*\}", lambda m: m.group(0), c)
    c = re.sub(r"[.,;]+$", "", c)
    return c

def main(ch):
    a, b = load(SRC % ch), load(TGT % ch)
    ma = collections.Counter(norm(x) for x in allmath(a))
    mb = collections.Counter(norm(x) for x in allmath(b))
    print("=" * 90); print("## %s  inline-math distinct src=%d tgt=%d" % (ch, len(ma), len(mb)))
    onlya = ma - mb; onlyb = mb - ma
    if not onlya and not onlyb:
        print("   multiset identical"); return
    # pair near-identical entries to reduce noise
    la = list(onlya.elements()); lb = list(onlyb.elements())
    used = set(); pairs = []; ra = []
    for x in la:
        best = None; bs = 0.0
        for j, y in enumerate(lb):
            if j in used: continue
            r = difflib.SequenceMatcher(None, x, y, autojunk=False).ratio()
            if r > bs: bs, best = r, j
        if best is not None and bs >= 0.75:
            used.add(best); pairs.append((x, lb[best], round(bs, 2)))
        else:
            ra.append(x)
    rb = [y for j, y in enumerate(lb) if j not in used]
    if pairs:
        print("   -- near pairs (content changed):")
        for x, y, r in pairs: print("    S: %s\n    T: %s   (r=%s)" % (x[:260], y[:260], r))
    if ra:
        print("   -- only in SOURCE (dropped/rewritten):")
        for x in ra: print("    - " + x[:260])
    if rb:
        print("   -- only in TARGET (added):")
        for y in rb: print("    + " + y[:260])

if __name__ == "__main__":
    for ch in sys.argv[1:]: main(ch)
