"""Extract candidate blackboard frames for the listening notes.

usage: python extract_note_frames.py [p01 ...]

Reads the aligned transcript to pick candidate timestamps (section midpoints +
moments where the speaker says draw/picture/diagram/...), decodes the local
video with PyAV, and writes PNGs to _local/notes_frames/pXX/tHHMMSS.png plus a
manifest.json.  Nothing here enters git; the note author copies the chosen 2-4
frames into notes/pXX/figures/.
"""
import json
import os
import re
import sys

import av

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

DRAW_RE = re.compile(
    r'\b(draw|drawing|picture|diagram|figure|sketch|cartoon|blob|imagine|'
    r'this picture|like this|looks like|on the board|on the blackboard|'
    r'here we have|here is a|graph)\b', re.I)


def hms(t):
    t = int(t)
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def key(t):
    return 't%06d' % int(round(t))


def extract(video, outdir, t):
    out = os.path.join(outdir, key(t) + '.png')
    if os.path.exists(out):
        return out
    c = av.open(video)
    s = c.streams.video[0]
    # container.seek without stream= takes AV_TIME_BASE (microseconds)
    c.seek(int(t * av.time_base))
    img = None
    for frame in c.decode(video=0):
        if frame.pts is not None and float(frame.pts * s.time_base) < t - 2.0:
            continue
        img = frame.to_image()
        break
    c.close()
    if img is None:
        return None
    img.save(out)
    return out


def main():
    parts = sys.argv[1:] or ['p%02d' % i for i in range(1, 12)]
    for part in parts:
        base = os.path.join(paths.BLK, 'source', part)
        align = [json.loads(l) for l in open(os.path.join(base, 'BLK-003_%s_alignment.jsonl' % part), encoding='utf-8') if l.strip()]
        spec = json.load(open(os.path.join(base, 'BLK-003_%s_sections.json' % part), encoding='utf-8'))
        bysec = {s['code']: [] for s in spec['sections']}
        for r in align:
            bysec.setdefault(r['section'], []).append(r)
        cands = []
        for s in spec['sections']:
            rows = bysec.get(s['code'], [])
            if not rows:
                continue
            for frac in (0.45, 0.85):
                r = rows[min(len(rows) - 1, int(len(rows) * frac))]
                cands.append((r['t0'] + min(20.0, (r['t1'] - r['t0']) * 0.5), s['code'], s['title'], 'section'))
        for r in align:
            if DRAW_RE.search(r['en']):
                cands.append((r['t0'] + min(25.0, (r['t1'] - r['t0']) * 0.6), r['section'], '', 'draw'))
        # de-dup by 20 s, keep at most 14
        cands.sort(key=lambda x: x[0])
        picked = []
        for t, sec, title, why in cands:
            if any(abs(t - q[0]) < 20 for q in picked):
                continue
            picked.append((t, sec, title, why))
        if len(picked) > 14:
            # keep evenly spaced subset
            idx = [round(i * (len(picked) - 1) / 13) for i in range(14)]
            picked = [picked[i] for i in sorted(set(idx))]
        video = os.path.join(paths.WORK, 'hms', 'video', part + '.m4s')
        outdir = os.path.join(paths.WORK, 'notes_frames', part)
        os.makedirs(outdir, exist_ok=True)
        manifest = []
        for t, sec, title, why in picked:
            p = extract(video, outdir, t)
            if p:
                manifest.append({'time': round(t, 1), 'time_str': hms(t), 'section': sec,
                                 'title': title, 'why': why,
                                 'file': os.path.relpath(p, paths.BLK).replace('\\', '/')})
        json.dump(manifest, open(os.path.join(outdir, 'manifest.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)
        print(part, len(manifest), 'frames ->', outdir)


if __name__ == '__main__':
    main()
