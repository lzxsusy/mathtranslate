# -*- coding: utf-8 -*-
"""Build KIT-003_timeline.jsonl from the transcript's section boundaries.

The transcript (source/asr.json, segment list with start/end/text) is a rough
ASR used only internally to place section boundaries; it is gitignored.
Section starts below were read off the transcript and cross-checked against
source/board_changes.json (page turns) and the five handwritten note pages
(_local/pages/p01..p05.png).

usage: python timeline.py
"""
import json
import os

import paths

# (section title in Chinese, note page, start second)
SECTIONS = [
    ('开场：从数域到几何', 1, 0),
    ('研究组通知与协调', 1, 229),
    ('F_q 与函数域 F=F_q(t)', 1, 342),
    ('从 Q 到 F_q(X)：逐行替换', 1, 531),
    ('Galois 群与平展基本群', 2, 679),
    ('表示系数：为什么取 Q_ell', 2, 965),
    ('对应与 Drinfeld/Lafforgue 定理', 2, 1079),
    ('不变量匹配：Frobenius 与 Hecke', 2, 1326),
    ('曲面纤维化与上同调来源', 2, 1489),
    ('几何对应与提问', 2, 1604),
    ('完备化、局部域与 A_F', 3, 2478),
    ('自守表示与 K_x', 4, 2674),
    ('分歧、非分歧判据与更小的 K_x', 4, 3123),
    ('温和分歧与向量丛（Weil 引理）', 5, 3271),
    ('模形式的类比与主 G-丛', 5, 3629),
]
OUT = 'KIT-003_timeline.jsonl'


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
