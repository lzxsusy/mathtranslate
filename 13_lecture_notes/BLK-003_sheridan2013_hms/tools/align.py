"""Build alignment.jsonl from blocks.jsonl + sections.json.

usage: python align.py

sections.json lives beside the blocks:
  {"lecture_title": "...", "sections": [
     {"code": "1", "title": "…", "from_seg": 0, "to_seg": 12,
      "kind": "motivation", "confidence": "high", "cards": []}, ...]}

A block is attached to the section containing its first ASR segment.  There is
no companion lecture-notes PDF for this course, so `anchor` and `page` are null
by design (playbook 24 §1.1: 钉不上的写 anchor=null); `section` points at the
course outline in notes_map.md.  Existing `zh` is preserved when align.py is
re-run.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

ORDER = ['id', 't0', 't1', 'page', 'section', 'anchor', 'kind', 'en', 'zh',
         'cards', 'confidence']
SECTIONS = os.path.join(paths.SOURCE, '%s_sections.json' % paths.TAG)

# 关键词 → datasets/hms_lnp757 资料卡（机器可判的相关卡片命中；只增不改正文）
KEYWORD_CARDS = [
    ('fukaya', ['hms/concept/fukaya-category']),
    ('a-infinity', ['hms/concept/ainf-algebra', 'hms/concept/ainf-category']),
    ('a infinity', ['hms/concept/ainf-algebra', 'hms/concept/ainf-category']),
    ('mirror symmetry', ['hms/concept/homological-mirror-symmetry']),
    ('coherent sheaf', ['hms/concept/coherent-sheaf']),
    ('derived category', ['hms/concept/derived-category']),
    ('gromov-witten', ['hms/concept/gromov-witten-invariants-fukaya']),
    ('lagrangian', ['hms/concept/a-brane']),
    ('b-model', ['hms/concept/b-brane']),
    ('b model', ['hms/concept/b-brane']),
    ('hochschild', ['hms/concept/hochschild-cochain-complex']),
    ('maurer-cartan', ['hms/concept/maurer-cartan-element']),
    ('syz', ['hms/concept/syz-torus-fibration']),
    ('lefschetz', ['hms/concept/lefschetz-thimble']),
    ('thimble', ['hms/concept/lefschetz-thimble']),
    ('perfect complex', ['hms/concept/perfect-module']),
    ('hodge', ['hms/concept/hodge-de-rham-degeneration']),
    ('noncommutative', ['hms/concept/noncommutative-scheme']),
    ('local system', ['hms/concept/non-simply-connected-local-systems']),
    ('calabi-yau', ['hms/concept/calabi-yau-ainf-algebra']),
]


def auto_cards(text):
    low = text.lower()
    out = []
    for kw, cards in KEYWORD_CARDS:
        if kw in low:
            for c in cards:
                if c not in out:
                    out.append(c)
    return out[:4]


def load_sections(n_blocks):
    if not os.path.exists(SECTIONS):
        return {'lecture_title': '', 'sections': [
            {'code': '1', 'title': '全讲', 'from_seg': 0, 'to_seg': 10 ** 9,
             'kind': 'lecture', 'confidence': 'medium', 'cards': []}]}
    spec = json.load(open(SECTIONS, encoding='utf-8'))
    return spec


def main():
    blocks = [json.loads(l) for l in open(paths.BLOCKS, encoding='utf-8') if l.strip()]
    spec = load_sections(len(blocks))
    old = {}
    if os.path.exists(paths.ALIGN):
        for l in open(paths.ALIGN, encoding='utf-8'):
            if l.strip():
                r = json.loads(l)
                old[r['id']] = r

    rows = []
    for b in blocks:
        seg0 = b['segs'][0]
        hit = [s for s in spec['sections'] if s['from_seg'] <= seg0 <= s['to_seg']]
        if not hit:
            raise SystemExit('no section covers block %s (seg %s)' % (b['id'], seg0))
        s = hit[0]
        prev = old.get(b['id'], {})
        rows.append({
            'id': b['id'], 't0': b['t0'], 't1': b['t1'],
            'page': None, 'section': s['code'], 'anchor': s.get('anchor'),
            'kind': s.get('kind', 'lecture'), 'en': b['en'],
            'zh': prev.get('zh', ''),
            'cards': sorted(set(s.get('cards', [])) | set(auto_cards(b['en']))),
            'confidence': s.get('confidence', 'medium'),
        })
    with open(paths.ALIGN, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps({k: r[k] for k in ORDER}, ensure_ascii=False) + '\n')
    print('%d blocks -> %s (%d sections)' % (len(rows), paths.ALIGN, len(spec['sections'])))


if __name__ == '__main__':
    main()
