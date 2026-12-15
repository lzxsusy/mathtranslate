"""等距抽帧（细节帧）：默认 24 张，落 _local/frames/detail/。

usage: python frames.py [video] [n]
"""
import os
import sys

import av

import paths


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else paths.VIDEO
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    outdir = os.path.join(paths.FRAMES, 'detail')
    os.makedirs(outdir, exist_ok=True)
    container = av.open(src)
    vs = container.streams.video[0]
    tb = float(vs.time_base)
    dur = float(container.duration) / 1e6
    print('duration %.1f s, %d frames' % (dur, n))
    for i in range(n):
        t = dur * (i + 0.5) / n
        container.seek(int(t / tb), stream=vs, backward=True)
        for frame in container.decode(vs):
            ts = float(frame.pts * tb)
            if ts + 1.0 < t:
                continue
            img = frame.to_image()
            if img.width > 1280:
                img = img.resize((1280, round(img.height * 1280 / img.width)))
            name = 't%05d.jpg' % int(ts)
            img.save(os.path.join(outdir, name), quality=88)
            print(name)
            break
    container.close()


if __name__ == '__main__':
    main()
