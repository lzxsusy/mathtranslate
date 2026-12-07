# -*- coding: utf-8 -*-
import io, re

PROJ = r"C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks"
DISPLAY = ("equation", "align", "gather", "alignat", "multline")


def sig(path):
    lines = io.open(path, encoding="utf-8").read().split("\n")
    runs = []
    cur = []
    for l in lines:
        if l.strip() == "":
            if cur:
                runs.append(cur)
                cur = []
        else:
            cur.append(l)
    if cur:
        runs.append(cur)
    out = []
    for r in runs:
        text = "\n".join(r)
        ndisp = len(re.findall(r"\\begin\{(?:" + "|".join(DISPLAY) + r")\}", text))
        nsub = len(re.findall(r"\\begin\{subequations\}", text))
        nsec = len(re.findall(r"\\(?:section|subsection)\{", text))
        nfig = len(re.findall(r"\\insfig", text))
        # first line's first few chars for identification
        head = r[0].strip()[:12]
        out.append((ndisp, nsub, nsec, nfig, head))
    return out


o = sig(PROJ + r"\orig_ch06a.tex")
t = sig(PROJ + r"\ch06a.tex")
print("orig runs:", len(o), " tran runs:", len(t))
print("orig disp sig:", [x[0] for x in o])
print("tran disp sig:", [x[0] for x in t])
print("orig subeq sig:", [x[1] for x in o])
print("tran subeq sig:", [x[1] for x in t])
print()
for i, (a, b) in enumerate(zip(o, t)):
    mark = "" if a[0] == b[0] and a[1] == b[1] and a[2] == b[2] and a[3] == b[3] else "  <<<"
    print("%2d orig d%d s%d h%d f%d | tran d%d s%d h%d f%d%s" % (i, a[0], a[1], a[2], a[3], b[0], b[1], b[2], b[3], mark))
if len(o) != len(t):
    print("\n--- extra orig runs ---")
    for i in range(len(t), len(o)):
        print(i, o[i])
    print("--- extra tran runs ---")
    for i in range(len(o), len(t)):
        print(i, t[i])
