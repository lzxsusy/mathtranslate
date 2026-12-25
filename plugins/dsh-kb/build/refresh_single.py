# -*- coding: utf-8 -*-
"""把 out/SY08-0*.units.jsonl 等单作品文件刷新到全量构建的新 schema。

用法：python build/refresh_single.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_all as BA  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'out')
WORKS = ['SY02-09', 'SY07-05', 'SY08-01', 'SY08-02']


def main():
    terms = BA.load_terms()
    matcher = BA.TermMatcher(terms)
    works, _junk = BA.discover()
    for w in WORKS:
        meta = works.get(w)
        if not meta:
            print('missing work', w)
            continue
        units = []
        for d in meta['dirs']:
            B = BA.build_tex_work(w, meta['title'], d)
            units.extend(B.units)
        warn = []
        units = BA.finalize_units(units, meta['dirs'][0], matcher, warn)
        BA.prefix_src(units, meta['dirs'][0])
        for u in units:
            u['work_title'] = meta['title']
        path = os.path.join(OUT, w + '.units.jsonl')
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
            for u in units:
                f.write(json.dumps(u, ensure_ascii=False, separators=(',', ':')) + '\n')
        os.replace(tmp, path)
        print('%s: %d units, %d numbered, %d paged' % (
            w, len(units), sum(1 for u in units if u.get('number')),
            sum(1 for u in units if (u.get('page') or {}).get('start'))))


if __name__ == '__main__':
    main()
