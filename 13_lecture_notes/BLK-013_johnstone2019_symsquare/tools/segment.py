"""Group raw faster-whisper segments into readable, time-ordered blocks.

Input : _local/asr/pNN_v3.json (raw ASR: start/end/text, never edited)
Output: _local/work/blocks_raw.jsonl (id, t_start, t_end, frame, en_raw, asr_segments)
Policy: keep whole ASR segments; close a block at sentence punctuation once it is
at least TARGET seconds long, or unconditionally at MAX seconds.  The script does
not alter ASR text.  The published en/zh columns are edited separately, so the
raw draft stays recoverable.

usage: python tools/segment.py [target_s] [max_s]
"""
import json
import os
import re
import sys

import paths

TARGET = float(sys.argv[1]) if len(sys.argv) > 1 else 45.0
MAX = float(sys.argv[2]) if len(sys.argv) > 2 else 72.0


def main():
    src = os.path.join(paths.ASR_DIR, paths.RAW_NAME + '_v3.json')
    rows = json.load(open(src, encoding='utf-8'))
    rows.sort(key=lambda r: (r['start'], r['end']))
    # second 1800 s chunk is decoded with one-second padding; trim tiny overlap
    clean = []
    for r in rows:
        if clean and r['start'] < clean[-1]['start']:
            continue
        clean.append(r)
    for a, b in zip(clean, clean[1:]):
        if a['end'] > b['start']:
            a['end'] = b['start']
    blocks = []
    cur = []

    def flush():
        nonlocal cur
        if not cur:
            return
        t0 = float(cur[0]['start'])
        t1 = float(cur[-1]['end'])
        text = ' '.join(x['text'].strip() for x in cur).strip()
        text = re.sub(r'\s+', ' ', text)
        blocks.append({'id': 'b%03d' % (len(blocks) + 1), 't_start': round(t0, 2),
                       't_end': round(t1, 2), 'frame': round((t0 + t1) / 2.0, 2),
                       'en_raw': text, 'asr_segments': len(cur)})
        cur = []

    for r in clean:
        cur.append(r)
        elapsed = float(cur[-1]['end']) - float(cur[0]['start'])
        text = r['text'].strip()
        if elapsed >= MAX or (elapsed >= TARGET and re.search(r'[.?!]["\')]?$', text)):
            flush()
    flush()
    outdir = os.path.join(paths.WORK, 'work')
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, 'blocks_raw.jsonl')
    with open(dst, 'w', encoding='utf-8') as f:
        for b in blocks:
            f.write(json.dumps(b, ensure_ascii=False) + '\n')
    print('wrote %s: %d blocks from %d ASR segments' % (dst, len(blocks), len(clean)))
    for b in blocks:
        d = b['t_end'] - b['t_start']
        print('%s %6.1f-%6.1f (%4.1fs, %2d seg, %3d words) %s'
              % (b['id'], b['t_start'], b['t_end'], d, b['asr_segments'],
                 len(b['en_raw'].split()), b['en_raw'][:90]))


if __name__ == '__main__':
    main()
