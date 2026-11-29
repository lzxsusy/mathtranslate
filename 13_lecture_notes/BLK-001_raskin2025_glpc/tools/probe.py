"""Probe streams and dump sample frames from the downloaded m4s (PyAV, no ffmpeg)."""
import sys, os
try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass
import av

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

OUT = os.path.join(paths.WORK, 'frames')
SRC = os.path.join(paths.WORK, 'video', 'lec1.m4s')

c = av.open(SRC)
vs = c.streams.video[0]
print('duration %.1f s' % (float(c.duration) / 1e6))
print('video %dx%d fps=%s' % (vs.codec_context.width, vs.codec_context.height,
                              vs.average_rate))
c.close()

WANT = [float(x) for x in sys.argv[1:]] or [30, 300, 1000, 1800, 2500, 3300, 4200, 4900]
cnt = c = av.open(SRC)
st = c.streams.video[0]
got = 0
for t in WANT:
    c.seek(int(t / float(st.time_base)), stream=st, backward=True)
    best = None
    for frame in c.decode(st):
        ft = float(frame.pts * st.time_base)
        best = frame
        if ft >= t:
            break
    if best is None:
        print('no frame at %.0f' % t)
        continue
    img = best.to_image()
    out = os.path.join(OUT, 'probe_%04d.png' % int(t))
    img.save(out)
    print('saved', out, img.size)
    got += 1
c.close()
print('DONE', got)
