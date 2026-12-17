"""Grab original video frames at specified times; output goes only to _local/.

usage: python grab.py 00:05:00 00:17:47 300 ...
Times may be hh:mm:ss or seconds.  Output: _local/frames/grab/tHHMMSS.jpg.
"""
import os
import sys

import av
import paths


def parse(t):
    if ':' in t:
        h, m, s = t.split(':')
        return int(h) * 3600 + int(m) * 60 + float(s)
    return float(t)


def hhmmss(t):
    t = int(t)
    return '%02d%02d%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def main():
    outdir = os.path.join(paths.FRAMES, 'grab')
    os.makedirs(outdir, exist_ok=True)
    times = sorted(parse(a) for a in sys.argv[1:]) or [0.0]
    with av.open(paths.VIDEO) as container:
        vs = container.streams.video[0]
        tb = float(vs.time_base)
        for t in times:
            container.seek(int(max(t - 1.0, 0) / tb), stream=vs, backward=True)
            for frame in container.decode(vs):
                ts = float(frame.pts * tb)
                if ts + 1.0 < t:
                    continue
                img = frame.to_image()
                name = 't%s.jpg' % hhmmss(ts)
                img.save(os.path.join(outdir, name), quality=93)
                print('%s  requested %.2f s -> actual %.2f s' % (name, t, ts))
                break


if __name__ == '__main__':
    main()
