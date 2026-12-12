# -*- coding: utf-8 -*-
"""Paragraph-level paired dump (src vs tgt) for a chapter, aligned by blank-line blocks."""
import io, re, sys, difflib

ROOT = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE"
SRC = ROOT + r"\工程文件\work\source_sections\%s.tex"
TGT = ROOT + r"\源码\chunks\%s.tex"

ch = sys.argv[1]
lo = int(sys.argv[2]) if len(sys.argv) > 2 else 1
hi = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
mode = sys.argv[4] if len(sys.argv) > 4 else "pair"

def load(p):
    return io.open(p, encoding="utf-8").read().replace("\r\n", "\n")

def blocks(s):
    out, cur = [], []
    for L in s.split("\n"):
        if L.strip() == "":
            if cur:
                out.append("\n".join(cur)); cur = []
        else:
            cur.append(L)
    if cur: out.append("\n".join(cur))
    return out

A, B = blocks(load(SRC % ch)), blocks(load(TGT % ch))
print("blocks: src=%d tgt=%d  (n-th eligible pair printed only)" % (len(A), len(B)))
if mode == "count":
    sys.exit(0)

# align by markdown-ish structure: use labels/\ssec/\sssec/begin{...} as anchors, else order
def key(b):
    m = re.search(r"\\(ssec|sssec|section)\{", b)
    if m: return "S"
    m = re.search(r"\\label\{", b)
    if m: return "L"
    m = re.search(r"\\begin\{(\w+)\}", b)
    if m: return "E:" + m.group(1)
    if b.startswith("%"): return "C"
    return "P"

sm = difflib.SequenceMatcher(None, [key(x)[:1] for x in A], [key(y)[:1] for y in B], autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            n += 1
            if lo <= n <= hi:
                print("\n#### block %d [%s]" % (n, key(A[i1+k])))
                print("SRC| " + A[i1+k].replace("\n", "\nSRC| "))
                print("TGT| " + B[j1+k].replace("\n", "\nTGT| "))
    else:
        for x in A[i1:i2]:
            n += 1
            if lo <= n <= hi:
                print("\n#### block %d [%s] ONLY-SRC" % (n, key(x)))
                print("SRC| " + x.replace("\n", "\nSRC| "))
        for y in B[j1:j2]:
            n += 1
            if lo <= n <= hi:
                print("\n#### block %d [%s] ONLY-TGT" % (n, key(y)))
                print("TGT| " + y.replace("\n", "\nTGT| "))
