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
PERV = W + 'correction/perverse-lisse-swap'
HOLO = W + 'correction/holonomic-vs-holomorphic'
REPG = W + 'correction/rep-g-vs-rep-gdual'
SAT = W + 'concept/geometric-satake'

# seg-range -> (section, anchor, kind, page, cards, confidence)
#
# 讲的是 Hadamard 2026 第 1 讲（导论：三种层论、三个版本、IndCoh_Nilp、Hecke 对称性），
# 与 SY02-47 的 §1.1（层论）、§4.1（Hecke 函子）、§4.2（Hecke 性质）、§4.3（几何
# Langlands 对应）、§5.2（范畴化等价）对得上；§1.2/§1.3/§2.x/§3.x 本讲没有讲。
# 讲义里没有对应陈述的段落（观众提问、镜子对称类比、场论闲谈）一律 anchor=None。
#
# page 口径：tex 里 \srcpage 的页码 +1（与 BLK-001 同一口径，见 README「页码口径」）。
SPEC_RANGES = [
    (0, 4, '1.1', 'sec:1.1', 'motivation', 3, [], 'high'),
    (5, 6, '1.1', 'ex:dr', 'example', 3, [], 'high'),
    (7, 8, '1.1', 'ex:betti', 'example', 3, [], 'high'),
    (9, 9, '1.1', 'ex:etale', 'example', 3, [], 'high'),
    (10, 12, '1.1', 'sec:1.1', 'definition', 3, [], 'medium'),
    (13, 13, '1.1', None, 'aside', 3, [], 'high'),
    (14, 19, '1.1', None, 'motivation', 4, [], 'medium'),
    (20, 23, '1.1', None, 'motivation', 4, [], 'medium'),
    (24, 30, '5.2', 'thm:LG', 'theorem', 18, [CATGL], 'high'),
    (31, 39, '1.1', None, 'aside', 3, [PERV], 'medium'),
    (40, 43, '1.1', None, 'aside', 3, [PERV, HOLO], 'medium'),
    (44, 46, '1.1', 'rem:rh', 'remark', 3, [HOLO], 'high'),
    (47, 52, '1.1', None, 'aside', 3, [], 'medium'),
    (53, 55, '1.1', None, 'aside', 3, [], 'low'),
    (56, 57, '1.1', None, 'aside', 3, [], 'low'),
    (58, 58, '5.2', 'thm:LG', 'remark', 18, [CATGL], 'medium'),
    (59, 63, '1.1', None, 'aside', 3, [PERV], 'medium'),
    (64, 75, '1.1', None, 'aside', 3, [REPG], 'medium'),
    (76, 80, '1.1', None, 'aside', 3, [], 'medium'),
    (81, 85, '5.2', 'thm:LG', 'theorem', 18, [CATGL], 'high'),
    (86, 92, '1.1', None, 'aside', 3, [], 'medium'),
    (93, 110, '5.2', 'rem:cohnilp', 'definition', 18, [CATGL], 'high'),
    (111, 125, '5.2', 'rem:cohnilp', 'construction', 18, [CATGL], 'high'),
    (126, 126, '5.2', None, 'aside', 18, [], 'low'),
    (127, 128, '5.2', 'thm:LG', 'remark', 18, [CATGL], 'high'),
    (129, 133, '4.3', 'thm:gl-general', 'remark', 15, [EIGEN], 'high'),
    (134, 136, '5.2', None, 'aside', 18, [], 'medium'),
    (137, 140, '4.1', 'def:hecke-functor', 'motivation', 12, [], 'high'),
    (141, 151, '4.1', 'def:hecke-functor', 'example', 12, [REPG], 'high'),
    (152, 156, '4.1', 'def:hecke-functor', 'definition', 12, [], 'high'),
    (157, 159, '4.1', 'thm:satake', 'theorem', 12, [SAT], 'high'),
    (160, 163, '4.1', 'def:hecke-functor', 'construction', 12, [SAT], 'high'),
    (164, 168, '4.1', None, 'aside', 12, [], 'medium'),
    (169, 173, '4.1', 'ex:hecke-compose', 'construction', 13, [], 'high'),
    (174, 179, '4.1', 'ex:hecke-compose', 'example', 13, [], 'high'),
    (180, 193, '4.2', 'ques:ran', 'construction', 15, [REPG], 'high'),
    (194, 201, '4.2', 'ques:ran', 'definition', 15, [REPG], 'high'),
    (202, 205, '4.2', None, 'aside', 15, [], 'medium'),
]


def build_spec(blocks, ranges):
    """seg-range table -> {block id: (section, anchor, kind, page, cards, conf)}."""
    spec = {}
    for b in blocks:
        s0 = b['segs'][0]
        hit = [r for r in ranges if r[0] <= s0 <= r[1]]
        if not hit:
            raise SystemExit('no SPEC range for block %s (seg %s)' % (b['id'], s0))
        spec[b['id']] = hit[0][2:]
    return spec


def load_ranges(path):
    """Import a SPEC_RANGES table from another python file."""
    import importlib.util
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    p = path if os.path.isabs(path) else os.path.join(root, path)
    spec = importlib.util.spec_from_file_location('blk_spec', p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.SPEC_RANGES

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
    segs = [r for r in json.load(open(paths.ASR_FIXED, encoding='utf-8'))
            if r['text'].strip()]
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
    ap.add_argument('--spec', default=None,
                    help='python file with a SPEC_RANGES table; default: the p1 table in this file')
    ap.add_argument('--until', type=float, default=None,
                    help='partial run: keep only blocks starting before this second')
    args = ap.parse_args()

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    bp = args.blocks if os.path.isabs(args.blocks) else os.path.join(root, args.blocks)
    op = args.out if os.path.isabs(args.out) else os.path.join(root, args.out)
    blocks = [json.loads(l) for l in open(bp, encoding='utf-8') if l.strip()]

    ranges = load_ranges(args.spec) if args.spec else SPEC_RANGES
    if args.until is not None:
        blocks = [b for b in blocks if b['t0'] < args.until]
        for i, b in enumerate(blocks):
            b['id'] = i
    spec = build_spec(blocks, ranges)

    # keep translations that already exist, so re-running does not wipe them
    old = {}
    if os.path.exists(op):
        for l in open(op, encoding='utf-8'):
            if l.strip():
                r = json.loads(l)
                old[r['id']] = r.get('zh', '')

    rows = []
    for b in blocks:
        sec, anchor, kind, page, cards, conf = spec[b['id']]
        rows.append({'id': b['id'], 't0': b['t0'], 't1': b['t1'], 'page': page,
                     'section': sec, 'anchor': anchor, 'kind': kind, 'en': b['en'],
                     'zh': old.get(b['id'], ''), 'cards': cards, 'confidence': conf})

    # a partial run stops mid-lecture: the closing thanks are not in these rows
    rows, split = (rows, 0) if args.until else tail_split(rows, blocks, root, old)
    with open(op, 'w', encoding='utf-8') as f:
        for row in rows:
            f.write(json.dumps({k: row[k] for k in ORDER}, ensure_ascii=False) + '\n')

    n_aside = sum(1 for r in rows if r['anchor'] is None)
    print('%d blocks -> %s; %d anchored, %d aside (anchor=null); %d cards hit%s'
          % (len(rows), os.path.basename(op), len(rows) - n_aside, n_aside,
             len({c for v in spec.values() for c in v[4]}),
             '；末尾致谢已切出为 aside' if split else
             ('；partial（前 %.0f s）' % args.until if args.until else '')))


if __name__ == '__main__':
    main()
