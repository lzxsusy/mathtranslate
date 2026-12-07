# -*- coding: utf-8 -*-
import re
p = r'C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks\ch02.tex'
s = open(p, encoding='utf-8').read()
t = re.sub(r'\\begin\{equation\}.*?\\end\{equation\}', '', s, flags=re.S)
t = re.sub(r'\\insfig(?:scaled)?\{[^}]*\}', '', t)
t = re.sub(r'\$[^$]*\$', ' ', t)          # inline math
t = re.sub(r'\\[a-zA-Z]+\*?', ' ', t)     # commands
t = re.sub(r'[{}]', ' ', t)
hits = []
for m in re.finditer(r'(?:[A-Za-z][A-Za-z\'-]*)(?:[\s,]+(?:[A-Za-z][A-Za-z\'-]*)){3,}', t):
    seg = m.group(0).strip()
    hits.append(seg)
print("residual english runs (>=4 words):", len(hits))
for h in hits:
    print("  ", h)
# also: any line without any CJK char that is long text?
print("---- lines lacking CJK (excluding pure latex/blank) ----")
for i, ln in enumerate(s.splitlines(), 1):
    if not ln.strip():
        continue
    if not re.search(r'[\u4e00-\u9fff]', ln):
        print(i, ln[:110])
