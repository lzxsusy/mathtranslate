"""Turn the 0.5 s image-match trace into a human-reviewed slide-state table.

    python tools/build_states.py

Automated matches are candidates.  The constants below record the manual
review: (1) pages 37 and 38 render identically, so 38 is canonicalised to 37;
(2) a lone low-correlation hit on p89 at 1646.0--1647.0 is the WPS thumbnail
strip over the still-visible p21, not a real slide change; (3) desktop/WPS
switches are non-slide gaps and receive no PDF anchor.  Times come from a
0.5 s sampling grid, so boundaries carry about +/-0.5 s uncertainty.
"""
import csv
import os
import re

import pymupdf as fitz

import paths

# part -> half-open local-time intervals visible as non-slide/transition UI.
GAPS = {'p01': [(349.5, 359.5), (1584.5, 1603.0)],
        'p02': [(2512.0, 2541.5)]}
# Sole spurious prediction due to the overlapping slide-sorter strip.
SMOOTH = {('p01', 1646.0): 21, ('p01', 1646.5): 21}
AUDIO_END = {'p01': 3277.024, 'p02': 2673.684}


def frame_numbers():
    """Printed logical frame (x / 39) for each physical PDF page (1..90)."""
    d = fitz.open(paths.SLIDES_PDF)
    ans = {}
    for i, pg in enumerate(d, 1):
        m = re.search(r'(\d+)\s*/\s*39', pg.get_text())
        ans[i] = int(m.group(1)) if m else None
    return ans


def main():
    os.makedirs(paths.SOURCE, exist_ok=True)
    fr = frame_numbers()
    tr = list(csv.DictReader(open(os.path.join(paths.ANALYSIS, 'slide_trace.tsv'), encoding='utf-8'), delimiter='\t'))
    runs = []
    for part in ('p01', 'p02'):
        rs = [r for r in tr if r['part'] == part]
        for r in rs:
            t = float(r['t_sample'])
            p = SMOOTH.get((part, t), int(r['best_page']))
            if p == 38:
                p = 37
            ingap = any(a <= t < b for a, b in GAPS[part])
            key = 'GAP' if ingap else p
            c = float(r['corr_best'])
            if not runs or runs[-1]['key'] != key or runs[-1]['part'] != part:
                runs.append({'part': part, 'key': key, 'start': t, 'end': t + 0.5,
                             'corr': [c], 'n': 1})
            else:
                runs[-1]['end'] = t + 0.5
                runs[-1]['corr'].append(c)
                runs[-1]['n'] += 1
        runs[-1]['end'] = AUDIO_END[part]
    out = os.path.join(paths.SOURCE, 'slides_shown.tsv')
    with open(out, 'w', encoding='utf-8', newline='') as h:
        cols = ['display_seq', 'part', 'pdf_page', 'logical_frame', 't_start', 't_end',
                'corr_min', 'corr_max', 'samples', 'note']
        h.write('\t'.join(cols) + '\n')
        for i, r in enumerate(runs, 1):
            gap = r['key'] == 'GAP'
            note = ''
            if gap:
                if r['part'] == 'p01' and r['start'] < 1000:
                    note = '非幻灯片间隙：桌面及 WPS 退出/重开；无页锚点'
                elif r['part'] == 'p01':
                    note = '非幻灯片间隙：桌面、WPS 切换与缩略/编辑界面；无页锚点'
                else:
                    note = '低相关间隙：桌面、WPS 缩略/工具栏叠层，期间机械对页不可靠；无页锚点'
            elif r['key'] in (1, 2) and r['part'] == 'p01' and r['n'] <= 6:
                note = '桌面返回后的快速翻页'
            elif r['key'] == 37 and r['part'] == 'p02' and r['start'] == 132.0:
                note = 'PDF p38 与 p37 渲染相同；归一到 p37'
            elif r['key'] == 89 and r['part'] == 'p02':
                note = '片尾致谢前的省略号状态'
            row = [i, r['part'], '' if gap else r['key'], '' if gap else fr[r['key']],
                   '%.1f' % r['start'], '%.3f' % r['end'],
                   '' if gap else '%.3f' % min(r['corr']),
                   '' if gap else '%.3f' % max(r['corr']), r['n'], note]
            # Omit trailing empty fields instead of leaving tabs at EOL.
            h.write('\t'.join(str(x) for x in row).rstrip('\t') + '\n')
    states = [r for r in runs if r['key'] != 'GAP']
    print('wrote %s: %d rows = %d slide states + %d non-slide gaps' % (out, len(runs), len(states), len(runs) - len(states)))
    print('distinct PDF pages shown:', len(set(r['key'] for r in states)))
    print('missing PDF pages:', sorted(set(range(1, 91)) - set(r['key'] for r in states)))


if __name__ == '__main__':
    main()
