# -*- coding: utf-8 -*-
"""Build KIT-<NNN>_timeline.jsonl and locate [t=] anchors from the transcript.

The transcript is a rough ASR (internal only).  Sections are found by keyword
windows: the first segment mentioning the topic after the previous section start
becomes the section's t0.  This is good to +-10 s, which is what the notes quote.

usage: python timeline.py

Reads source/asr.json (segments with start/end/text), writes
source/KIT-001_timeline.jsonl and prints the anchors to paste into main.tex.
"""
import json
import os

import paths

# (section title in Chinese, page, list of keyword alternatives)
SECTIONS = [
    ('开场：三栏表', 1, ['three parallel tracks']),
    ('局部化：素理想与两种特征', 2, ['field of characteristic', 'positive characteristic']),
    ('伽罗瓦表示与上同调', 3, ['galois group of these number fields', 'etale cohomology']),
    ('类比：伽罗瓦群与基本群', 4, ['fundamental group of a curve']),
    ('朗兰兹对应与 Frobenius', 5, ['galois representations, i', 'frobenius']),
]


def hms(t):
    h, r = divmod(int(t), 3600)
    m, s = divmod(r, 60)
    return '%02d:%02d:%02d' % (h, m, s)


def main():
    asr_path = os.path.join(paths.SOURCE, 'asr.json')
    segs = json.load(open(asr_path, encoding='utf-8'))
    segs.sort(key=lambda r: r['start'])
    joined = [(s['start'], s['end'], s['text'].lower()) for s in segs]

    hits = []
    floor = 0.0
    for title, page, keys in SECTIONS:
        t = None
        for start, end, text in joined:
            if start < floor:
                continue
            if any(k.lower() in text for k in keys):
                t = start
                break
        if t:
            floor = t + 1
        hits.append((title, page, t))

    rows = []
    for i, (title, page, t) in enumerate(hits):
        t0 = 0.0 if t is None else max(0.0, t - 3)
        t1 = (hits[i + 1][2] - 3) if i + 1 < len(hits) and hits[i + 1][2] else \
            (segs[-1]['end'] if segs else 0.0)
        rows.append({'idx': i, 't_start': round(t0, 1), 't_end': round(max(t1, t0), 1),
                     't_start_str': hms(t0), 't_end_str': hms(t1),
                     'title_zh': title, 'page': page})
    out = os.path.join(paths.SOURCE, 'KIT-001_timeline.jsonl')
    with open(out, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')

    print('timeline ->', out)
    for r in rows:
        print('  %s  %s-%s  p%d  %s'
              % ('?' if r['t_start'] is None else '', r['t_start_str'], r['t_end_str'],
                 r['page'], r['title_zh']))
    print('\nanchors:')
    for r in rows:
        print('  %-24s p%-2d t=%s' % (r['title_zh'], r['page'], r['t_start_str']))


if __name__ == '__main__':
    main()
