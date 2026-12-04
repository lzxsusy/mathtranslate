# -*- coding: utf-8 -*-
"""Split the two source papers into translation units (untranslated .tex pieces)."""
import os, re, json

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'source')
OUT = os.path.join(ROOT, '源码', '源文')
os.makedirs(OUT, exist_ok=True)

def read(p):
    b = open(p, 'rb').read()
    b = b.replace(b'1\x84--199', b'1--199')
    b = b.replace(b'Langlands\xd5 duality', b"Langlands' duality")
    t = b.decode('utf-8')
    return t.replace('\r\n', '\n').replace('\r', '\n')

ny = read(os.path.join(SRC, 'ny_main.tex'))
lines = ny.split('\n')

def block(a, b):
    return '\n'.join(lines[a-1:b])

NY = [
 ('ch01', 582, 1083, '§1 引言（主定理、证明梗概、动机、约定、致谢）'),
 ('ch02', 1084, 1424, '§2.1–2.2 群论与 Hecke 核（Satake 范畴、仿射 Hecke 范畴、中心函子）'),
 ('ch03', 1425, 1593, '§2.3 Hecke 修正（球面/仿射 Hecke 作用、相容性）'),
 ('ch04', 1594, 1747, '§2.4 Eisenstein 级数'),
 ('ch05', 1748, 2086, '§2.5 Whittaker 层（扭 N-丛、Gm 平均 Artin–Schreier 层、Wakimoto 作用）'),
 ('ch06', 2087, 2213, '§2.6 两点分歧'),
 ('ch07', 2214, 2472, '§3.1–3.2 自守侧：丛的模空间与粗对称性'),
 ('ch08', 2473, 2707, '§3.3 可构造层（Whittaker 层、SL(2) 情形）'),
 ('ch09', 2708, 3102, '§4 谱侧：局部系统模空间、与线性/de Rham 模空间的比较、凝聚层'),
 ('ch10', 3103, 3499, '§5.1–5.2 字典与函子构造'),
 ('ch11', 3500, 3841, '§5.3 与改变级结构的相容性'),
 ('ch12', 3842, 4314, '§5.4 与 Eisenstein 级数的相容性'),
 ('ch13', 4315, 4705, '§5.5–5.6 新形式与等价性'),
 ('ch14', 4706, 4784, '§5.7 单幂幺单值的版本'),
]

fr = read(os.path.join(SRC, 'fr_src', 'fr.tex'))
flines = fr.split('\n')
FR = [
 ('fr01', 475, 669, '§1 引言（主定理陈述、与 Beraldo 工作的关系、论证纲要、致谢）'),
 ('fr02', 670, 1005, '§2 预备材料（Hecke 函子、中间结果、Gaitsgory 谱作用）'),
 ('fr03', 1006, 1486, '§3 定理证明（Setup、Step 1、Step 2）'),
]

meta = []
for cid, a, b, desc in NY:
    txt = block(a, b)
    open(os.path.join(OUT, cid + '.tex'), 'w', encoding='utf-8').write(txt)
    meta.append({'id': cid, 'part': 'NY', 'lines': [a, b], 'desc': desc, 'chars': len(txt)})
for cid, a, b, desc in FR:
    txt = '\n'.join(flines[a-1:b]).replace('^{\\dot}', '^{\\bullet}')
    open(os.path.join(OUT, cid + '.tex'), 'w', encoding='utf-8').write(txt)
    meta.append({'id': cid, 'part': 'FR', 'lines': [a, b], 'desc': desc, 'chars': len(txt)})

# bibliography source pieces
refs_ny = ny[ny.index('\\begin{thebibliography}'):]
open(os.path.join(OUT, 'refs_ny.tex'), 'w', encoding='utf-8').write(refs_ny)
bbl = read(os.path.join(SRC, 'fr_src', 'independence.bbl'))
open(os.path.join(OUT, 'refs_fr.bbl'), 'w', encoding='utf-8').write(bbl)

print(json.dumps(meta, ensure_ascii=False, indent=1))
