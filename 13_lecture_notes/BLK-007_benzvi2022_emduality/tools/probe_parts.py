"""Probe one part: duration + a handful of frames (BRIEF step 0: decide the form).

usage: python tools/probe_parts.py <page> [sec ...]

Frames go to $BLK_WORK/ini/frames/pNN/f_NNNNN.png and never enter git.
Default sample points: 30 s and then one every 12 min (covers a 2 h lecture).
"""
import os
import sys

import av

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass


def main():
    page = sys.argv[1].zfill(2)
    secs = [float(x) for x in sys.argv[2:]] or [30, 600, 1200, 1800, 2400, 3000, 3600, 4200, 4800]
    out = os.path.join(paths.FRAMES)
    os.makedirs(out, exist_ok=True)
    src = os.path.join(os.path.dirname(paths.VIDEO), 'p%s.m4s' % page)
    c = av.open(src)
    s = c.streams.video[0]
    tb = float(s.time_base)
    dur = float(c.duration) / av.time_base if c.duration else 0
    print('p%s %s duration %.1f s  %dx%d  fps=%s/%s'
          % (page, os.path.basename(src), dur,
             s.codec_context.width, s.codec_context.height,
             s.average_rate.numerator, s.average_rate.denominator), flush=True)
    for t in secs:
        if dur and t >= dur:
            continue
        c.seek(int(t / tb))
        img = None
        for frame in c.decode(video=0):
            img = frame.to_image()
            break
        if img is None:
            print('t=%d no frame' % t, flush=True)
            continue
        p = os.path.join(out, 'f_%05d.png' % t)
        img.save(p)
        print('saved', p, img.size, flush=True)
    print('DONE', flush=True)


if __name__ == '__main__':
    main()
