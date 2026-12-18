"""把 _local/asr/lN.json 转成带时间戳的纯文本（只落 _local/，不发布）。"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths


def hhmmss(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    return '%02d:%02d:%02d' % (h, m, s)


def main():
    src = paths.ASR_PREFIX + '.json'
    rows = json.load(open(src, encoding='utf-8'))
    out = os.path.join(os.path.dirname(src), os.path.basename(paths.ASR_PREFIX) + '_transcript.txt')
    with open(out, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write('[%s] %s\n' % (hhmmss(r['start']), r['text']))
    dur = rows[-1]['end'] if rows else 0
    words = sum(len(r['text'].split()) for r in rows)
    print('%s: %d lines, %.0f s (%.1f min), %d words -> %s'
          % (os.path.basename(paths.ASR_PREFIX), len(rows), dur, dur / 60, words, out))


if __name__ == '__main__':
    main()
