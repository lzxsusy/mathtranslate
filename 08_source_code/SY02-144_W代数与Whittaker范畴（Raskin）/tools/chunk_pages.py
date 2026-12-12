# -*- coding: utf-8 -*-
"""估算每个源文块的起始印刷页（用于契约卡与分块表）。"""
import os, re, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "工程文件/work/源文")
PAGES = os.path.join(ROOT, "工程文件/work/pages")

pages = []
for i in range(1, 97):
    p = os.path.join(PAGES, "p%03d.txt" % i)
    if os.path.exists(p):
        pages.append(open(p, encoding="utf-8", errors="replace").read())

def norm(s):
    s = unicodedata.normalize("NFKD", s)
    return re.sub(r"[^a-z0-9 ]+", " ", s.lower())

def probe_page(words):
    for k in (10, 8, 6, 5, 4):
        pr = " ".join(words[:k])
        if len(pr) < 15:
            continue
        for idx, pg in enumerate(pages):
            if pr in norm(pg):
                return idx + 1
    return None

for fn in sorted(os.listdir(SRC)):
    if not fn.endswith(".tex"):
        continue
    txt = open(os.path.join(SRC, fn), encoding="utf-8", errors="replace").read()
    lines = [l for l in txt.split("\n") if l.strip() and not l.startswith("%")]
    head = " ".join(lines[:6])
    plain = re.sub(r"\$[^$]*\$", " ", head)
    plain = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", plain)
    plain = re.sub(r"[{}]", " ", plain)
    words = norm(plain).split()
    print(fn, probe_page(words))
