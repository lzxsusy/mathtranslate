# -*- coding: utf-8 -*-
import re, io, collections

base = r"C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks"
def load(name):
    with io.open(base + "\\" + name, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")

orig = load("orig_ch06a.tex")
tran = load("ch06a.tex")

print("== environment counts (orig / tran) ==")
for e in ["equation", "align", "gather", "alignat", "multline", "subequations"]:
    a = len(re.findall(r"\\begin\{" + e + r"\}", orig))
    b = len(re.findall(r"\\begin\{" + e + r"\}", tran))
    print("%-14s %3d %3d %s" % (e, a, b, "" if a == b else "<== MISMATCH"))

def norm(s):
    return re.sub(r"\s+", " ", s).strip()

# ---------- display math blocks ----------
DPAT = re.compile(r"\\begin\{(equation|align|gather|alignat|multline)\*?\}.*?\\end\{\1\*?\}", re.S)
do = DPAT.findall(orig)
to = DPAT.findall(tran)
do = [norm(x) for x in DPAT.findall(orig)]
to = [norm(x) for x in DPAT.findall(tran)]
print("\n== display blocks: orig=%d tran=%d ==" % (len(do), len(to)))
nd = 0
for i, (a, b) in enumerate(zip(do, to)):
    if a != b:
        nd += 1
        print("\n--- display %d differs" % i)
        # char-level first diff
        k = 0
        while k < min(len(a), len(b)) and a[k] == b[k]:
            k += 1
        print("ORIG ...", a[max(0, k-60):k+120])
        print("TRAN ...", b[max(0, k-60):k+120])
if len(do) != len(to):
    print("!! display count differs")
print("display blocks differing:", nd)

# ---------- inline math ----------
def inline(txt):
    txt = re.sub(r"(?<!\\)%.*", "", txt)
    return [m.group(1) for m in re.finditer(r"(?<!\\)\$(?!\$)(.+?)(?<!\\)\$", txt, re.S)]
io_ = [norm(x) for x in inline(orig)]
it = [norm(x) for x in inline(tran)]
print("\n== inline math tokens: orig=%d tran=%d ==" % (len(io_), len(it)))
co, ct = collections.Counter(io_), collections.Counter(it)
missing = co - ct
extra = ct - co
print("missing (in orig, not in tran):", len(missing))
for k, v in missing.items():
    print("   -", repr(k), "x", v)
print("extra (in tran, not in orig):", len(extra))
for k, v in extra.items():
    print("   +", repr(k), "x", v)

# order check for display blocks only is enough; inline order may legitimately change
print("\nbrace depth:", tran.count("{") - tran.count("}"), "| orig lines:", orig.count("\n"), "| tran lines:", tran.count("\n"))
print("labels:", len(re.findall(r"\\label\{", tran)), "eqref:", len(re.findall(r"\\eqref\{", tran)),
      "autoref:", len(re.findall(r"\\autoref\{", tran)), "cite:", len(re.findall(r"\\cite\{", tran)))
