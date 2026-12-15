"""Build a timestamped contact sheet of blackboard frames for one lecture.

usage: BLK_PART=p01 python tools/contact.py [interval_s=240] [cols=4]

Writes $BLK_WORK/gauge/frames/pNN/contact.png (internal use only, never in git).
"""
import os
import sys

import av
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402


def main():
    step = float(sys.argv[1]) if len(sys.argv) > 1 else 240.0
    cols = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    os.makedirs(paths.FRAMES, exist_ok=True)
    container = av.open(paths.VIDEO)
    stream = container.streams.video[0]
    total = float(container.duration) / 1e6
    times = [t for t in range(0, int(total), int(step))]
    frames = []
    for t in times:
        container.seek(int(t / float(stream.time_base)), stream=stream, backward=True)
        img = None
        for frame in container.decode(stream):
            tt = float(frame.pts * stream.time_base) if frame.pts is not None else 0.0
            if tt >= t:
                img = frame.to_image().convert('RGB')
                break
        if img is None:
            continue
        img = img.resize((426, 240))
        d = ImageDraw.Draw(img)
        label = '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)
        d.rectangle([0, 0, 78, 16], fill=(0, 0, 0))
        d.text((3, 3), label, fill=(255, 255, 0))
        img.save(os.path.join(paths.FRAMES, 't%05d.png' % t))
        frames.append(img)
    container.close()
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new('RGB', (426 * cols, 240 * rows), (20, 20, 20))
    for i, im in enumerate(frames):
        sheet.paste(im, ((i % cols) * 426, (i // cols) * 240))
    out = os.path.join(paths.FRAMES, 'contact.png')
    sheet.save(out)
    print(out, len(frames), 'frames', sheet.size)


if __name__ == '__main__':
    main()
