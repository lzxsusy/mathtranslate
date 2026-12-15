"""Render the reader-facing deliverables from alignment.jsonl.

usage: python build_deliverables.py [--align alignment.jsonl]

Writes corpus_en.md, corpus_en_zh.md and cards_hits.jsonl, and checks every
card against datasets/hms_lnp757/index.jsonl (a card not in the index is a
build failure).
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

KIND_ZH = {'theorem': '定理', 'definition': '定义', 'example': '例', 'remark': '注',
           'construction': '构造', 'corollary': '推论', 'exercise': '练习',
           'motivation': '引子', 'lecture': '正文', 'aside': '题外'}


def ts(t):
    t = int(round(t))
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def head(row, titles):
    bits = ['§%s %s' % (row['section'], titles.get(row['section'], ''))]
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
    sec_path = os.path.join(paths.SOURCE, '%s_sections.json' % paths.TAG)
    spec = json.load(open(sec_path, encoding='utf-8')) if os.path.exists(sec_path) else {'sections': []}
    titles = {s['code']: s['title'] for s in spec.get('sections', [])}
    order = [s['code'] for s in spec.get('sections', [])]

    info = paths.INFO
    title_en = ('# Nick Sheridan, IAS 2013, Lectures on Homological Mirror Symmetry · '
                '%s（%s）— 英文转写' % (info['lecture'], info['ratio']))
    cov = '全讲时长 %s（%d s）；本文件覆盖 %s–%s。' % (
        info['duration'], info['seconds'], ts(rows[0]['t0']), ts(rows[-1]['t1']))

    # ---- en
    out = [title_en,
           '',
           cov,
           '英文为 faster-whisper large-v3 转写 + `%s_fixes.tsv` 纠错后的结果，' % paths.TAG,
           '口语未做书面化改写。本课程为黑板讲座，无讲义页，故源码 `page`/`anchor` 留空，',
           '`section` 指向 `notes_map.md` 的课程大纲；逐块元数据见 `alignment.jsonl`。', '']
    cur = None
    for r in rows:
        if r['section'] != cur:
            cur = r['section']
            out += ['', '## §%s %s' % (cur, titles.get(cur, '')), '']
        out.append('**[%s–%s]** %s' % (ts(r['t0']), ts(r['t1']), head(r, titles)))
        out.append('')
        out.append(r['en'])
        out.append('')
    open(paths.CORPUS_EN, 'w', encoding='utf-8').write('\n'.join(out).rstrip() + '\n')

    # ---- en + zh
    out = [title_en.replace('— 英文转写', '— 英中对照'),
           '',
           '英文＝转写纠错稿，中文＝对照本专栏 HMS 术语表译出。每块一行元数据，听不清处以 `〔?〕` 标出。',
           '本文件是机器可读的原文↔译文对照，逐块见 `alignment.jsonl`。', '']
    cur = None
    for r in rows:
        if r['section'] != cur:
            cur = r['section']
            out += ['', '## §%s %s' % (cur, titles.get(cur, '')), '']
        out.append('**[%s–%s]** %s' % (ts(r['t0']), ts(r['t1']), head(r, titles)))
        out.append('')
        out.append('> ' + r['en'])
        out.append('')
        out.append(r['zh'] or '〔待译〕')
        out.append('')
    open(paths.CORPUS_ZH, 'w', encoding='utf-8').write('\n'.join(out).rstrip() + '\n')

    # ---- cards
    known = set()
    n_cards = 0
    if os.path.exists(paths.DATASET):
        for l in open(paths.DATASET, encoding='utf-8'):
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
            raise SystemExit('card not in datasets/hms_lnp757/index.jsonl: %s' % c)
        lines.append(json.dumps({'card': c, 'blocks': hits[c],
                                 'sections': sorted({rows[i]['section'] for i in hits[c]})},
                                ensure_ascii=False))
    open(paths.CARDS_HITS, 'w', encoding='utf-8').write('\n'.join(lines) + ('\n' if lines else ''))
    print('written; %d cards hit of %d in dataset' % (len(hits), n_cards))


if __name__ == '__main__':
    main()
