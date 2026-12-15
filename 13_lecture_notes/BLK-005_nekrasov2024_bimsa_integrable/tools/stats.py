"""Print per-lecture statistics for BLK-005 (used to fill README tables).

usage: python tools/stats.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402


def ts(t):
    t = int(round(t))
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def part_stats(part):
    tag = 'BLK-005_%s' % part
    src = os.path.join(paths.BLK, 'source', part)
    info = paths.META[part]
    out = {'part': part, 'lecture': info['lecture'], 'duration': info['duration']}
    asr = json.load(open(os.path.join(src, '%s_asr.jsonl' % tag), encoding='utf-8'))
    out['asr_segs'] = len(asr)
    fixp = os.path.join(src, '%s_fixes.tsv' % tag)
    nfix = 0
    if os.path.exists(fixp):
        nfix = sum(1 for l in open(fixp, encoding='utf-8') if l.strip() and not l.startswith('#'))
    out['fixes'] = nfix
    al = [json.loads(l) for l in open(os.path.join(src, '%s_alignment.jsonl' % tag), encoding='utf-8') if l.strip()]
    out['blocks'] = len(al)
    out['mean_block_s'] = round(sum(r['t1'] - r['t0'] for r in al) / max(1, len(al)), 1)
    out['en_words'] = sum(len(r['en'].split()) for r in al)
    out['zh_chars'] = sum(len(r['zh']) for r in al)
    out['t_first'] = ts(al[0]['t0'])
    out['t_last'] = ts(al[-1]['t1'])
    spec = json.load(open(os.path.join(src, '%s_sections.json' % tag), encoding='utf-8'))
    out['sections'] = len(spec['sections'])
    from collections import Counter
    out['kinds'] = dict(Counter(s.get('kind', 'lecture') for s in spec['sections']))
    out['conf'] = dict(Counter(s.get('confidence', 'medium') for s in spec['sections']))
    out['section_titles'] = [s['title'] for s in spec['sections']]
    notep = os.path.join(paths.BLK, 'notes', '%s_lecture_note.md' % part)
    if os.path.exists(notep):
        txt = open(notep, encoding='utf-8').read()
        out['note_han'] = len(re.findall(r'[\u4e00-\u9fff]', txt))
        out['note_chars'] = len(txt)
    return out


def main():
    res = []
    for p in sorted(paths.META):
        try:
            res.append(part_stats(p))
        except Exception as e:
            print(p, 'INCOMPLETE', e)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    tot_s = sum(paths.META[p]['seconds'] for p in paths.META)
    print('total seconds', tot_s, ts(tot_s))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    main()
