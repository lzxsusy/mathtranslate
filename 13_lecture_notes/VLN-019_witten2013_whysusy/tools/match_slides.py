"""Match stable video slide states to the public PDF deck by image similarity.

Input: _local/analysis/frame_trace.tsv from scan_slide_changes.py and the
reference PDF _local/ref/witten_slides.pdf.  Output (all under _local/):
  frames/states/state_NNN.png  cropped right-hand panel, analysis only
  analysis/slide_matches.tsv   best/second-best PDF page and correlations
  analysis/deck_render/*.png   rendered reference pages, analysis only

This is an offline alignment aid.  The match is accepted only when the
best page is visually checked against the frame; raw frames never enter git.
"""
import os

import av
import fitz
import numpy as np
from PIL import Image

import paths

PANEL = (486, 60, 1263, 659)  # x0,y0,x1,y1 in the 1280x720 re-upload
PW, PH = PANEL[2] - PANEL[0], PANEL[3] - PANEL[1]
TH = 0.45


def events_from_trace():
    rows = []
    with open(os.path.join(paths.WORK, 'analysis', 'frame_trace.tsv'), encoding='utf-8') as f:
        next(f)
        for line in f:
            t, dr, dl, mr, sr = map(float, line.split('\t'))
            rows.append((t, dr, dl, mr, sr))
    # A slide state must be a bright, static right panel.  The first bright
    # stable time is the title slide; the camera-only tail is excluded.
    # The opening speaker-only shot ends when the right panel first becomes a
    # steady white slide (mean > 252, std < 20, no inter-sample change).
    t0 = next(r[0] for r in rows if r[0] > 10 and r[3] > 252 and r[4] < 20 and r[1] < 0.1)
    active = [r for r in rows if t0 < r[0] < 2046.0 and r[1] > TH]
    groups, cur = [], []
    for r in active:
        if cur and r[0] - cur[-1][0] > 0.6:
            groups.append(cur)
            cur = []
        cur.append(r)
    if cur:
        groups.append(cur)
    return t0, groups


def main():
    t0, groups = events_from_trace()
    starts = [t0] + [g[0][0] for g in groups]
    ends = [g[0][0] for g in groups] + [2046.0]
    # sample midway through each stable interval
    reps = [(starts[i] + ends[i]) / 2.0 for i in range(len(starts))]
    os.makedirs(os.path.join(paths.FRAMES, 'states'), exist_ok=True)
    os.makedirs(os.path.join(paths.WORK, 'analysis', 'deck_render'), exist_ok=True)
    print('t0=%.2f events=%d states=%d' % (t0, len(groups), len(reps)))

    # save video states
    state_imgs = []
    with av.open(paths.VIDEO) as c:
        vs = c.streams.video[0]
        tb = float(vs.time_base)
        for i, t in enumerate(reps):
            c.seek(int(max(t - 3.0, 0) / tb), stream=vs, backward=True)
            for f in c.decode(vs):
                ts = float(f.pts * tb)
                if ts + 0.05 < t:
                    continue
                im = f.to_image().crop(PANEL).convert('L')
                im.save(os.path.join(paths.FRAMES, 'states', 'state_%03d.png' % i))
                state_imgs.append(np.asarray(im.resize((263, 200), Image.LANCZOS), dtype=np.float32))
                break
            print('state %d t=%.2f -> %.2f' % (i, t, ts), flush=True)

    # render reference pages and compare
    d = fitz.open(paths.SLIDES_PDF)
    refs = []
    for p in d:
        pix = p.get_pixmap(matrix=fitz.Matrix(PW / p.rect.width, PH / p.rect.height), alpha=False)
        im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples).convert('L')
        if im.size != (PW, PH):
            im = im.resize((PW, PH), Image.LANCZOS)
        im.save(os.path.join(paths.WORK, 'analysis', 'deck_render', 'page_%03d.png' % (len(refs) + 1)))
        refs.append(np.asarray(im.resize((263, 200), Image.LANCZOS), dtype=np.float32))

    def corr(a, b):
        a = 255.0 - a
        b = 255.0 - b
        a = a - a.mean()
        b = b - b.mean()
        return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))

    out = os.path.join(paths.WORK, 'analysis', 'slide_matches.tsv')
    with open(out, 'w', encoding='utf-8') as h:
        h.write('state\trep_t\tbest_page\tcorr_best\tsecond_page\tcorr_second\n')
        for i, a in enumerate(state_imgs):
            scores = sorted(((corr(a, b), j + 1) for j, b in enumerate(refs)), reverse=True)
            best, second = scores[0], scores[1]
            h.write('%d\t%.3f\t%d\t%.4f\t%d\t%.4f\n' % (i, reps[i], best[1], best[0], second[1], second[0]))
            print('%3d t=%8.2f  best p%02d %.4f   second p%02d %.4f' %
                  (i, reps[i], best[1], best[0], second[1], second[0]), flush=True)


if __name__ == '__main__':
    main()
