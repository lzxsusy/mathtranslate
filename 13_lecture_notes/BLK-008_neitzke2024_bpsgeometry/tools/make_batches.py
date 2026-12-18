"""Split raw blocks of one lecture into 4 word-balanced translation batches.

usage: python tools/make_batches.py --part p01
Input:  _local/work/p01_raw_blocks.jsonl
Output: _local/work/p01_a.jsonl ... p01_d.jsonl  (id,part,t_start,t_end,frame,en_raw)
"""
import argparse
import json
import os

import paths


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--part', required=True)
    ap.add_argument('--n', type=int, default=4)
    args = ap.parse_args()
    key, _ = paths.part_dir(args.part)
    work = os.path.join(paths.WORK, 'work')
    rows = [json.loads(l) for l in open(os.path.join(work, key + '_raw_blocks.jsonl'), encoding='utf-8') if l.strip()]
    total = sum(len(r['en_raw'].split()) for r in rows)
    # cut by cumulative word quantiles, never splitting a block
    cuts = [total * i / args.n for i in range(1, args.n)]
    batches = [[] for _ in range(args.n)]
    cum = 0
    bi = 0
    for r in rows:
        batches[bi].append(r)
        cum += len(r['en_raw'].split())
        while bi < len(cuts) and cum >= cuts[bi]:
            bi += 1
    letters = 'abcdefgh'
    for i, batch in enumerate(batches):
        suffix = letters[i]
        out = os.path.join(work, '%s_%s.jsonl' % (key, suffix))
        with open(out, 'w', encoding='utf-8') as f:
            for r in batch:
                f.write(json.dumps({k: r[k] for k in ('id', 'part', 't_start', 't_end', 'frame', 'en_raw')}, ensure_ascii=False) + '\n')
        print('%s_%s: %d blocks, %d..%d s, %d words -> %s' % (
            key, suffix, len(batch), batch[0]['t_start'], batch[-1]['t_end'],
            sum(len(r['en_raw'].split()) for r in batch), out))


if __name__ == '__main__':
    main()
