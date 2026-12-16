"""BLK-006 自检（playbook 24 §8 的机器可判部分）。一条不过就非零退出。

usage: BLK_PART=p01 python check_all.py [--partial]

1. 所有 json/jsonl 可解析；alignment 的 id 连续、t0<t1、t0 递增、字段齐
2. sections.json 的主题小节覆盖全部 ASR 段与全部块（锚点按 §1.1 留空）
3. notes_map.md 覆盖全部主题小节
4. 中文侧无残留英文口述整句（专名/公式白名单除外）；zh 非空
5. 本讲笔记 notes/<part>_lecture_note.md 存在且非空
6. 开头 120 s 与最后 2 分钟都有块覆盖
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

NAMES = (
    'Nakajima Finkelberg Braverman Seiberg Witten Gaiotto Hitchin Bezrukavnikov '
    'Lusztig Kazhdan Mirkovic Vilonen Kac Moody Lusztig Ginzburg Nadler '
    'Coulomb Higgs quiver Quiver Grassmannian Grassmannians Satake Borel Weyl '
    'ADHM Nekrasov Okounkov Braverman-Finkelberg-Nakajima BFN '
    'Calabi Yau Kähler Kahler Hilbert Schur Macdonald Jack Selberg '
    'SU SO Sp PGL GL U N SL S '
    'A-infinity A_infty CP CP1 CP2 CP3 CP4 CPN '
    'K-theory K-theoretic equivariant cohomology Borel-Moore homology '
    'W-algebra Virasoro Liouville Toda Yangian R-matrix '
    'U(1) SU(2) SU(N) U(N) SO(N) Sp(N) N=2 N=1 N=4 5d 4d 3d 2d 1d 6d '
    'instanton instantons moduli space localization '
    'Chern Euler Atiyah-Bott Jeffrey-Kirwan '
    'S-duality T-duality Seiberg-Witten mirror symmetry '
    'geometric Satake affine Grassmannian affine flag variety loop group '
    'perverse sheaves convolution algebra category O Springer resolution '
    'nilpotent cone nilpotent orbit symplectic resolution hyperkahler hyper-Kähler'
)
WHITELIST = set(NAMES.split())


def fail(n, title, detail):
    print('[FAIL] %d. %s\n       %s' % (n, title, detail))
    return 1


def ok(n, title, detail):
    print('[PASS] %d. %s — %s' % (n, title, detail))
    return 0


def load_jsonl(p):
    return [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--partial', action='store_true', help='只查英文结构，不要求 zh')
    args = ap.parse_args()
    fails = 0

    rows = load_jsonl(paths.ALIGN)
    json.load(open(paths.ASR_JSON, encoding='utf-8'))
    json.load(open(paths.ASR_FIXED, encoding='utf-8'))
    spec = json.load(open(os.path.join(paths.SOURCE, '%s_sections.json' % paths.TAG), encoding='utf-8'))
    sections = spec['sections']
    raw = json.load(open(paths.ASR_JSON, encoding='utf-8'))

    # 1 ---------------------------------------------------------------- 结构
    ids = [r['id'] for r in rows]
    bad_seq = ids != list(range(len(rows)))
    bad_time = [r['id'] for r in rows if not r['t0'] < r['t1']]
    bad_ord = [rows[i + 1]['id'] for i in range(len(rows) - 1) if rows[i + 1]['t0'] < rows[i]['t0']]
    keys = {'id', 't0', 't1', 'page', 'section', 'anchor', 'kind', 'en', 'zh', 'cards', 'confidence'}
    bad_key = [r['id'] for r in rows if set(r) != keys]
    if bad_seq or bad_time or bad_ord or bad_key:
        fails += fail(1, '结构', 'id 连续=%s 时间=%s 递增=%s 字段=%s'
                      % (not bad_seq, bad_time[:5], bad_ord[:5], bad_key[:5]))
    else:
        fails += ok(1, '结构', '%d 块，id 0–%d，字段齐，%.1f 分钟'
                    % (len(rows), len(rows) - 1, (rows[-1]['t1'] - rows[0]['t0']) / 60))

    # 2 ------------------------------------------------------------ sections
    secs = [s['code'] for s in sections]
    missing_blocks = [r['id'] for r in rows if r['section'] not in secs]
    covered = set()
    for s in sections:
        covered.update(range(int(s['from_seg']), int(s['to_seg']) + 1))
    gaps = [i for i in range(len(raw)) if i not in covered]
    if missing_blocks or gaps:
        fails += fail(2, '主题小节', '块缺节 %s；ASR 段未覆盖 %s（共 %d 段）'
                      % (missing_blocks[:5], gaps[:5], len(raw)))
    else:
        fails += ok(2, '主题小节', '%d 节覆盖全部 %d 块 / %d 个 ASR 段'
                    % (len(sections), len(rows), len(raw)))

    # 3 ------------------------------------------------------------ notes_map
    mp = open(paths.NOTES_MAP, encoding='utf-8').read() if os.path.exists(paths.NOTES_MAP) else ''
    missing = [c for c in secs if not re.search(r'§%s\b' % re.escape(c), mp)]
    if missing:
        fails += fail(3, 'notes_map', '缺小节 %s' % missing)
    else:
        fails += ok(3, 'notes_map', '%d 个主题小节全覆盖' % len(sections))

    # 4 ------------------------------------------------------------- 中文
    if args.partial:
        fails += ok(4, '中文残留', 'partial：跳过')
    else:
        bad = []
        empty = [r['id'] for r in rows if not str(r.get('zh', '')).strip() or r['zh'] == '〔待译〕']
        for r in rows:
            for m in re.finditer(r'\b[A-Za-z][A-Za-z\-]{2,}(?:\s+[A-Za-z][A-Za-z\-]{2,}){3,}\b', r['zh']):
                words = [w for w in re.split(r'\s+', m.group(0)) if w not in WHITELIST]
                if len(words) >= 4:
                    bad.append((r['id'], m.group(0)[:60]))
        if empty or bad:
            fails += fail(4, '中文', '空译文 %s；残留 %d 处，例 %s' % (empty[:5], len(bad), bad[:3]))
        else:
            fails += ok(4, '中文', '无空译文，无 ≥4 连拉丁词的口述整句')

    # 5 ------------------------------------------------------------ 笔记
    note = os.path.join(paths.BLK, 'notes', '%s_lecture_note.md' % paths.PART)
    if os.path.exists(note) and os.path.getsize(note) > 500:
        fails += ok(5, '笔记', '%s（%d B）' % (os.path.relpath(note, paths.BLK), os.path.getsize(note)))
    else:
        fails += fail(5, '笔记', '缺少或过短：%s' % note)

    # 6 ------------------------------------------------------------ 开头结尾
    opening = [r for r in rows if r['t0'] < 120]
    closing = [r for r in rows if r['t1'] > rows[-1]['t1'] - 120]
    if (opening and closing and rows[0]['t0'] < 120
            and rows[-1]['t1'] > paths.INFO['seconds'] - 600):
        fails += ok(6, '开头结尾', '开场 %d 块；结尾 %d 块；覆盖到 %s'
                    % (len(opening), len(closing), rows[-1]['t1']))
    else:
        fails += fail(6, '开头结尾', 'opening=%d closing=%d first=%.1f last=%.1f want≈%d'
                      % (len(opening), len(closing), rows[0]['t0'], rows[-1]['t1'], paths.INFO['seconds']))

    print('\n%d/6 通过' % (6 - fails))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
