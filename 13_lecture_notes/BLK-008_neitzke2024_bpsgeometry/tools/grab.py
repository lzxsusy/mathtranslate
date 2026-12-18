"""Grab original video frames at requested times; output stays in _local/.

usage:
  python tools/grab.py --part p01 --times 00:01:30 00:10:00 900
  python tools/grab.py --part p01 --blocks source/p01/BLK-008_p01_blocks.jsonl --subdir blocks

Times may be hh:mm:ss or seconds.  For --blocks, each JSONL row's numeric
`frame` is the representative instant.  Output:
  _local/frames/<subdir>/<part>/tHHMMSSmmm.jpg   (default subdir: grab)
A JSON manifest with requested -> actual PTS is written beside the frames.
"""
import argparse
import csv
import json
import os
import sys

import av
import paths


def parse(t):
    t = str(t)
    if ':' in t:
        parts = t.split(':')
        if len(parts) == 3:
            return int(parts[0]) * 3600 + int(parts[1]) * 60 + float(parts[2])
        return int(parts[0]) * 60 + float(parts[1])
    return float(t)


def hms(t, ms=True):
    t = float(t)
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t - 3600 * h - 60 * m
    return '%02d%02d%06.3f' % (h, m, s) if ms else '%02d:%02d:%02d' % (h, m, int(s))


def grab(part, times, subdir='grab', quality=93):
    key, info = paths.part_dir(part)
    src = os.path.join(paths.MEDIA, key, 'video.m4s')
    outdir = os.path.join(paths.FRAMES, subdir, key)
    os.makedirs(outdir, exist_ok=True)
    got = []
    with av.open(src) as container:
        vs = container.streams.video[0]
        tb = float(vs.time_base)
        for t in sorted(set(round(float(x), 3) for x in times)):
            target = int(max(t - 2.0, 0) / tb)
            container.seek(target, stream=vs, backward=True)
            for frame in container.decode(vs):
                ts = float(frame.pts * tb)
                if ts + 1e-6 < t:
                    continue
                img = frame.to_image()
                name = 't%s.jpg' % hms(ts, ms=True).replace('.', '_')
                img.save(os.path.join(outdir, name), quality=quality)
                got.append({'requested': t, 'actual': round(ts, 3), 'file': os.path.join(key, name)})
                break
            else:
                print('no frame >= %.3f for %s' % (t, key), file=sys.stderr)
    manifest = os.path.join(paths.FRAMES, subdir, key + '_manifest.json')
    with open(manifest, 'w', encoding='utf-8') as f:
        json.dump(got, f, ensure_ascii=False, indent=1)
    return got, outdir


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--part', required=True)
    ap.add_argument('--times', nargs='*', default=[])
    ap.add_argument('--blocks', help='JSONL emitted by segment.py; use numeric frame field')
    ap.add_argument('--subdir', default='grab')
    args = ap.parse_args()
    times = [parse(x) for x in args.times]
    if args.blocks:
        rows = [json.loads(l) for l in open(args.blocks, encoding='utf-8') if l.strip()]
        times += [float(r['frame']) for r in rows if r.get('frame') is not None]
    if not times:
        times = [0.0]
    got, outdir = grab(args.part, times, args.subdir)
    print('grabbed %d frames -> %s' % (len(got), outdir))
    for g in got[:10]:
        print('  requested %.1f -> actual %.3f  %s' % (g['requested'], g['actual'], g['file']))


if __name__ == '__main__':
    main()
