# -*- coding: utf-8 -*-
"""把两篇 arXiv 源码按行范围切成翻译块，并做宏改名（只改命令名，不动数学内容）。"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'source')
WORK = os.path.join(ROOT, '工程文件', 'work')
ORIG = os.path.join(WORK, 'orig')

A = open(os.path.join(SRC, 'paper1_arxiv.tex'), encoding='utf-8').read().split('\n')
B = open(os.path.join(SRC, 'paper2_arxiv.tex'), encoding='utf-8').read().split('\n')

def lines_to_text(lines):
    return '\n'.join(lines)

def rename_A(text):
    # 只改宏名，避免与 B 篇同名宏/LaTeX 保留宏冲突
    for x in 'CDEPQSXYZ':
        text = re.sub(r'\\' + x + r'(?![A-Za-z])', r'\\s' + x, text)
    text = re.sub(r'\\Vert(?![A-Za-z])', r'\\Vrt', text)
    # 引用走独立命名空间（thebibliography），不交给 biblatex
    text = re.sub(r'\\cite(?![A-Za-z])', r'\\acite', text)
    return text

def rename_B(text):
    text = re.sub(r'\\begin\{lemma\}', r'\\begin{blem}', text)
    text = re.sub(r'\\end\{lemma\}', r'\\end{blem}', text)
    return text

CHUNKS = [
    # id, paper, start, end, title
    ('a01', 'A', 232, 369, '引言：∞-范畴背景与 Gray 张量积'),
    ('a02', 'A', 370, 501, '引言：平方函子、万有性质与 GR 猜想'),
    ('a03', 'A', 502, 668, '二维 ∞-范畴：形状与 gaunt 情形'),
    ('a04', 'A', 669, 848, '二维 ∞-范畴上的 Gray 张量积'),
    ('a05', 'A', 849, 922, '双 ∞-范畴'),
    ('a06', 'A', 923, 1070, '有向 Čech 脉与平方构造'),
    ('a07', 'A', 1071, 1173, '平方函子的万有性质'),
    ('a08', 'A', 1174, 1300, '经平方表的 Gray 张量积（一）'),
    ('a09', 'A', 1301, 1435, '经平方表的 Gray 张量积（二）'),
    ('b01', 'B', 68, 212, '引言：乘性 Hitchin 纤维化与 Langlands 对偶'),
    ('b02', 'B', 213, 330, '引言：仿射 Dynkin 对偶、策略与全文结构'),
    ('b03', 'B', 331, 522, '阿贝尔对偶与 cameral 覆盖（一）'),
    ('b04', 'B', 523, 684, '对偶群、cameral 曲线与阿贝尔 Hecke'),
    ('b05', 'B', 685, 818, '广义 Hitchin 纤维化与一般纤维对偶'),
    ('b06', 'B', 819, 1007, '非扭乘性 Hitchin 纤维化：构造与群样轨迹'),
    ('b07', 'B', 1008, 1173, 'Hitchin 纤维与单连通情形对偶'),
    ('b08', 'B', 1174, 1315, '扭不变理论：折叠与扭共轭'),
    ('b09', 'B', 1316, 1465, '扭 Steinberg 截面与 A_2^(2) 情形'),
    ('b10', 'B', 1466, 1645, '扭乘性 Hitchin 纤维化'),
    ('b11', 'B', 1646, 1789, '秩 3 双线性丛：A_2^(2) 的显式计算'),
    ('b12', 'B', 1790, 1911, '附录 A：乘性几何 Langlands 纲领'),
    ('b13', 'B', 1912, 2044, '附录 B：对偶定理的拓扑证明'),
    ('b14', 'B', 2045, 2199, '附录 C：Prym 簇综述'),
]

os.makedirs(ORIG, exist_ok=True)
manifest = []
for cid, paper, s, e, title in CHUNKS:
    src = A if paper == 'A' else B
    body = lines_to_text(src[s-1:e])
    body = rename_A(body) if paper == 'A' else rename_B(body)
    header = ('%% chunk %s  paper %s  source lines %d--%d\n'
              '%% 标题：%s\n' % (cid, paper, s, e, title))
    with open(os.path.join(ORIG, cid + '.tex'), 'w', encoding='utf-8') as f:
        f.write(header + body + '\n')
    manifest.append({'id': cid, 'paper': paper, 'source_start': s, 'source_end': e,
                     'title': title, 'lines': e - s + 1})

with open(os.path.join(WORK, 'chunks.json'), 'w', encoding='utf-8') as f:
    json.dump({'chunks': manifest}, f, ensure_ascii=False, indent=1)

# 参考文献：A 篇用已有 bbl（经典 thebibliography）
bbl = open(os.path.join(SRC, 'paper1_arxiv.bbl'), encoding='utf-8').read()
with open(os.path.join(ORIG, 'refs_a.tex'), 'w', encoding='utf-8') as f:
    f.write('% 上篇参考文献（原 arXiv .bbl，amsalpha 标签）\n' + bbl)

print('chunks:', len(manifest), 'total source lines:', sum(m['lines'] for m in manifest))
for m in manifest:
    print(m['id'], m['paper'], m['source_start'], m['source_end'], m['lines'])
