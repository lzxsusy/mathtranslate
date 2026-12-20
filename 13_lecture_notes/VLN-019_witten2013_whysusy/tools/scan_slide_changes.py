"""Scan the lecture video and record frame-to-frame changes in the slide window.

The recording is a split screen: lecturer camera + Strings 2013 logo on the
left, projected slide on the right.  The right window below is read-only and
never published.  Sampling is every STEP seconds; output is a TSV trace in
_local/analysis/ and a candidate change list (to be reviewed, not ground truth).

  python tools/scan_slide_changes.py [step_s]
"""
import os
import sys

import av
import numpy as np

import paths

STEP = float(sys.argv[1]) if len(sys.argv) > 1 else 0.2

# Client pixels in the 1280x720 re-upload.  Right panel: slide; left panel:
# speaker/logo.  Inner boxes avoid the frame border.
RIGHT = (500, 80, 1245, 645)   # x0, y0, x1, y1
LEFT = (30, 70, 470, 350)


def box_mean(frame, box, scale=4):
    x0, y0, x1, y1 = box
    a = frame.to_ndarray(format='gray')[y0:y1:scale, x0:x1:scale].astype(np.int16)
    return a


def main():
    outdir = os.path.join(paths.WORK, 'analysis')
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, 'frame_trace.tsv')
    prev_r = prev_l = None
    next_t = 0.0
    rows = []
    with av.open(paths.VIDEO) as c:
        vs = c.streams.video[0]
        tb = float(vs.time_base)
        for i, f in enumerate(c.decode(vs)):
            t = float(f.pts * tb)
            if t + 1e-6 < next_t:
                continue
            next_t += STEP
            r = box_mean(f, RIGHT)
            l = box_mean(f, LEFT)
            if prev_r is None:
                dr = dl = 0.0
            else:
                dr = float(np.mean(np.abs(r - prev_r)))
                dl = float(np.mean(np.abs(l - prev_l)))
            rows.append((t, dr, dl, float(r.mean()), float(r.std())))
            prev_r, prev_l = r, l
            if i % 3000 == 0:
                print('decoded frame %d t=%.1f' % (i, t), flush=True)
    with open(out, 'w', encoding='utf-8') as h:
        h.write('t\tdiff_right\tdiff_left\tmean_right\tstd_right\n')
        for t, dr, dl, mr, sr in rows:
            h.write('%.3f\t%.4f\t%.4f\t%.2f\t%.2f\n' % (t, dr, dl, mr, sr))
    print('wrote %s rows=%d' % (out, len(rows)))


if __name__ == '__main__':
    main()
