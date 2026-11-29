"""Build alignment.jsonl: attach notes anchor / page / kind / cards to every block.

usage: python align.py [--blocks blocks.jsonl] [--out alignment.jsonl]

The mapping below is a hand-made judgement call: it was read off the lecture
against 源码/sections/s05*.tex (§5.1 Whittaker 系数, §5.2 范畴化的几何 Langlands
等价) plus a short recall of §4.3 (thm:gl-general).  Blocks that carry no
statement of the notes at all (audience questions, transitions, closing thanks)
get anchor=null and kind=aside.

`page` follows the BRIEF table (讲5 §5.1 p16-17, §5.2 p17-18; 讲4 ends p16),
which is one above the `\\srcpage` markers printed in the tex (§5.1 = p15,
§5.2 = p17); see README「页码口径」.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

W = 'raskin_glc/'
WHIT = W + 'concept/whittaker-coefficient'
COEFF = W + 'concept/coefficient-functor'
EIGEN = W + 'concept/hecke-eigensheaf'
FOUR = W + 'concept/fourier-deligne-transform'
CATGL = W + 'concept/categorical-geometric-langlands'
CUSP = W + 'concept/cuspidal-sheaf'
PGL2 = W + 'concept/pgl2-geometric-langlands'
RANK = W + 'remark/generic-rank-convention'
VILON = W + 'correction/vilonon-spelling'

# block id -> (section, anchor, kind, page, cards, confidence)
SPEC = {
    0:  ('5.1', 'sec:5.1', 'motivation', 16, [WHIT], 'high'),
    1:  ('5.1', 'def:whittaker0', 'definition', 16, [WHIT, COEFF], 'high'),
    2:  ('5.1', 'def:whittaker0', 'definition', 16, [WHIT, COEFF], 'high'),
    3:  ('5.1', 'def:whittaker0', 'definition', 16, [WHIT], 'high'),
    4:  ('5.1', 'def:whittaker0', 'definition', 16, [WHIT, COEFF], 'high'),
    5:  ('5.1', 'ex:pgl2-whittaker', 'example', 16, [WHIT], 'high'),
    6:  ('5.1', 'ex:gm-whittaker', 'example', 16, [WHIT], 'high'),
    7:  ('5.1', None, 'aside', 16, [], 'high'),
    8:  ('5.1', 'thm:casselman-shalika', 'theorem', 16, [WHIT], 'high'),
    9:  ('5.1', 'thm:casselman-shalika', 'theorem', 16, [WHIT], 'high'),
    10: ('5.1', 'thm:casselman-shalika', 'theorem', 16, [WHIT], 'high'),
    11: ('5.1', 'thm:casselman-shalika', 'remark', 16, [WHIT], 'medium'),
    12: ('5.1', 'thm:casselman-shalika', 'remark', 16, [WHIT], 'medium'),
    13: ('5.1', 'thm:casselman-shalika', 'remark', 16, [WHIT], 'medium'),
    14: ('5.1', 'def:normalized', 'definition', 17, [EIGEN, WHIT], 'high'),
    15: ('5.1', 'def:normalized', 'definition', 17, [EIGEN, WHIT], 'high'),
    16: ('5.1', 'def:normalized', 'definition', 17, [EIGEN], 'high'),
    17: ('5.1', 'rem:q-expansion', 'remark', 17, [WHIT], 'high'),
    18: ('5.1', 'rem:q-expansion', 'remark', 17, [WHIT], 'medium'),
    19: ('5.1', 'rem:q-expansion', 'remark', 17, [WHIT], 'medium'),
    20: ('5.1', 'eq:5.1', 'construction', 17, [FOUR], 'high'),
    21: ('5.1', 'eq:5.1', 'construction', 17, [FOUR], 'high'),
    22: ('5.1', 'eq:5.1', 'construction', 17, [FOUR], 'high'),
    23: ('5.1', 'eq:5.1', 'construction', 17, [FOUR], 'high'),
    24: ('5.1', 'eq:5.1', 'construction', 17, [FOUR], 'high'),
    25: ('5.1', 'eq:5.1', 'construction', 17, [FOUR], 'high'),
    26: ('5.1', 'eq:5.1', 'construction', 17, [FOUR], 'medium'),
    27: ('5.1', 'eq:5.1', 'construction', 17, [FOUR], 'medium'),
    28: ('5.1', 'eq:5.1', 'construction', 17, [FOUR], 'medium'),
    29: ('5.1', 'eq:5.1', 'construction', 17, [FOUR], 'medium'),
    30: ('5.1', 'eq:5.1', 'construction', 17, [FOUR], 'medium'),
    31: ('5.1', 'thm:coeff-ff', 'theorem', 17, [WHIT, VILON], 'high'),
    32: ('5.1', 'thm:coeff-ff', 'remark', 17, [WHIT, VILON], 'high'),
    33: ('5.1', 'thm:coeff-ff', 'remark', 17, [WHIT], 'high'),
    34: ('5.1', 'thm:coeff-ff', 'remark', 17, [WHIT], 'medium'),
    35: ('5.1', 'thm:coeff-ff', 'remark', 17, [WHIT], 'low'),
    36: ('5.1', None, 'aside', 17, [], 'low'),
    37: ('5.2', 'sec:5.2', 'motivation', 17, [CATGL], 'high'),
    38: ('5.2', 'sec:5.2', 'construction', 17, [CATGL], 'high'),
    39: ('5.2', 'ex:ev-loc', 'exercise', 17, [CATGL], 'high'),
    40: ('5.2', 'ex:ev-loc', 'exercise', 17, [CATGL], 'high'),
    41: ('5.2', 'ex:ev-loc', 'exercise', 17, [CATGL], 'high'),
    42: ('5.2', 'thm:loc-adjoint', 'theorem', 17, [CATGL], 'high'),
    43: ('5.2', None, 'aside', 17, [], 'medium'),
    44: ('5.2', None, 'aside', 17, [], 'low'),
    45: ('5.2', None, 'aside', 17, [], 'low'),
    46: ('5.2', None, 'aside', 17, [], 'low'),
    47: ('5.2', None, 'aside', 17, [], 'low'),
    48: ('5.2', 'cor:coeff-factors', 'corollary', 18, [CATGL], 'high'),
    49: ('5.2', 'thm:action-factors', 'theorem', 18, [CATGL], 'high'),
    50: ('5.2', 'thm:categorical-1', 'remark', 18, [CATGL], 'medium'),
    51: ('5.2', 'thm:categorical-1', 'remark', 18, [CATGL], 'high'),
    52: ('5.2', 'thm:categorical-1', 'remark', 18, [CATGL], 'high'),
    53: ('5.2', 'cor:coeff-ff-cusp', 'corollary', 18, [CATGL, CUSP], 'high'),
    54: ('5.2', 'thm:categorical-1', 'theorem', 18, [CATGL, CUSP], 'high'),
    55: ('5.2', None, 'aside', 18, [], 'low'),
    56: ('5.2', None, 'aside', 18, [], 'low'),
    57: ('4.3', 'thm:gl-general', 'remark', 16, [PGL2], 'medium'),
    58: ('4.3', 'thm:gl-general', 'remark', 16, [PGL2], 'medium'),
    59: ('5.2', 'rem:cohnilp', 'remark', 18, [CATGL], 'high'),
    60: ('5.2', 'rem:cohnilp', 'remark', 18, [CATGL], 'high'),
    61: ('5.2', 'rem:cohnilp', 'definition', 18, [CATGL], 'high'),
    62: ('5.2', 'rem:cohnilp', 'remark', 18, [CATGL], 'medium'),
    63: ('5.2', 'rem:cohnilp', 'remark', 18, [CATGL], 'medium'),
    64: ('5.2', 'rem:cohnilp', 'remark', 18, [CATGL], 'high'),
    65: ('5.2', 'rem:cohnilp', 'definition', 18, [CATGL], 'high'),
    66: ('5.2', 'rem:cohnilp', 'definition', 18, [CATGL], 'high'),
    67: ('5.2', 'rem:cohnilp', 'remark', 18, [CATGL], 'high'),
    68: ('5.2', 'rem:cohnilp', 'definition', 18, [CATGL], 'high'),
    69: ('5.2', None, 'aside', 18, [], 'low'),
    70: ('5.2', None, 'aside', 18, [], 'low'),
    71: ('5.2', 'thm:LG', 'theorem', 18, [CATGL], 'high'),
    72: ('5.2', 'thm:LG', 'theorem', 18, [CATGL], 'high'),
    73: ('5.2', 'thm:LG', 'theorem', 18, [CATGL], 'medium'),
    74: ('5.2', 'thm:LG', 'remark', 18, [CATGL], 'medium'),
    75: ('5.2', 'thm:LG', 'construction', 18, [CATGL], 'high'),
    76: ('5.2', 'thm:categorical-ultimate', 'theorem', 18, [CATGL], 'high'),
    77: ('5.2', 'rem:proof', 'remark', 18, [CATGL], 'high'),
    78: ('5.2', 'rem:proof', 'remark', 18, [CATGL], 'high'),
    79: ('5.2', 'rem:proof', 'remark', 18, [CATGL], 'medium'),
    80: ('5.2', 'rem:proof', 'remark', 18, [CATGL], 'medium'),
    81: ('5.2', 'rem:concrete', 'remark', 18, [PGL2], 'high'),
    82: ('5.2', 'rem:concrete', 'remark', 18, [PGL2, EIGEN], 'high'),
    83: ('5.2', 'rem:concrete', 'remark', 18, [PGL2, EIGEN], 'high'),
    84: ('5.2', 'rem:concrete', 'remark', 18, [PGL2], 'high'),
    85: ('5.2', 'rem:concrete', 'remark', 18, [CATGL], 'medium'),
    86: ('5.2', 'rem:concrete', 'remark', 18, [RANK], 'high'),
    87: ('5.2', 'rem:concrete', 'remark', 18, [RANK], 'high'),
}

ORDER = ['id', 't0', 't1', 'page', 'section', 'anchor', 'kind', 'en', 'zh',
         'cards', 'confidence']

# The closing thanks are the last thing he says and carry no mathematics, but
# BRIEF 6-6 wants the end of the lecture accounted for, so we cut them off the
# final block into an aside of their own (same for the audience Q&A already
# marked aside inside SPEC).  TAIL_ASIDE is the phrase that opens the thanks.
TAIL_ASIDE = 'Thanks so much'


def tail_split(rows, blocks, root, old):
    """Cut the closing thanks off the final block into an aside row."""
    if not rows or len(blocks) < 1:
        return rows, 0
    segs = [r for r in json.load(open(os.path.join(paths.SOURCE, 'BLK-001_asr_fixed.json'),
                                     encoding='utf-8')) if r['text'].strip()]
    i0, i1 = blocks[-1]['segs']
    k = next((j for j in range(i0, i1 + 1) if TAIL_ASIDE in segs[j]['text']), None)
    if k is None:
        return rows, 0
    head, tail = rows[-1], dict(rows[-1])
    if k > i0:
        head['en'] = ' '.join(s['text'].strip() for s in segs[i0:k])
        head['t1'] = round(segs[k - 1]['end'], 2)
        tail.update({'t0': round(segs[k]['start'], 2), 't1': round(segs[i1]['end'], 2),
                     'en': ' '.join(s['text'].strip() for s in segs[k:i1 + 1])})
    else:
        # the thanks sit inside the very last ASR segment: cut it by character
        # count, so the boundary time is approximate (confidence medium)
        t = segs[k]['text'].strip()
        cut = t.index(TAIL_ASIDE)
        frac = cut / float(len(t))
        boundary = round(segs[k]['start'] + frac * (segs[k]['end'] - segs[k]['start']), 2)
        head['en'] = t[:cut].strip()
        head['t1'] = boundary
        tail.update({'t0': boundary, 't1': round(segs[k]['end'], 2),
                     'en': t[cut:].strip(), 'confidence': 'medium'})
    # the head keeps the translation already stored for that id; the new
    # aside takes the translation stored for the id it will get
    tail['zh'] = old.get(len(rows), '')
    tail.update({'anchor': None, 'kind': 'aside', 'cards': []})
    out = rows[:-1] + [head, tail]
    for i, r in enumerate(out):
        r['id'] = i
    return out, 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--blocks', default=paths.BLOCKS)
    ap.add_argument('--out', default=paths.ALIGN)
    args = ap.parse_args()

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    bp = args.blocks if os.path.isabs(args.blocks) else os.path.join(root, args.blocks)
    op = args.out if os.path.isabs(args.out) else os.path.join(root, args.out)
    blocks = [json.loads(l) for l in open(bp, encoding='utf-8') if l.strip()]

    missing = [b['id'] for b in blocks if b['id'] not in SPEC]
    if missing:
        raise SystemExit('unmapped blocks: %s' % missing)

    # keep translations that already exist, so re-running does not wipe them
    old = {}
    if os.path.exists(op):
        for l in open(op, encoding='utf-8'):
            if l.strip():
                r = json.loads(l)
                old[r['id']] = r.get('zh', '')

    rows = []
    for b in blocks:
        sec, anchor, kind, page, cards, conf = SPEC[b['id']]
        rows.append({'id': b['id'], 't0': b['t0'], 't1': b['t1'], 'page': page,
                     'section': sec, 'anchor': anchor, 'kind': kind, 'en': b['en'],
                     'zh': old.get(b['id'], ''), 'cards': cards, 'confidence': conf})

    rows, split = tail_split(rows, blocks, root, old)
    with open(op, 'w', encoding='utf-8') as f:
        for row in rows:
            f.write(json.dumps({k: row[k] for k in ORDER}, ensure_ascii=False) + '\n')

    n_aside = sum(1 for r in rows if r['anchor'] is None)
    print('%d blocks -> %s; %d anchored, %d aside (anchor=null); %d cards hit%s'
          % (len(rows), os.path.basename(op), len(rows) - n_aside, n_aside,
             len({c for v in SPEC.values() for c in v[4]}),
             '；末尾致谢已切出为 aside' if split else ''))


if __name__ == '__main__':
    main()
