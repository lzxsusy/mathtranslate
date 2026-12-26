# -*- coding: utf-8 -*-
import sys, os, re, json, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
WORK = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-141_约化群的chtoucas与整体Langlands参数化\工程文件\work"
src = open(os.path.join(WORK, "source_fr.tex"), encoding="utf-8").read()
src_plain = re.sub(r'\\[a-zA-Z]+\*?', ' ', src)
src_plain = src_plain.replace('~', ' ')

def letters(s):
    s = unicodedata.normalize("NFKD", s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]', '', s.lower())

nsrc = letters(src_plain)
# map normalized index -> original index by proportional approx: build map
idxmap = []
for i, ch in enumerate(src_plain):
    c = letters(ch)
    if c:
        idxmap.extend([i]*len(c))
nsrc_full = ''.join(c for ch in src_plain for c in letters(ch))
assert len(idxmap) == len(nsrc_full)

def line_of_idx(q):
    return src_plain.count("\n", 0, q) + 1

ptxts = []
for i in range(1, 185):
    t = open(os.path.join(WORK, "pages", f"p{i:03d}.txt"), encoding="utf-8").read()
    t = t.split("\n", 1)[1].strip()
    ptxts.append(t)

pos = 0
bounds = {1: 1}
failures = []
for p in range(2, 185):
    t = ptxts[p-1]
    words = re.findall(r"[A-Za-zÀ-ÿ'’\-]+", t)
    cand = None
    # generate candidate windows of lengths 6-12 words starting in first 60 words
    for wlen in (10, 8, 6):
        for si in range(0, min(70, len(words)-wlen)):
            snip = letters(' '.join(words[si:si+wlen]))
            if len(snip) < 25: continue
            k = nsrc_full.find(snip, max(0,pos-500))
            if k >= 0:
                cand = k
                break
        if cand is not None: break
    if cand is None:
        failures.append(p)
        continue
    pos = cand
    bounds[p] = line_of_idx(idxmap[pos])
print("failures:", len(failures), failures)
for p in range(1, 45):
    print(p, bounds.get(p))
json.dump(bounds, open(r"D:\数译发布\_tmp_sy02141\page_to_line.json", "w"), ensure_ascii=False)
