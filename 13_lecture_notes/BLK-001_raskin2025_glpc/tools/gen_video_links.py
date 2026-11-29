"""把 BLK-001 的对齐结果压成「卡片 ↔ 视频时间轴」的索引。

usage: python gen_video_links.py [--out <13_lecture_notes/cards/raskin_glc_video_links.jsonl>]

输入：source/BLK-001_cards_hits.jsonl（哪张卡出现在哪些块）
      source/BLK-001_alignment.jsonl（块 → t0/t1）
输出：每张卡一行 {card, source, url, blocks, blocks_count, t0, t1, hhmm}
      只落在 13_lecture_notes/cards/ 下，**不并入 datasets/**（视频派生物与正常数据集隔离）。
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

URL = 'https://www.bilibili.com/video/BV1FrugzBEj2/'


def hhmm(t):
    t = int(round(t))
    return '%d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=os.path.normpath(
        os.path.join(paths.BLK, '..', 'cards', 'raskin_glc_video_links.jsonl')))
    args = ap.parse_args()

    rows = [json.loads(l) for l in open(paths.ALIGN, encoding='utf-8') if l.strip()]
    by_id = {r['id']: r for r in rows}
    hits = [json.loads(l) for l in open(paths.CARDS_HITS, encoding='utf-8') if l.strip()]

    out = []
    for h in hits:
        ids = sorted(b for b in h.get('blocks', []) if b in by_id)
        if not ids:
            continue
        t0 = min(by_id[b]['t0'] for b in ids)
        t1 = max(by_id[b]['t1'] for b in ids)
        out.append({
            'card': h['card'],
            'source': 'BLK-001',
            'url': URL,
            'blocks': ids,
            'blocks_count': len(ids),
            't0': round(t0, 2),
            't1': round(t1, 2),
            'hhmm': '%s–%s' % (hhmm(t0), hhmm(t1)),
            'anchors': sorted({by_id[b]['anchor'] for b in ids if by_id[b]['anchor']}),
        })

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, 'w', encoding='utf-8', newline='\n') as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print('%d cards -> %s' % (len(out), args.out))
    for r in out:
        print('  %-58s %2d 块  %s' % (r['card'], r['blocks_count'], r['hhmm']))


if __name__ == '__main__':
    main()
