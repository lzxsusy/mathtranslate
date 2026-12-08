# -*- coding: utf-8 -*-
"""Build KIT-002_timeline.jsonl from the transcript's section boundaries.

The transcript (source/asr.json, segment list with start/end/text) is a rough
ASR used only internally to place section boundaries; it is gitignored.
Section starts below were read off the transcript and cross-checked against
source/board_changes.json (page turns) and the four handwritten note pages
(_local/pages/p01..p04.png).

usage: python timeline.py
"""
import json
import os

import paths

# (section title in Chinese, note page, start second)
SECTIONS = [
    ('开场：四条轨道与两类数据', 1, 0),
    ('对应的陈述：两组数据的并列', 1, 88),
    ('motivic 表示与平展上同调', 1, 222),
    ('椭圆曲线与 Frobenius 特征值', 2, 526),
    ('阿代尔环与受限乘积', 2, 830),
    ('自守表示：L^2 里的不可约成分', 3, 1317),
    ('紧子群 K、Gamma_0(N) 与模形式', 3, 1551),
    ('小结：从椭圆曲线到模形式', 3, 2210),
    ('讨论：不变量、导子与唯一性', 3, 2591),
    ('Hecke 特征值与 q-展开', 4, 2818),
    ('a_p = p+1-#E(F_p) 与 Taniyama-Shimura-Weil', 4, 3044),
    ('Hasse 界与 Frobenius 角', 4, 3483),
    ('B-膜与 A-膜；提问', 4, 3597),
]
OUT = 'KIT-002_timeline.jsonl'


def hms(t):
    h, r = divmod(int(t), 3600)
    m, s = divmod(r, 60)
    return '%02d:%02d:%02d' % (h, m, s)


def main():
    asr_path = os.path.join(paths.SOURCE, 'asr.json')
    segs = json.load(open(asr_path, encoding='utf-8'))
    end = max(s['end'] for s in segs)

    rows = []
    for i, (title, page, t) in enumerate(SECTIONS):
        t0 = float(t)
        t1 = float(SECTIONS[i + 1][2]) if i + 1 < len(SECTIONS) else end
        rows.append({'idx': i, 't_start': round(t0, 1), 't_end': round(t1, 1),
                     't_start_str': hms(t0), 't_end_str': hms(t1),
                     'title_zh': title, 'page': page})

    out = os.path.join(paths.SOURCE, OUT)
    with open(out, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print('timeline ->', out, '| total', hms(end))
    for r in rows:
        print('  %s-%s  p%d  %s'
              % (r['t_start_str'], r['t_end_str'], r['page'], r['title_zh']))


if __name__ == '__main__':
    main()
