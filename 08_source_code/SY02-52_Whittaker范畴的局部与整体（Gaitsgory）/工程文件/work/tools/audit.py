#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""SY02-52 机械门：结构核对（structure）与编号复现（numbers）。
用法（在项目根执行）：
  python 工程文件/work/tools/audit.py structure
  python 工程文件/work/tools/audit.py numbers
"""
import csv, os, re, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SRC = os.path.join(ROOT, '工程文件', 'work', 'src')
CH = os.path.join(ROOT, '源码', 'chapters')
NOTES = os.path.join(ROOT, '工程文件', 'work', 'notes')
CARDS = os.path.join(ROOT, '工程文件', 'work', 'cards')

# block -> (chapter file, src file, src line range or None, items file)
BLOCKS = [
    ('00a', '00a_intro.tex', '00_intro.tex', (1, 126), '00a'),
    ('00b', '00b_intro.tex', '00_intro.tex', (127, 682), '00b'),
    ('01', '01_prelim.tex', '01_prelim.tex', None, '01_prelim'),
    ('02', '02_local.tex', '02_local.tex', None, '02_local'),
    ('03', '03_dual.tex', '03_dual.tex', None, '03_dual'),
    ('04a', '04a_global.tex', '04_global.tex', (1, 350), '04a'),
    ('04b', '04b_global.tex', '04_global.tex', (351, 842), '04b'),
    ('05', '05_compare.tex', '05_compare.tex', None, '05_compare'),
    ('06', '06_ran.tex', '06_ran.tex', None, '06_ran'),
    ('07', '07_general.tex', '07_general.tex', None, '07_general'),
    ('08', '08_appA.tex', '08_appA.tex', None, '08_appA'),
    ('09', '09_appB.tex', '09_appB.tex', None, '09_appB'),
    ('10', '10_appC.tex', '10_appC.tex', None, '10_appC'),
    ('11', '11_appD.tex', '11_appD.tex', None, '11_appD'),
]

ENVS = ['thm', 'prop', 'lem', 'cor', 'rem', 'qthm', 'qlem', 'defn', 'conj', 'claim', 'ax', 'quest']


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def src_slice(src, rng):
    lines = read(os.path.join(SRC, src)).splitlines()
    if rng:
        return '\n'.join(lines[rng[0] - 1:rng[1]])
    return '\n'.join(lines)


def count_heads(tex):
    ssec = len(re.findall(r'\\ssec\{', tex))
    sssec = len(re.findall(r'\\sssec\{', tex))
    envs = {e: len(re.findall(r'\\begin\{%s\}' % e, tex)) for e in ENVS}
    return ssec, sssec, envs


def labels(tex):
    return set(re.findall(r'\\label\{([^}]*)\}', tex))


def structure():
    bad = 0
    total_items = 0
    for blk, out, src, rng, iname in BLOCKS:
        cp = os.path.join(CH, out)
        if not os.path.exists(cp):
            print(f'[{blk}] MISSING chapter {out}')
            bad += 1
            continue
        tex = read(cp)
        rows = list(csv.DictReader(open(os.path.join(NOTES, iname + '_items.tsv'), encoding='utf-8'), delimiter='\t'))
        want = {k: 0 for k in ['ssec', 'sssec'] + ENVS}
        for r in rows:
            if r['kind'] in want:
                want[r['kind']] += 1
        ssec, sssec, envs = count_heads(tex)
        total_items += len(rows)
        issues = []
        if ssec != want['ssec']:
            issues.append(f'ssec {ssec}!={want["ssec"]}')
        if sssec != want['sssec']:
            issues.append(f'sssec {sssec}!={want["sssec"]}')
        for e in ENVS:
            if envs[e] != want[e]:
                issues.append(f'{e} {envs[e]}!={want[e]}')
        lw = labels(src_slice(src, rng))
        lg = labels(tex)
        miss, extra = lw - lg, lg - lw
        if miss:
            issues.append(f'label missing {len(miss)}: {sorted(miss)[:4]}')
        if extra:
            issues.append(f'label extra {len(extra)}: {sorted(extra)[:4]}')
        # cards
        nmark = len(re.findall(r'^\s*% @card:', tex, re.M))
        tsv = os.path.join(CARDS, blk + '_cards.tsv')
        nrow = 0
        if os.path.exists(tsv):
            nrow = max(0, len([l for l in read(tsv).splitlines() if l.strip()]) - 1)
        if nmark != nrow:
            issues.append(f'cards marker {nmark} != tsv {nrow}')
        for m in re.finditer(r'^\s*% @card:.*?\|\s*([^|]*?):(\d+)\s*$', tex, re.M):
            ln = int(m.group(2))
            if ln > len(tex.splitlines()):
                issues.append(f'anchor line {ln} out of range')
        status = 'OK ' if not issues else 'FAIL'
        if issues:
            bad += 1
        print(f'{status} [{blk}] items={len(rows)} ssec={ssec}/{want["ssec"]} sssec={sssec}/{want["sssec"]} '
              f'envs={sum(envs.values())}/{sum(want[e] for e in ENVS)} cards={nmark}/{nrow}  ' + '; '.join(issues))
    print(f'\n合计条目 {total_items}（应为 403，含 00a）; 有问题的块 {bad}')
    return bad


def numbers():
    import pymupdf as fitz
    pdf = os.path.join(ROOT, '源码', 'main.pdf')
    d = fitz.open(pdf)
    pages = [p.get_text() for p in d]
    # 跳过目录页（其条目形如「0.1 xxx . . . 2」会造成误配）
    toc = [i for i, t in enumerate(pages) if t.lstrip().startswith('目录')]
    lines = []
    for i, t in enumerate(pages):
        if i in toc:
            continue
        for l in t.splitlines():
            l = l.strip()
            if l:
                lines.append((i + 1, l))
    rows = list(csv.DictReader(open(os.path.join(ROOT, '工程文件', 'work', 'items.tsv'), encoding='utf-8'), delimiter='\t'))
    pos = 0
    miss = []
    pgdiff = []
    for r in rows:
        num = r['num']
        pat = re.compile(r'^(?:(?:定理|命题|引理|推论|注|定义|拟定理|拟引理|断言|问题)\s*)?' + re.escape(num) + r'\.(?=\s|$)')
        found = -1
        for i in range(pos, len(lines)):
            if pat.match(lines[i][1]):
                found = i
                break
        if found < 0:
            miss.append(num)
        else:
            pos = found
            try:
                pgdiff.append(lines[found][0] - int(r['page']))
            except ValueError:
                pass
    print(f'items={len(rows)} matched={len(rows)-len(miss)} missing={len(miss)}')
    if pgdiff:
        from collections import Counter
        print('页差分布(译本页-原书页):', dict(Counter(pgdiff).most_common(6)))
    if miss:
        print('missing:', ' '.join(miss[:40]))
    return len(miss)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'structure'
    if mode == 'structure':
        sys.exit(1 if structure() else 0)
    elif mode == 'numbers':
        sys.exit(1 if numbers() else 0)
    else:
        print('unknown mode'); sys.exit(2)
