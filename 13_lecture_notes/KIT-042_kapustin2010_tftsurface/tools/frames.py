# -*- coding: utf-8 -*-
"""Board-change detection on the lecture video.

Every STEP seconds the frame is reduced to a 96x54 grey thumbnail and compared
with the previous one (mean |diff|).  A blackboard lecture erases and rewrites in
bursts, so peaks mark board/page turns; their times let us map the handwritten
note pages onto [t=hh:mm:ss].

usage: python frames.py [step_s] [threshold]

writes source/board_changes.json; keeps full frames at each change in
_local/frames/ (gitignored).
"""
import json
import os
import sys

import av
import numpy as np
from PIL import Image

import paths

THUMB = (96, 54)


def main():
    step = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
    thr = float(sys.argv[2]) if len(sys.argv) > 2 else 6.0
    video = os.path.join(paths.LOCAL, 'video.mov')
    os.makedirs(os.path.join(paths.LOCAL, 'thumbs'), exist_ok=True)

    container = av.open(video)
    stream = container.streams.video[0]
    stream.thread_type = 'AUTO'
    tb = float(stream.time_base)

    prev, series, t_next, saved = None, [], 0.0, 0
    for frame in container.decode(stream):
        t = float(frame.pts * tb) if frame.pts is not None else 0.0
        if t < t_next:
            continue
        t_next = t + step
        small = np.asarray(
            Image.fromarray(frame.to_ndarray(format='gray')).resize(THUMB),
            dtype=np.float32)
        if prev is not None:
            score = float(np.abs(small - prev).mean())
            series.append({'t': round(t, 1), 'score': round(score, 2)})
            if score >= thr:
                Image.fromarray(frame.to_ndarray(format='rgb24')).save(
                    os.path.join(paths.FRAMES, 'chg_%05d.png' % int(t)))
                saved += 1
        prev = small
    container.close()

    top = sorted(series, key=lambda r: -r['score'])[:40]
    json.dump({'step': step, 'threshold': thr, 'n': len(series),
               'series': series, 'top': top},
              open(os.path.join(paths.SOURCE, 'board_changes.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=0)
    n_above = sum(1 for r in series if r['score'] >= thr)
    print('sampled %d frames (every %.0f s), %d above %.1f, %d frames kept -> %s'
          % (len(series), step, n_above, thr, saved, paths.FRAMES))
    for r in top[:12]:
        print('  peak t=%7.1f  score=%.2f' % (r['t'], r['score']))


if __name__ == '__main__':
    main()
