"""Grab one blackboard still for the Markdown notes (committed under notes/figures/).

usage: BLK_PART=p01 python tools/notes_fig.py <seconds> <name> [top|bottom|full]

The Bilibili recording is 852x480 with two stacked boards: the upper board is
roughly y=0..232 and the lower board y=232..458.  `top`/`bottom` crop one board
and upscale 2x for readability; `full` keeps the complete frame.  Output goes to
notes/figures/<name>.jpg (committed) — only a handful of key frames per lecture,
each cited by timestamp in the note and in the README.
"""
import os
import sys

import av
from PIL import Image, ImageEnhance

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402


def grab(t, out, board):
    container = av.open(paths.VIDEO)
    stream = container.streams.video[0]
    container.seek(int(t / float(stream.time_base)), stream=stream, backward=True)
    got = None
    for frame in container.decode(stream):
        tt = float(frame.pts * stream.time_base) if frame.pts is not None else 0.0
        if tt >= t:
            got = frame.to_image().convert('RGB')
            break
    container.close()
    if got is None:
        raise SystemExit('no frame after %s s' % t)
    w, h = got.size
    if board == 'top':
        got = got.crop((0, 0, w, int(h * 0.50)))
    elif board == 'bottom':
        got = got.crop((0, int(h * 0.48), w, int(h * 0.96)))
    if board != 'full':
        got = got.resize((w * 2, got.size[1] * 2), Image.LANCZOS)
    got = ImageEnhance.Contrast(got).enhance(1.15)
    got = ImageEnhance.Sharpness(got).enhance(1.3)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    got.save(out, quality=90)
    return out


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    t = float(sys.argv[1])
    name = sys.argv[2]
    board = sys.argv[3] if len(sys.argv) > 3 else 'top'
    if board not in ('top', 'bottom', 'full'):
        raise SystemExit('board must be top|bottom|full')
    out = os.path.join(paths.BLK, 'notes', 'figures', name + '.jpg')
    print(grab(t, out, board))


if __name__ == '__main__':
    main()
