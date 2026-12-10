# -*- coding: utf-8 -*-
"""Mechanical cross-checks v2: display/equation math only."""
import re, sys, io, difflib

ROOT = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE"
SRC = ROOT + r"\工程文件\work\source_sections\%s.tex"
TGT = ROOT + r"\源码\chunks\%s.tex"

def load(p):
    return io.open(p, encoding="utf-8").read().replace("\r\n", "\n")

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

def dispmath(s):
    s = strip_comments(s)
    chunks = []
    for pat in (r"\$\$(.+?)\$\$", r"\\\[(.+?)\\\]"):
        for m in re.finditer(pat, s, re.S):
            chunks.append(m.group(1))
    for env in ("equation", "multline", "align", "gather"):
        for m in re.finditer(r"\\begin\{%s\*?\}(.+?)\\end\{%s\*?\}" % (env, env), s, re.S):
            chunks.append(m.group(1))
    out = []
    for c in chunks:
        c = re.sub(r"\s+", "", c)
        c = c.replace(r"\text{与}", r"\text{and}").replace("与", "and")
        c = re.sub(r"[.,;]+$", "", c)
        out.append(c)
    return out

def envblocks(s, env):
    return [(m.start(), m.group(1)) for m in re.finditer(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (env, env), s, re.S)]

def main(ch):
    a = load(SRC % ch); b = load(TGT % ch)
    print("=" * 100); print("## %s" % ch)
    ma, mb = dispmath(a), dispmath(b)
    print("-- display math: src=%d tgt=%d" % (len(ma), len(mb)))
    if ma == mb:
        print("   IDENTICAL"); return
    sm = difflib.SequenceMatcher(None, ma, mb, autojunk=False)
    n = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal": continue
        n += 1
        print("  [%s] src[%d:%d] tgt[%d:%d]" % (tag, i1, i2, j1, j2))
        for x in ma[i1:i2]: print("     - " + x[:500])
        for x in mb[j1:j2]: print("     + " + x[:500])
        if n > 80: print("  ...truncated"); break

if __name__ == "__main__":
    for ch in sys.argv[1:]:
        main(ch)
