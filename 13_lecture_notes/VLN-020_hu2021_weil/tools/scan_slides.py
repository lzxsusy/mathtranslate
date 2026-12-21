"""Sample the recorded screen and match each stable state to the official PDF.

For each part, decode every STEP seconds from its own start, crop the central
4:3 slide region (x=360..1799 of the 2160x1080 capture), mask the bottom WPS
annotation toolbar, and correlate the grayscale image with all 90 pages of
the official Beamer PDF (39 logical frames plus overlay states).  The trace is
an alignment aid, not ground truth: desktop/application switches score low and
must be classified as gaps by a human.  Outputs only under _local/analysis/.

    python tools/scan_slides.py [step_s]
"""
import os
import sys
import time

import av
import pymupdf as fitz
import numpy as np
from PIL import Image

import paths

STEP = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
W, H, TOP = 288, 216, 191       # matching raster; bottom toolbar excluded
LEFT, RIGHT, BOTTOM = 360, 1800, 1080


def load_references():
    d = fitz.open(paths.SLIDES_PDF)
    refs = []
    for pg in d:
        pix = pg.get_pixmap(matrix=fitz.Matrix(W / pg.rect.width, H / pg.rect.height),
                             colorspace=fitz.csGRAY, alpha=False)
        a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
        refs.append((255 - a[:TOP, :].astype(np.float32)).reshape(-1))
    r = np.stack(refs)
    r -= r.mean(axis=1, keepdims=True)
    r /= np.sqrt((r * r).sum(axis=1, keepdims=True))
    return r


def main():
    os.makedirs(paths.ANALYSIS, exist_ok=True)
    r = load_references()
    print('reference pages', r.shape, flush=True)
    out = os.path.join(paths.ANALYSIS, 'slide_trace.tsv')
    with open(out, 'w', encoding='utf-8', newline='') as h:
        h.write('part\tt_sample\tpts\tbest_page\tcorr_best\tsecond_page\tcorr_second\tmargin\n')
        for part in paths.PARTS:
            video = os.path.join(paths.MEDIA, part + '_video.m4s')
            t0 = time.time()
            n = 0
            next_t = 0.0
            with av.open(video) as c:
                vs = c.streams.video[0]
                tb = float(vs.time_base)
                for fr in c.decode(vs):
                    pts = float(fr.pts * tb)
                    if pts + 1e-6 < next_t:
                        continue
                    a = fr.to_ndarray(format='gray')
                    crop = Image.fromarray(a[:BOTTOM, LEFT:RIGHT]).resize((W, H), Image.Resampling.LANCZOS)
                    v = (255 - np.asarray(crop, dtype=np.float32)[:TOP, :]).reshape(-1)
                    v -= v.mean()
                    v /= np.linalg.norm(v)
                    score = r @ v
                    top = np.argpartition(score, -2)[-2:]
                    top = top[np.argsort(score[top])[::-1]]
                    h.write('%s\t%.3f\t%.3f\t%d\t%.5f\t%d\t%.5f\t%.5f\n' % (
                        part, next_t, pts, int(top[0] + 1), score[top[0]],
                        int(top[1] + 1), score[top[1]], score[top[0]] - score[top[1]]))
                    n += 1
                    next_t += STEP
                    if n % 1200 == 0:
                        h.flush()
                        print(part, 'samples', n, 't', round(pts, 2), 'wall', round(time.time() - t0, 1), flush=True)
            print(part, 'DONE', n, 'wall', round(time.time() - t0, 1), flush=True)
    print('wrote', out)


if __name__ == '__main__':
    main()
