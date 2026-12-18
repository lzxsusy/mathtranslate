"""Turn raw large-v3 segments into blackboard-style blocks by length + pause.

For a blackboard lecture (BLK) the rule is length + silence, not splitting on
punctuation.  We keep every raw ASR segment intact and only group adjacent
segments: a block closes once it reaches --target seconds at a small pause, or
--hard-max at the latest.  `frame` is the representative midpoint (seconds);
tools/grab.py --blocks extracts that actual frame into _local/frames/blocks/.

usage:
  python tools/segment.py --part p01 [--target 45] [--hard-max 85]
Output: _local/work/p01_raw_blocks.jsonl (gitignored working data)
"""
import argparse
import json
import os
import sys

import paths


def build(rows, part, target, hard_max, min_gap, max_gap_short, total_seconds=None):
    rows = sorted(rows, key=lambda r: r['start'])
    blocks = []
    cur = []
    for i, r in enumerate(rows):
        cur.append(r)
        if not cur:
            continue
        start = float(cur[0]['start'])
        end = float(r['end'])
        dur = end - start
        nxt_gap = (float(rows[i + 1]['start']) - end) if i + 1 < len(rows) else 1e9
        last = i + 1 == len(rows)
        cut = False
        if last:
            cut = True
        elif dur >= hard_max:
            cut = True
        elif dur >= target and nxt_gap >= min_gap:
            cut = True
        elif dur >= target + max_gap_short:
            cut = True
        elif nxt_gap >= 4.0 and dur >= 10.0:
            cut = True
        if cut:
            # Whisper may stamp a trailing "Thank you very much." far past the
            # end of the actual audio (observed: 5688.54 s for a 5674 s video).
            # Keep the text but clamp the reported interval to the real video.
            if total_seconds is not None:
                end = min(end, float(total_seconds))
                start = min(start, max(end - 0.1, 0.0))
            text = ' '.join((x['text'] or '').strip() for x in cur).strip()
            text = ' '.join(text.split())
            if text:
                b = {
                    'id': '%s_b%03d' % (part, len(blocks) + 1),
                    'part': part,
                    't_start': round(start, 2),
                    't_end': round(end, 2),
                    'frame': round((start + end) / 2.0, 2),
                    'en_raw': text,
                    'asr_segments': len(cur),
                }
                blocks.append(b)
            cur = []
    return blocks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--part', required=True)
    ap.add_argument('--target', type=float, default=45.0)
    ap.add_argument('--hard-max', type=float, default=85.0)
    ap.add_argument('--min-gap', type=float, default=0.30)
    ap.add_argument('--max-gap-short', type=float, default=12.0)
    args = ap.parse_args()
    key, info = paths.part_dir(args.part)
    src = os.path.join(paths.ASR_DIR, key, 'v3.json')
    rows = json.load(open(src, encoding='utf-8'))
    blocks = build(rows, key, args.target, args.hard_max, args.min_gap, args.max_gap_short,
                   total_seconds=info['seconds'])
    outdir = os.path.join(paths.WORK, 'work')
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, key + '_raw_blocks.jsonl')
    with open(out, 'w', encoding='utf-8') as f:
        for b in blocks:
            f.write(json.dumps(b, ensure_ascii=False) + '\n')
    durs = [b['t_end'] - b['t_start'] for b in blocks]
    print('%s: %d ASR rows -> %d blocks; dur avg %.1f s, min %.1f, max %.1f' %
          (key, len(rows), len(blocks), sum(durs) / max(len(durs), 1), min(durs), max(durs)))
    print('coverage %.2f..%.2f of %s s; raw words %d' %
          (blocks[0]['t_start'], blocks[-1]['t_end'], info['seconds'],
           sum(len(b['en_raw'].split()) for b in blocks)))
    print('wrote', out)


if __name__ == '__main__':
    main()
