#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""从 工程文件/work/cards/NN_cards.tsv 汇总生成
datasets/pchar/MANIFEST.tsv 与 _slots/S1..S4.tsv。

用法（项目根或任意处）：python 工程文件/work/tools/make_manifest.py
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))  # 工程根
REPO = os.path.dirname(os.path.dirname(ROOT))                   # 仓库根
CARDTSV = os.path.join(ROOT, '工程文件', 'work', 'cards')
OUT = os.path.join(REPO, 'datasets', 'pchar')

BLOCKS = [('%02d' % i, name) for i, name in enumerate([
    '00_intro', '01_hitchin', '02_dual1', '03_dual2', '04_mult',
    '05_main', '06_appA', '07_appB', '08_appC'])]

DIRS = {'concept': 'concepts', 'derivation': 'derivations', 'remark': 'remarks',
        'conjecture': 'conjectures', 'example': 'examples'}

# 槽位：按块分组
SLOTS = {
    'S1': ['00', '01', '02', '03'],
    'S2': ['04', '05'],
    'S3': ['06', '07'],
    'S4': ['08'],
}

COLS = ['id', 'block', 'slot', 'slug', 'type', 'orig_type', 'num', 'page', 'section',
        'title', 'dir', 'anchor', 'value']


def main():
    rows = []
    for blk, name in BLOCKS:
        p = os.path.join(CARDTSV, blk + '_cards.tsv')
        if not os.path.exists(p):
            print('缺', p)
            continue
        for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'):
            orig = r['type'].strip()
            typ = 'concept' if orig == 'statement' else orig
            if typ not in DIRS:
                print('跳过非法 type', r['slug'], typ)
                continue
            slot = '-'.join(s for s, v in SLOTS.items() if blk in v) or 'S9'
            rows.append({
                'id': 'pchar/%s/%s' % (typ, r['slug']),
                'block': blk, 'slot': slot, 'slug': r['slug'], 'type': typ,
                'orig_type': orig,
                'num': r['num'], 'page': r['page'], 'section': r['section'],
                'title': r['title_zh'], 'dir': DIRS[typ], 'anchor': r['anchor'],
                'value': r['value'],
            })
    os.makedirs(os.path.join(OUT, '_slots'), exist_ok=True)
    with open(os.path.join(OUT, 'MANIFEST.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        w = csv.DictWriter(f, fieldnames=COLS, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for s in SLOTS:
        sub = [r for r in rows if r['slot'] == s]
        with open(os.path.join(OUT, '_slots', s + '.tsv'), 'w', encoding='utf-8', newline='\n') as f:
            w = csv.DictWriter(f, fieldnames=COLS, delimiter='\t', lineterminator='\n')
            w.writeheader()
            w.writerows(sub)
        print(s, len(sub))
    print('total', len(rows))


if __name__ == '__main__':
    main()
