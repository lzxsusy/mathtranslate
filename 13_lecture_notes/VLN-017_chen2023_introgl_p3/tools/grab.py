"""按指定时刻抽原帧（用于逐段核对板书主题；只落 _local/，不入仓）。

usage: python grab.py 00:05:00 00:17:47 300 ...
时间可写 hh:mm:ss 或秒数。产物：_local/frames/grab/tHHMMSS.jpg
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
    container = av.open(paths.VIDEO)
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
            img.save(os.path.join(outdir, name), quality=92)
            print('%s  requested %.2f s -> %s' % (name, t, os.path.join(outdir, name)))
            break
    container.close()


if __name__ == '__main__':
    main()
