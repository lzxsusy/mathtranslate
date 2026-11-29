"""Merge raw ASR segments into translation/alignment blocks.

usage: python make_blocks.py <fixed.json> <out.jsonl> [target_chars]

A block is a run of consecutive ASR segments closed once it holds at least
`target_chars` characters and ends on a sentence-final punctuation, or when the
next segment starts more than MAX_GAP seconds later.  Blocks never straddle a
long silence, so a block boundary is also where a new topic usually starts.
"""
import json
import re
import sys

MIN_CHARS = 240
MAX_CHARS = 900
MAX_GAP = 4.0
END = re.compile(r'[.?!]["\')\]]?$')


def main():
    src, dst = sys.argv[1], sys.argv[2]
    target = int(sys.argv[3]) if len(sys.argv) > 3 else MIN_CHARS
    rows = [r for r in json.load(open(src, encoding='utf-8')) if r['text'].strip()]

    blocks = []
    cur = None
    for i, r in enumerate(rows):
        if cur is None:
            cur = {'t0': r['start'], 't1': r['end'], 'parts': [r['text']],
                   'segs': [i, i]}
            continue
        gap = r['start'] - cur['t1']
        size = len(' '.join(cur['parts']))
        # whisper drops nearly all sentence-final punctuation, so END is only a
        # tie-breaker: a block closes on length or on a real silence gap.
        close = (size >= target and (END.search(cur['parts'][-1]) or size >= target + 120)) \
            or size >= MAX_CHARS or gap > MAX_GAP
        if close:
            blocks.append(cur)
            cur = {'t0': r['start'], 't1': r['end'], 'parts': [r['text']],
                   'segs': [i, i]}
        else:
            cur['parts'].append(r['text'])
            cur['t1'] = r['end']
            cur['segs'][1] = i
            if len(' '.join(cur['parts'])) >= MAX_CHARS:
                blocks.append(cur)
                cur = None
    if cur:
        blocks.append(cur)

    with open(dst, 'w', encoding='utf-8') as f:
        for i, b in enumerate(blocks):
            f.write(json.dumps({'id': i, 't0': round(b['t0'], 2),
                                't1': round(b['t1'], 2),
                                'segs': b['segs'],
                                'en': ' '.join(b['parts'])},
                               ensure_ascii=False) + '\n')
    words = sum(len(b['parts']) for b in blocks)
    print('%d blocks, %d chars, mean %.0f s/block'
          % (len(blocks), sum(len(' '.join(b['parts'])) for b in blocks),
             sum(b['t1'] - b['t0'] for b in blocks) / len(blocks)))
    _ = words


if __name__ == '__main__':
    main()
