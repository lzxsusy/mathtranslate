# -*- coding: utf-8 -*-
"""把 source/main_orig.tex 按章节边界切成 src_chunks/chNN.tex（让每个子代理只读自己那一块）。"""
import os, json, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'source', 'main_orig.tex')
OUT = os.path.join(ROOT, '工程文件', 'work', 'src_chunks')
os.makedirs(OUT, exist_ok=True)

CHUNKS = [
    ('ch01', 113, 278),
    ('ch02', 279, 478),
    ('ch03', 479, 783),
    ('ch04', 784, 1069),
    ('ch05', 1070, 1362),
    ('ch06', 1363, 1675),
    ('ch07', 1676, 1917),
    ('ch08', 1918, 2103),
    ('ch09', 2104, 2283),
    ('ch10', 2284, 2522),
    ('ch11', 2523, 2780),
    ('ch12', 2781, 2856),
    ('refs', 2857, None),
]

lines = open(SRC, encoding='utf-8').read().split('\n')
print('total lines:', len(lines))

info = []
for cid, a, b in CHUNKS:
    b = b or len(lines)
    body = '\n'.join(lines[a-1:b])
    path = os.path.join(OUT, cid + '.tex')
    open(path, 'w', encoding='utf-8', newline='\n').write(body)
    info.append(dict(id=cid, line_from=a, line_to=b, chars=len(body), lines=b-a+1))
    print('%-5s %5d-%-5d %6d chars %4d lines | first=%r | last=%r' % (
        cid, a, b, len(body), b-a+1,
        (lines[a-1][:60] if a-1 < len(lines) else ''),
        (lines[b-1][:60] if b-1 < len(lines) else '')))

json.dump(info, open(os.path.join(OUT, 'index.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
