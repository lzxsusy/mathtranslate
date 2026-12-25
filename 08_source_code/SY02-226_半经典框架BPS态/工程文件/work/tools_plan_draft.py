#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Draft chunk planner for SY02-226 (not part of final build)."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / '工程文件' / 'work' / 'arxiv_src' / 'MRVframedP3v2.tex'
l = SRC.read_text(encoding='utf-8').splitlines()
start, end, maxchars = 384, 8113, 22000
heads = []
for i in range(start, end + 1):
    s = l[i-1]
    m = re.match(r'\s*\\(section|subsection|subsubsection)(\*)?\s*(?:\[[^\]]*\]\s*)?\{', s)
    if m:
        heads.append((i, m.group(1) + (m.group(2) or ''), s.strip()))
units = []
for k, (i, lvl, title) in enumerate(heads):
    nxt = heads[k+1][0] if k+1 < len(heads) else end + 1
    chars = sum(len(l[j-1]) + 1 for j in range(i, nxt))
    units.append(dict(a=i, b=nxt-1, chars=chars, lvl=lvl, title=title))

def flush(cur, part):
    if cur:
        print('PACK %02d: %d-%d chars=%d units=%d :: %s ... %s' % (part, cur[0]['a'], cur[-1]['b'], sum(x['chars'] for x in cur), len(cur), cur[0]['title'][:90], cur[-1]['title'][:60]))

part, cur = 1, []
for u in units:
    if cur and sum(x['chars'] for x in cur) + u['chars'] > maxchars:
        flush(cur, part)
        part += 1
        cur = []
    cur.append(u)
flush(cur, part)
