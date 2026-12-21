"""Validate the reviewed Chinese corpus and export its human-readable edition.

    python tools/build_corpus.py

`source/VLN-020_zh.jsonl` is the single published text master: each block
keeps the untouched raw ASR (`zh_raw`) AND the organizer's reviewed digest
(`zh`).  For this Chinese popular-science lecture `zh` is explicitly a
content-faithful reviewed digest based on the official slides and the oral
recording, not a verbatim translation or a claim to have heard every word.
The script never invents text; it checks coverage and exports Markdown.
"""
import collections
import json
import os
import sys

import paths


def fmt(t):
    m, s = divmod(float(t), 60)
    return '%02d:%06.3f' % (int(m), s)


def load():
    fp = os.path.join(paths.SOURCE, 'VLN-020_zh.jsonl')
    return [json.loads(x) for x in open(fp, encoding='utf-8') if x.strip()]


def export(rows, meta):
    out = os.path.join(paths.SOURCE, 'VLN-020_zh.md')
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# VLN-020 · 中文视频语料（讲授要点校订稿）\n\n')
        f.write('> 胡昊宇《韦伊猜想与平展上同调》，南京大学本科生论坛教师系列第 13 讲，2021-06-02。\n\n')
        f.write('> **先读边界。** `raw` 是 faster-whisper large-v3 的原始草稿；`zh` 是整理者对照官方 PPT 和录音上下文写成的**校订要点／改述**，不是逐字转写，也不是讲者审订稿。'
                '英语专名被 ASR 听成中文谐音时，不把猜测写进直接引语。本文件为 `source/VLN-020_zh.jsonl` 的自动导出，手改请改底稿后重跑 `tools/build_corpus.py`。\n\n')
        cur = None
        for r in rows:
            if r['section'] != cur:
                cur = r['section']
                f.write('\n## %s\n\n' % cur)
            frame = 'p%s（逻辑 %s）' % (r['frame'], r['logical_frame']) if r['frame'] is not None else '—（非幻灯片间隙）'
            f.write('### %s · %s %s–%s · %s · confidence=%s\n\n' % (
                r['id'], r['part'], fmt(r['t_start']), fmt(r['t_end']), frame, r['confidence']))
            f.write('**校订要点（整理者据 PPT 与讲解改述）**　%s\n\n' % r['zh'])
            raw = r['zh_raw'].strip()
            f.write('**原始 ASR 草稿（未改）**　%s\n\n' % (raw if raw else '（本区间无 ASR 行）'))
            if r.get('uncertainty'):
                f.write('*不确定性：%s*\n\n' % r['uncertainty'])
    text = open(out, encoding='utf-8').read().rstrip('\n') + '\n'
    open(out, 'w', encoding='utf-8', newline='\n').write(text)
    return out


def main():
    rows = load()
    by_part = collections.defaultdict(list)
    for r in rows:
        by_part[r['part']].append(r)
    for part, rs in sorted(by_part.items()):
        last = 0.0
        idx = []
        for r in rs:
            assert abs(r['t_start'] - last) < 0.02, (part, r['id'], 'time gap', last, r['t_start'])
            assert r['t_end'] > r['t_start'], r['id']
            last = r['t_end']
            idx += r['raw_idx']
        assert idx == list(range(len(idx))), (part, 'raw indices not a permutation 0..n-1')
        print('%s blocks=%d raw_rows=%d range=0..%.3f' % (part, len(rs), len(idx), last))
    meta = json.load(open(os.path.join(paths.SOURCE, 'metadata.json'), encoding='utf-8'))
    assert meta['statistics']['blocks'] == len(rows)
    out = export(rows, meta)
    print('wrote', out, 'blocks', len(rows))


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
    main()
