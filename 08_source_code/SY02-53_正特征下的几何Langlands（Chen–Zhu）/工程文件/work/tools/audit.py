#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""SY02-53 机械门：结构核对（structure）与编号复现（numbers）。
用法（在项目根执行）：
  python 工程文件/work/tools/audit.py structure
  python 工程文件/work/tools/audit.py numbers
  python 工程文件/work/tools/audit.py cards
"""
import csv, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SRC = os.path.join(ROOT, '工程文件', 'work', 'src')
CH = os.path.join(ROOT, '源码', 'chapters')
NOTES = os.path.join(ROOT, '工程文件', 'work', 'notes')
CARDS = os.path.join(ROOT, '工程文件', 'work', 'cards')
PDF = os.path.join(ROOT, '源码', 'main.pdf')

BLOCKS = [
    ('00', '00_intro.tex', '00_intro.tex'),
    ('01', '01_hitchin.tex', '01_hitchin.tex'),
    ('02', '02_dual1.tex', '02_dual1.tex'),
    ('03', '03_dual2.tex', '03_dual2.tex'),
    ('04', '04_mult.tex', '04_mult.tex'),
    ('05', '05_main.tex', '05_main.tex'),
    ('06', '06_appA.tex', '06_appA.tex'),
    ('07', '07_appB.tex', '07_appB.tex'),
    ('08', '08_appC.tex', '08_appC.tex'),
]

ENVMAP = {
    'subsection': ['subsection'],
    'thm': ['thm', 'thm-dfn'],
    'prop': ['prop', 'proposition'],
    'lem': ['lem', 'lemma'],
    'cor': ['cor', 'corollary', 'coro'],
    'defn': ['definition', 'defn'],
    'rem': ['remark', 'rem'],
    'ex': ['example', 'ex'],
    'conj': ['conj', 'conjecture'],
}
KINDS = list(ENVMAP)


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def labels(tex):
    return set(re.findall(r'\\label\{([^}]*)\}', tex))


VERB = __import__('re').compile(r'\\verb(.)(.*?)\1')

def structure():
    bad = 0
    total = 0
    for blk, out, src in BLOCKS:
        cp = os.path.join(CH, out)
        if not os.path.exists(cp):
            print(f'[{blk}] MISSING {out}')
            bad += 1
            continue
        tex = read(cp)
        src_tex = read(os.path.join(SRC, src))
        rows = list(csv.DictReader(open(os.path.join(NOTES, src.replace('.tex','') + '_items.tsv'), encoding='utf-8'), delimiter='\t'))
        want = {}
        for r in rows:
            want[r['kind']] = want.get(r['kind'], 0) + 1
        issues = []
        for k in KINDS:
            got = 0
            if k == 'subsection':
                got = len(re.findall(r'\\subsection(?:\[[^\]]*\])?\{', VERB.sub('', tex)))
            else:
                for e in ENVMAP[k]:
                    got += len(re.findall(r'\\begin\{%s\}' % re.escape(e), tex))
            exp = want.get(k, 0)
            if got != exp:
                issues.append(f'{k} {got}!={exp}')
        ls, lc = labels(src_tex), labels(tex)
        if ls - lc:
            issues.append(f'缺 label {sorted(ls - lc)[:5]}')
        if lc - ls:
            issues.append(f'多 label {sorted(lc - ls)[:5]}')
        ncard = len(re.findall(r'% @card:', tex))
        tsvp = os.path.join(CARDS, blk + '_cards.tsv')
        ntsv = 0
        if os.path.exists(tsvp):
            ntsv = len([l for l in read(tsvp).splitlines() if l.strip()]) - 1
        if ncard != ntsv:
            issues.append(f'卡片标记 {ncard} != tsv {ntsv}')
        total += len(rows)
        if issues:
            bad += 1
            print(f'[{blk}] FAIL ' + '; '.join(issues))
        else:
            print(f'[{blk}] OK  items={len(rows)} cards={ncard}')
    print(f'合计 items={total}  失败块={bad}')
    return bad


def numbers():
    import pymupdf
    d = pymupdf.open(PDF)
    stream = []
    for i in range(d.page_count):
        t = d[i].get_text()
        if t.lstrip().startswith('目录'):
            continue
        for l in t.split('\n'):
            stream.append((l.strip(), i + 1))
    # 译文定理头为「定理 1.2.1.」；小节头为「3.1. 标题」
    stpat = re.compile(r'^(?:定理|命题|引理|推论|定义|注|例|猜想|定理-定义)\s*([0-9A-C]+\.[0-9]+\.[0-9]+)\s*(?:\([^)]*\))?\.')
    subpat = re.compile(r'^([0-9A-C]+\.[0-9]+)$')
    barepat = re.compile(r'^([0-9A-C]+\.[0-9]+\.[0-9]+)\.')
    found = []
    for l, p in stream:
        m = stpat.match(l)
        if not m:
            m = barepat.match(l)
            if m and not re.match(r'^\(' , l):
                found.append((m.group(1), p))
                continue
        if m:
            found.append((m.group(1), p))
            continue
        m = subpat.match(l)
        if m:
            found.append((m.group(1), p))
    rows = [r for r in csv.DictReader(open(os.path.join(ROOT, '工程文件', 'work', 'items.tsv'), encoding='utf-8'), delimiter='\t')]
    exp = [(r['num'], int(r['page'])) for r in rows if r['kind'] != 'section']
    i = 0
    missing = []
    for num, pg in exp:
        j = i
        while j < len(found) and found[j][0] != num:
            j += 1
        if j == len(found):
            missing.append(num)
        else:
            i = j + 1
    print(f'items={len(exp)} 命中={len(exp)-len(missing)} missing={len(missing)}')
    if missing:
        print('缺:', missing[:20])
    return len(missing)


def cards():
    tot = 0
    for blk, out, src in BLOCKS:
        tsvp = os.path.join(CARDS, blk + '_cards.tsv')
        if not os.path.exists(tsvp):
            print(f'[{blk}] 无 cards.tsv')
            continue
        rows = [l.split('\t') for l in read(tsvp).splitlines() if l.strip()][1:]
        tex = read(os.path.join(CH, out))
        ncards = len(re.findall(r'% @card:', tex))
        anchors = [r[7] for r in rows if len(r) >= 8]
        bad_anchor = sum(1 for a in anchors if not a.startswith('源码/chapters/' + out))
        tot += len(rows)
        print(f'[{blk}] cards={len(rows)} @card={ncards} 锚点异常={bad_anchor}')
    print('合计', tot)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'structure'
    if cmd == 'structure':
        sys.exit(1 if structure() else 0)
    elif cmd == 'numbers':
        sys.exit(1 if numbers() else 0)
    elif cmd == 'cards':
        cards()
