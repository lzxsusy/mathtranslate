"""Grab original video frames at requested times; output stays in _local/.

usage:
  python tools/grab.py 00:01:30 00:10:00 900
  python tools/grab.py --blocks source/VLN-015_en_zh.jsonl --subdir blocks

Times may be hh:mm:ss or seconds.  For --blocks, each JSONL row's numeric
`frame` is the representative instant.  The full 1920x1080 frame is saved;
`--crop-slide` additionally saves the projected slide region x=240..1679.
Output: _local/frames/<subdir>/tHHMMSSmmm.jpg + manifest JSON.
"""
import argparse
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


def grab(times, subdir='grab', quality=92, crop_slide=False):
    src = os.path.join(paths.MEDIA, 'video.m4s')
    outdir = os.path.join(paths.FRAMES, subdir)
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
                row = {'requested': t, 'actual': round(ts, 3), 'file': name}
                if crop_slide:
                    cname = 'slide_' + name
                    img.crop((240, 0, 1680, 1080)).save(os.path.join(outdir, cname), quality=quality)
                    row['slide_file'] = cname
                got.append(row)
                break
            else:
                print('no frame >= %.3f' % t, file=sys.stderr)
    with open(os.path.join(paths.FRAMES, subdir + '_manifest.json'), 'w', encoding='utf-8') as f:
        json.dump(got, f, ensure_ascii=False, indent=1)
    return got


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('times', nargs='*')
    ap.add_argument('--blocks', help='JSONL with numeric frame field')
    ap.add_argument('--subdir', default='grab')
    ap.add_argument('--crop-slide', action='store_true')
    args = ap.parse_args()
    times = [parse(x) for x in args.times]
    if args.blocks:
        rows = [json.loads(l) for l in open(args.blocks, encoding='utf-8') if l.strip()]
        times += [float(r['frame']) for r in rows if r.get('frame') is not None]
    if not times:
        times = [10.0]
    got = grab(times, args.subdir, crop_slide=args.crop_slide)
    print('grabbed %d frames -> %s' % (len(got), os.path.join(paths.FRAMES, args.subdir)))
    for g in got[:10]:
        print('  %.1f -> %.3f  %s' % (g['requested'], g['actual'], g['file']))


if __name__ == '__main__':
    main()
