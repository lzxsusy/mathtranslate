# -*- coding: utf-8 -*-
"""Length-ratio screen: flag aligned blocks whose Chinese length is an outlier vs source word count."""
import io, re, sys, difflib, statistics

ROOT = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE"
SRC = ROOT + r"\工程文件\work\source_sections\%s.tex"
TGT = ROOT + r"\源码\chunks\%s.tex"

def load(p):
    return io.open(p, encoding="utf-8").read().replace("\r\n", "\n")

def blocks(s):
    out, cur = [], []
    for L in s.split("\n"):
        if L.strip() == "":
            if cur: out.append("\n".join(cur)); cur = []
        else:
            cur.append(L)
    if cur: out.append("\n".join(cur))
    return out

def key(b):
    m = re.search(r"\\(ssec|sssec|section|ssec)\{", b)
    return "S" if m else "P"

def words(b):
    t = re.sub(r"\\[a-zA-Z]+\*?", " ", b)
    t = re.sub(r"[{}$\\]", " ", t)
    return len([w for w in t.split() if re.search(r"[A-Za-z]", w)])

def han(b):
    return len(re.findall(r"[\u4e00-\u9fff]", b))

ch = sys.argv[1]
thresh = float(sys.argv[2]) if len(sys.argv) > 2 else 0.55
A, B = blocks(load(SRC % ch)), blocks(load(TGT % ch))
sm = difflib.SequenceMatcher(None, [key(x) for x in A], [key(y) for y in B], autojunk=False)
pairs = []
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            n += 1
            a, b = A[i1+k], B[j1+k]
            wa, hb = words(a), han(b)
            if wa >= 6:
                pairs.append((n, wa, hb, hb / wa, a, b))
    else:
        for x in A[i1:i2]:
            n += 1
            print("!! block %d ONLY-SRC: %s" % (n, x[:300].replace("\n", " / ")))
        for y in B[j1:j2]:
            n += 1
            print("!! block %d ONLY-TGT: %s" % (n, y[:300].replace("\n", " / ")))
rs = [p[3] for p in pairs]
med = statistics.median(rs)
print("## %s blocks=%d with-words=%d median ratio=%.2f" % (ch, len(A), len(pairs), med))
for n, wa, hb, r, a, b in pairs:
    if r < med * thresh or r > med * (2 - thresh):
        print("\n### block %d ratio=%.2f (W=%d,H=%d, med=%.2f)" % (n, r, wa, hb, med))
        print("SRC| " + a.replace("\n", " / "))
        print("TGT| " + b.replace("\n", " / "))
