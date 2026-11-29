"""Render the reader-facing deliverables from alignment.jsonl.

usage: python build_deliverables.py [--align alignment.jsonl]

Writes transcript_en.md, transcript_en_zh.md and cards_hits.jsonl, and checks
every card path against datasets/raskin_glc/index.jsonl (a card that is not in
the dataset index is a build failure, not a warning).
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

DATASET = paths.DATASET

SEC_TITLE = {
    '5.1': '§5.1 Whittaker 系数',
    '5.2': '§5.2 范畴化的几何 Langlands 等价',
    '4.3': '§4.3 几何 Langlands 对应（本讲中以回顾形式出现）',
}
KIND_ZH = {'theorem': '定理', 'definition': '定义', 'example': '例', 'remark': '注',
           'construction': '构造', 'corollary': '推论', 'exercise': '练习',
           'motivation': '引子', 'aside': '题外'}


def ts(t):
    t = int(round(t))
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def head(row):
    bits = ['p%d' % row['page'], '§%s' % row['section']]
    if row['anchor']:
        bits.append('`%s`' % row['anchor'])
    bits.append(KIND_ZH.get(row['kind'], row['kind']))
    return ' · '.join(bits)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--align', default=paths.ALIGN)
    args = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap_ = args.align if os.path.isabs(args.align) else os.path.join(root, args.align)
    rows = [json.loads(l) for l in open(ap_, encoding='utf-8') if l.strip()]

    # ---- en
    out = ['# Sam Raskin, 2025-07-11, 射影曲线上的几何 Langlands（第 5 讲）— 英文转写',
           '',
           '时长 84:08（5048 s）。英文为 faster-whisper large-v3 转写 + `asr/asr_fixes.tsv` 纠错后的结果，',
           '口语未做书面化改写；黑板上写出的公式在文中按纯文本记号出现（`Bun_G`、`coeff_D`、`Rep(G∨)_Ran`…）。',
           '逐块元数据（页码、节、锚点、资料卡）见 `alignment.jsonl`。', '']
    cur = None
    for r in rows:
        if r['section'] != cur:
            cur = r['section']
            out += ['', '## %s' % SEC_TITLE.get(cur, cur), '']
        out.append('**[%s–%s]** %s' % (ts(r['t0']), ts(r['t1']), head(r)))
        out.append('')
        out.append(r['en'])
        out.append('')
    open(paths.CORPUS_EN, 'w', encoding='utf-8').write(
        '\n'.join(out).rstrip() + '\n')

    # ---- en + zh
    out = ['# Sam Raskin, 2025-07-11, 射影曲线上的几何 Langlands（第 5 讲）— 英中对照',
           '',
           '英文＝转写纠错稿，中文＝对照讲义术语表（`glossary.tsv`，185 条冻结）译出，每块一行元数据。',
           '听不清处以 `〔?〕` 标出。', '']
    cur = None
    for r in rows:
        if r['section'] != cur:
            cur = r['section']
            out += ['', '## %s' % SEC_TITLE.get(cur, cur), '']
        out.append('**[%s–%s]** %s' % (ts(r['t0']), ts(r['t1']), head(r)))
        out.append('')
        out.append('> ' + r['en'])
        out.append('')
        out.append(r['zh'] or '〔待译〕')
        out.append('')
    open(paths.CORPUS_ZH, 'w', encoding='utf-8').write(
        '\n'.join(out).rstrip() + '\n')

    # ---- cards
    # index.jsonl gives each card an `id` (raskin_glc/...) and a `path`
    # (cards/...); hits are written with the id, so validate on both sets but
    # report the card count from the ids only.
    known = set()
    n_cards = 0
    for l in open(DATASET, encoding='utf-8'):
        if l.strip():
            d = json.loads(l)
            known.add(d['id'])
            n_cards += 1
            if d.get('path'):
                known.add(d['path'])
    hits = {}
    for r in rows:
        for c in r['cards']:
            hits.setdefault(c, []).append(r['id'])
    lines = []
    for c in sorted(hits):
        if c not in known:
            raise SystemExit('card not in datasets/raskin_glc/index.jsonl: %s' % c)
        lines.append(json.dumps({'card': c, 'blocks': hits[c],
                                 'sections': sorted({rows[i]['section']
                                                     for i in hits[c]}),
                                 'anchors': sorted({rows[i]['anchor'] for i in hits[c]
                                                    if rows[i]['anchor']})},
                                ensure_ascii=False))
    open(paths.CARDS_HITS, 'w', encoding='utf-8').write(
        '\n'.join(lines) + '\n')

    print('transcript_en.md / transcript_en_zh.md / cards_hits.jsonl written; '
          '%d cards hit of %d in dataset' % (len(hits), n_cards))


if __name__ == '__main__':
    main()
