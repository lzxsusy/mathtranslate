"""Scan the fixed-camera recording for projected-slide changes.

The recording is a wide lecture-hall shot: projected slides occupy the upper
left, the blackboard is on the right, and the speaker moves through both.
Every ``step`` seconds we keep a 160x90 gray fingerprint.  The full frames are
not retained at this stage (only the local fingerprint archive).

usage: python scan_slides.py [video] [step_seconds]
output: _local/frames/scan_step2.npz
"""
import os
import sys
import time

import av
import numpy as np
import paths


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else paths.VIDEO
    step = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
    outdir = os.path.join(paths.FRAMES, 'scan')
    os.makedirs(outdir, exist_ok=True)
    times, sigs = [], []
    next_t = 0.0
    t0 = time.time()
    n = 0
    with av.open(src) as container:
        vs = container.streams.video[0]
        tb = float(vs.time_base)
        for frame in container.decode(vs):
            ts = float(frame.pts * tb)
            if ts + 1e-6 < next_t:
                continue
            vf = frame.reformat(width=160, height=90, format='gray')
            arr = np.array(vf.to_ndarray(format='gray'), dtype=np.uint8)
            sigs.append(arr)
            times.append(round(ts, 3))
            n += 1
            next_t = ts + step
            if n % 300 == 0:
                print('t=%7.1f s  n=%d  wall=%.0f s' % (ts, n, time.time() - t0),
                      flush=True)
    out = os.path.join(outdir, 'scan_step%g.npz' % step)
    np.savez_compressed(out, t=np.array(times, dtype=np.float32),
                        sig=np.stack(sigs).astype(np.uint8))
    print('DONE %d fingerprints -> %s (%.1f MB)'
          % (len(times), out, os.path.getsize(out) / 1e6), flush=True)


if __name__ == '__main__':
    main()
