"""Grab one frame of the blackboard video at a given timestamp.

usage: BLK_PART=p01 python tools/frame_at.py <seconds> [out.png]

Default output: $BLK_WORK/gauge/frames/pNN/t<seconds>.png (never enters git).
Used to check blackboard formulas against the transcript.
"""
import os
import sys

import av

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402


def grab(t, out):
    container = av.open(paths.VIDEO)
    stream = container.streams.video[0]
    container.seek(int(t / float(stream.time_base)), stream=stream, backward=True)
    got = None
    for frame in container.decode(stream):
        tt = float(frame.pts * stream.time_base) if frame.pts is not None else 0.0
        if tt >= t:
            got = frame.to_image()
            break
    container.close()
    if got is None:
        raise SystemExit('no frame after %s s' % t)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    got.save(out)
    return out


def main():
    t = float(sys.argv[1])
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
        paths.FRAMES, 't%05d.png' % int(t))
    print(grab(t, out))


if __name__ == '__main__':
    main()
