"""Grab original p01 video frames at requested times; output stays in _local/.

usage:
  python tools/grab.py --times 00:00:30 00:10:00 600
  python tools/grab.py --blocks _local/work/raw_blocks.json --subdir blocks
Outputs _local/frames/<subdir>/tHHMMSS_mmm.jpg and a JSON manifest.
"""
import argparse
import json
import os
import av
import paths

def parse(t):
    t = str(t)
    if ':' in t:
        p = t.split(':')
        return int(p[0]) * 3600 + int(p[1]) * 60 + float(p[2]) if len(p) == 3 else int(p[0]) * 60 + float(p[1])
    return float(t)

def stamp(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t - h * 3600 - m * 60
    return '%02d%02d%06.3f' % (h, m, s)

def grab(times, subdir='probe', quality=93):
    src = os.path.join(paths.MEDIA, 'video.m4s')
    outdir = os.path.join(paths.FRAMES, subdir)
    os.makedirs(outdir, exist_ok=True)
    got = []
    with av.open(src) as c:
        vs = c.streams.video[0]
        tb = float(vs.time_base)
        print('video %.3f s, %dx%d, tb=%s' % (float(c.duration)/1e6, vs.codec_context.width, vs.codec_context.height, tb), flush=True)
        for t in sorted(set(round(float(x), 3) for x in times)):
            c.seek(int(max(t - 2.0, 0) / tb), stream=vs, backward=True)
            for frame in c.decode(vs):
                ts = float(frame.pts * tb)
                if ts + 1e-6 < t:
                    continue
                name = 't%s.jpg' % stamp(ts).replace('.', '_')
                frame.to_image().save(os.path.join(outdir, name), quality=quality)
                got.append({'requested': t, 'actual': round(ts, 3), 'file': name})
                break
            else:
                print('no frame >= %.3f' % t, flush=True)
    with open(os.path.join(paths.FRAMES, subdir + '_manifest.json'), 'w', encoding='utf-8') as f:
        json.dump(got, f, ensure_ascii=False, indent=1)
    return got, outdir

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--times', nargs='*', default=[])
    ap.add_argument('--blocks', help='JSONL/JSON rows with numeric frame or t_start')
    ap.add_argument('--subdir', default='probe')
    args = ap.parse_args()
    times = [parse(x) for x in args.times]
    if args.blocks:
        raw = json.load(open(args.blocks, encoding='utf-8'))
        if isinstance(raw, dict):
            raw = raw.get('blocks', raw.get('rows', []))
        times += [float(r.get('frame', (r.get('t_start', 0) + r.get('t_end', 0)) / 2)) for r in raw]
    got, outdir = grab(times or [0.0], args.subdir)
    print('grabbed %d frames -> %s' % (len(got), outdir))
    for g in got:
        print('  requested %.1f -> actual %.3f %s' % (g['requested'], g['actual'], g['file']))

if __name__ == '__main__':
    main()
