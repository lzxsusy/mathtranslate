# -*- coding: utf-8 -*-
"""Build KIT-028_timeline.jsonl for Moore's 2008 KITP talk.

usage: python timeline.py

Reads source/asr.json (faster-whisper segments start/end/text) and writes
source/KIT-028_timeline.jsonl.  The boundaries below are editorial: each is
the approximate start of a new topic in the talk, located from the large-v3
transcript (for example 163 s = "let me review what wall crossing is ...").
Times are rounded to whole seconds; anchors are good to about +-10 s because
the ASR is a rough transcript of handwritten-slide narration, not a caption
track.  The last section is closed at the audio duration (3680 s).

Output rows keep the same schema as the other KIT-* skeletons:
    section, start_sec, end_sec, time, n_segments
where n_segments counts ASR segments whose start falls in [start_sec, end_sec].
"""
import json
import os

import paths

DURATION = 3680

# (start_sec, section title matching notes/main.tex)
SECTIONS = [
    (0, '开场、大纲与引言'),
    (163, '回顾：N=2,D=4 墙穿越'),
    (632, 'Kontsevich–Soibelman 公式'),
    (1148, '圆紧化与 Seiberg–Witten 解'),
    (1630, '圆紧化、超凯勒度规与半平坦度规'),
    (1905, 'Twistor 空间途径'),
    (2178, '单粒子修正与黎曼–希尔伯特问题'),
    (2815, '多粒子贡献与积分方程'),
    (3110, 'KS 公式的物理证明'),
    (3359, '要点总结'),
    (3400, '结论与待办'),
]


def hms(t):
    h, r = divmod(int(t), 3600)
    m, s = divmod(r, 60)
    return '%02d:%02d:%02d' % (h, m, s)


def main():
    asr_path = os.path.join(paths.SOURCE, 'asr.json')
    segs = json.load(open(asr_path, encoding='utf-8'))
    segs.sort(key=lambda r: r['start'])
    out = os.path.join(paths.SOURCE, 'KIT-028_timeline.jsonl')
    bounds = [s[0] for s in SECTIONS] + [DURATION + 1]
    rows = []
    for i, (start, title) in enumerate(SECTIONS):
        stop = bounds[i + 1]
        n = sum(1 for s in segs if start <= s['start'] < stop)
        rows.append({'section': title, 'start_sec': start,
                     'end_sec': stop - 1, 'time': hms(start),
                     'n_segments': n})
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print('timeline ->', out)
    print('  %d sections, %d ASR segments covered of %d'
          % (len(rows), sum(r['n_segments'] for r in rows), len(segs)))
    for r in rows:
        print('  %s  %4d-%4d  %3d segs  %s'
              % (r['time'], r['start_sec'], r['end_sec'], r['n_segments'], r['section']))


if __name__ == '__main__':
    main()
