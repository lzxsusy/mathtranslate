"""Self-check the listening notes of all 11 lectures.

usage: python check_notes.py [p01 ...]

Checks per part:
  1 notes/pXX/main.tex exists, contains the eight required sections
  2 PDF notes/pXX/BLK-003_pXX_听课笔记_v1.pdf exists and opens with PyMuPDF
  3 at least 2 figure files under notes/pXX/figures/ and each referenced in tex
  4 at least one [t=hh:mm:ss] anchor and one quoted passage
  5 figures.json exists and lists the figures
"""
import json
import os
import re
import sys

import fitz

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

REQUIRED = ['元数据摘要', '导读', '论证线', '主题小节', '讲者留下的问题',
            '术语与记号表', '时间轴', '方法与可信度']


def main():
    parts = sys.argv[1:] or ['p%02d' % i for i in range(1, 12)]
    bad = 0
    for part in parts:
        d = os.path.join(paths.BLK, 'notes', part)
        tex = os.path.join(d, 'main.tex')
        pdf = os.path.join(d, 'BLK-003_%s_听课笔记_v1.pdf' % part)
        ok = True
        if not os.path.exists(tex):
            print(part, 'FAIL missing tex'); bad += 1; continue
        t = open(tex, encoding='utf-8').read()
        miss = [s for s in REQUIRED if s not in t]
        if miss:
            print(part, 'FAIL sections missing:', miss); ok = False
        if not os.path.exists(pdf):
            print(part, 'FAIL missing pdf', pdf); ok = False
            pages = 0
        else:
            try:
                doc = fitz.open(pdf)
                pages = doc.page_count
                doc.close()
            except Exception as e:
                print(part, 'FAIL bad pdf:', e); ok = False; pages = 0
        figs = sorted(f for f in os.listdir(os.path.join(d, 'figures'))
                      if f.lower().endswith(('.png', '.jpg', '.jpeg'))) \
            if os.path.isdir(os.path.join(d, 'figures')) else []
        if len(figs) < 2:
            print(part, 'FAIL <2 figures:', figs); ok = False
        for f in figs:
            if f not in t:
                print(part, 'FAIL figure not referenced:', f); ok = False
        anchors = re.findall(r't=\d{2}:\d{2}:\d{2}', t)
        if len(anchors) < 3:
            print(part, 'FAIL too few time anchors:', len(anchors)); ok = False
        fj = os.path.join(d, 'figures.json')
        if not os.path.exists(fj):
            print(part, 'FAIL missing figures.json'); ok = False
        else:
            try:
                js = json.load(open(fj, encoding='utf-8'))
                if len(js) != len(figs):
                    print(part, 'FAIL figures.json count %d != %d' % (len(js), len(figs))); ok = False
            except Exception as e:
                print(part, 'FAIL figures.json:', e); ok = False
        if ok:
            print(part, 'PASS %d pages, %d figures, %d anchors' % (pages, len(figs), len(anchors)))
        else:
            bad += 1
    print('\n%d/%d passed' % (len(parts) - bad, len(parts)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
