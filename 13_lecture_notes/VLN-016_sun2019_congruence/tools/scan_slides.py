"""Scan the recording for slide changes (fingerprints only; raw frames stay in _local).

The projected 4:3 slide occupies x=164..1107, y=170..897 in this 1920x1080
recording; the speaker inset on the right is excluded.  Every SAMPLE seconds the
slide region is reduced to a 360x270 grayscale thumbnail and compared with the
previous sample (mean absolute difference, 0..255).  A change above TH emits a
candidate slide-change time and saves the full slide-region frame under
_local/frames/slides/.  Outputs: _local/frames/slides/scan.json and
_local/frames/slides/sNNN_tHHMMSS.jpg.

usage: python tools/scan_slides.py [video] [sample_seconds] [threshold]
"""
import json
import os
import sys

import av
import numpy as np
import paths

BOX = (164, 170, 1108, 898)


def hms(t):
    t = int(t)
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(paths.MEDIA, paths.RAW_NAME + '.mp4')
    sample = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    th = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
    out = os.path.join(paths.FRAMES, 'slides')
    os.makedirs(out, exist_ok=True)
    container = av.open(src)
    vs = container.streams.video[0]
    tb = float(vs.time_base)
    total = float(container.duration) / 1e6
    nxt = 0.0
    prev = None
    prev_t = None
    changes = []
    n = 0
    for frame in container.decode(vs):
        t = float(frame.pts * tb)
        if t + 1e-6 < nxt:
            continue
        nxt += sample
        img = frame.to_image().crop(BOX)
        small = np.asarray(img.convert('L').resize((360, 270)), dtype=np.float32)
        n += 1
        if prev is not None:
            d = float(np.abs(small - prev).mean())
            if d > th:
                idx = len(changes) + 1
                name = 's%03d_t%s.jpg' % (idx, hms(t).replace(':', ''))
                img.save(os.path.join(out, name), quality=90)
                changes.append({'seq': idx, 't': round(t, 3), 'hms': hms(t),
                                'diff': round(d, 2), 'file': name})
        prev = small
        prev_t = t
    container.close()
    data = {'video': os.path.basename(src), 'seconds': total, 'sample_s': sample,
            'threshold': th, 'box': list(BOX), 'samples': n, 'changes': changes}
    with open(os.path.join(out, 'scan.json'), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print('sampled %d frames every %.1f s; %d changes (th=%.1f); total %.2f s'
          % (n, sample, len(changes), th, total))
    for c in changes:
        print('%03d  %s  t=%8.2f  diff=%5.1f  %s'
              % (c['seq'], c['hms'], c['t'], c['diff'], c['file']))


if __name__ == '__main__':
    main()
