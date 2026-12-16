"""Build the series-level ML export and stats from the 4 part alignments.

usage: python build_series.py

Writes:
  source/BLK-007_all_en_zh.jsonl   one JSON object per aligned block (11 parts)
  source/BLK-007_stats.json        per-part and total counts
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass


def main():
    parts = ['p%02d' % i for i in range(1, 5)]
    out_path = os.path.join(paths.BLK, 'source', 'BLK-007_all_en_zh.jsonl')
    stats = {'id': 'BLK-007', 'source': 'Isaac Newton Institute 2022 (David Ben-Zvi, The Langlands Program as Electric-Magnetic Duality, I-IV)',
             'parts': {}, 'total': {'blocks': 0, 'asr_segments': 0, 'en_chars': 0,
                                    'zh_chars': 0, 'sections': 0, 'cards': 0, 'seconds': 0}}
    rows_out = []
    for part in parts:
        src = os.path.join(paths.BLK, 'source', part, 'BLK-007_%s_alignment.jsonl' % part)
        if not os.path.exists(src):
            print('MISSING', src)
            return 1
        rows = [json.loads(l) for l in open(src, encoding='utf-8') if l.strip()]
        sec_path = os.path.join(paths.BLK, 'source', part, 'BLK-007_%s_sections.json' % part)
        spec = json.load(open(sec_path, encoding='utf-8'))
        titles = {s['code']: s['title'] for s in spec['sections']}
        raw = json.load(open(os.path.join(paths.BLK, 'source', part,
                                          'BLK-007_%s_asr.jsonl' % part), encoding='utf-8'))
        info = paths.META[part]
        cards = set()
        for r in rows:
            cards.update(r.get('cards', []))
            rows_out.append({
                'id': '%s_%s_%04d' % ('BLK-007', part, r['id']),
                'lecture': part, 'lecture_no': int(part[1:]),
                'lecture_title': spec.get('lecture_title', ''),
                'section': r['section'],
                'section_title': titles.get(r['section'], ''),
                'kind': r['kind'], 'confidence': r['confidence'],
                't0': r['t0'], 't1': r['t1'],
                'page': r['page'], 'anchor': r['anchor'],
                'en': r['en'], 'zh': r['zh'], 'cards': r['cards'],
            })
        st = {'lecture': info['lecture'], 'duration': info['duration'], 'seconds': info['seconds'],
              'blocks': len(rows), 'asr_segments': len(raw),
              'en_chars': sum(len(r['en']) for r in rows),
              'zh_chars': sum(len(r['zh']) for r in rows),
              'sections': len(spec['sections']), 'cards': len(cards),
              'cards_list': sorted(cards)}
        stats['parts'][part] = st
        for k in ('blocks', 'asr_segments', 'en_chars', 'zh_chars', 'sections', 'seconds'):
            stats['total'][k] += st[k]
        stats['total']['cards'] = len({c for r in rows for c in r.get('cards', [])})
    with open(out_path, 'w', encoding='utf-8') as f:
        for r in rows_out:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    # total cards = union across parts
    all_cards = set()
    for part in parts:
        all_cards.update(stats['parts'][part]['cards_list'])
    stats['total']['cards'] = len(all_cards)
    stats['total']['cards_union'] = sorted(all_cards)
    with open(os.path.join(paths.BLK, 'source', 'BLK-007_stats.json'), 'w', encoding='utf-8') as f:
        json.dump(stats, f, ensure_ascii=False, indent=1)
    print('wrote %d block rows -> %s' % (len(rows_out), out_path))
    print(json.dumps(stats['total'], ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
