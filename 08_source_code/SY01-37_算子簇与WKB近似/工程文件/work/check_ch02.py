# -*- coding: utf-8 -*-
import re, sys, unicodedata, os

base = r"C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks"
orig = open(os.path.join(base, "orig_ch02.tex"), encoding="utf-8").read()
new  = open(os.path.join(base, "ch02.tex"), encoding="utf-8").read()

def eqblocks(s):
    return re.findall(r"\\begin\{equation\}.*?\\end\{equation\}", s, re.S)

o_eq, n_eq = eqblocks(orig), eqblocks(new)
print("equation blocks:", len(o_eq), "->", len(n_eq))

# normalize only whitespace runs (space/tab) to single space for comparison, keep all else
def norm_ws(t):
    return re.sub(r"[ \t]+", " ", t)

bad = 0
for i, (a, b) in enumerate(zip(o_eq, n_eq), 1):
    if norm_ws(a) != norm_ws(b):
        bad += 1
        print(f"--- EQ {i} DIFFERS ---")
        import difflib
        for line in difflib.unified_diff(a.splitlines(), b.splitlines(), "orig", "new", lineterm="", n=1):
            print(line)
print("equations differing (whitespace-normalized):", bad)
print("equations exactly identical:", sum(1 for a,b in zip(o_eq,n_eq) if a==b), "/", len(o_eq))

def labels(s):
    return re.findall(r"\\label\{([^}]*)\}", s)
def cites(s):
    return re.findall(r"\\cite\{([^}]*)\}", s)
def eqrefs(s):
    return re.findall(r"\\eqref\{([^}]*)\}", s)
def autorefs(s):
    return re.findall(r"\\autoref\{([^}]*)\}", s)
def figs(s):
    return re.findall(r"\\insfig(?:scaled)?\{(?:[^}]*)\}", s)

for name, f in [("label", labels), ("cite", cites), ("eqref", eqrefs), ("autoref", autorefs)]:
    o, n = f(orig), f(new)
    print(f"{name}: orig={len(o)} new={len(n)}  set-equal={sorted(set(o))==sorted(set(n))}")
    if sorted(set(o)) != sorted(set(n)):
        print("  only-orig:", set(o)-set(n))
        print("  only-new:", set(n)-set(o))
    # multiset
    if sorted(o) != sorted(n):
        import collections
        co, cn = collections.Counter(o), collections.Counter(n)
        print("  multiset diff (+orig/-new):", dict(co-cn), dict(cn-co))

# figure calls: name and scale must be preserved
def figcalls(s):
    return re.findall(r"\\(insfigscaled|insfig)\{([^}]*)\}(?:\{([^}]*)\})?", s)
print("figcalls orig:", figcalls(orig))
print("figcalls new :", figcalls(new))

# inline math multiset
def inline(s):
    s2 = re.sub(r"\\begin\{equation\}.*?\\end\{equation\}", "", s, flags=re.S)
    return re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", s2, re.S)
oi, ni = inline(orig), inline(new)
import collections
co, cn = collections.Counter(oi), collections.Counter(ni)
print("inline math: orig=%d new=%d unique-set-equal=%s" % (len(oi), len(ni), sorted(set(oi))==sorted(set(ni))))
if co != cn:
    print("  only orig:", list((co-cn).elements())[:20])
    print("  only new :", list((cn-co).elements())[:20])

for e in ["equation","align","gather","multline","pmatrix","cases","itemize","enumerate","smallmatrix"]:
    print(f"env {e}: {orig.count(chr(92)+'begin{'+e+'}')} -> {new.count(chr(92)+'begin{'+e+'}')}")

# brace balance
print("brace balance orig:", orig.count("{")-orig.count("}"), "new:", new.count("{")-new.count("}"))
print("footnote count:", orig.count("\\footnote{"), new.count("\\footnote{"))
print("lines:", len(new.splitlines()))
print("bytes:", len(new.encode("utf-8")))
print("has BOM:", new.startswith("\ufeff"))
