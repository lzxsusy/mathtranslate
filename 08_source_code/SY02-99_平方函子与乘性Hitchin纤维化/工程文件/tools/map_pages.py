# -*- coding: utf-8 -*-
"""用节/子节标题做锚点，线性内插，给 chunks.json 补 from/to 页。"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, '工程文件', 'work')
SRC = os.path.join(ROOT, 'source')
PAGES = os.path.join(WORK, 'pages')

pages = {}
for f in sorted(os.listdir(PAGES)):
    if f.endswith('.txt'):
        pages[int(f[1:4])] = re.sub(r'\s+', ' ', open(os.path.join(PAGES, f), encoding='utf-8').read())


def norm(s):
    s = re.sub(r'\$[^$]*\$', ' ', s)
    s = re.sub(r'\\[a-zA-Z]+\*?', ' ', s)
    s = re.sub(r'[{}\\^_&%#~]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()


def anchors(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    out = []
    for i, ln in enumerate(lines, 1):
        m = re.match(r'\s*\\(?:sub)?section\*?\{', ln)
        if not m:
            continue
        t = norm(ln)
        t = re.sub(r'^(subsection|section)\s*', '', t)
        if len(t) < 8:
            continue
        out.append((i, t))
    return out


def locate(anch, pages_from=1):
    res, cur = [], pages_from
    for line, t in anch:
        hit = None
        for cut in (40, 30, 22, 15):
            q = t[:cut]
            if len(q) < 10:
                continue
            for p in range(cur, max(pages) + 1):
                if q.lower() in pages[p].lower():
                    hit = p
                    break
            if hit:
                break
        if hit:
            res.append((line, hit))
            cur = hit
    return res


chunks = json.load(open(os.path.join(WORK, 'chunks.json'), encoding='utf-8'))['chunks']
for paper, src, p0, plast in (('A', 'paper1_arxiv.tex', 1, 21), ('B', 'paper2_arxiv.tex', 22, 72)):
    _src = os.path.join(SRC, src)
    A = locate(anchors(_src), p0)
    A.append((len(open(_src, encoding='utf-8').read().split('\n')) - 1, plast))
    print(paper, 'anchors:', A)
    for c in chunks:
        if c['paper'] != paper:
            continue
        s, e = c['source_start'], c['source_end']

        def interp(x):
            prev = (0, p0)
            for l, p in A:
                if l <= x:
                    prev = (l, p)
                else:
                    return prev[1] + (p - prev[1]) * (x - prev[0]) / max(1, l - prev[0])
            return prev[1]
        c['from'] = max(p0, int(round(interp(s))))
        c['to'] = max(c['from'], int(round(interp(e))))
        c['tokens'] = len(open(os.path.join(WORK, 'orig', c['id'] + '.tex'), encoding='utf-8').read()) // 3
        print(c['id'], 'p%03d-p%03d' % (c['from'], c['to']), 'src', s, e)

json.dump({'chunks': chunks}, open(os.path.join(WORK, 'chunks.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
