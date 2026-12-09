"""判形态：抽 8 帧（等距）到 _local/frames/probe/，并打印时长/分辨率。

usage: python probe.py [video]
"""
import os
import sys

import av

import paths


def grab(src, times, outdir):
    os.makedirs(outdir, exist_ok=True)
    container = av.open(src)
    vs = container.streams.video[0]
    tb = float(vs.time_base)
    print('video: %s %dx%d fps=%.2f frames=%s'
          % (vs.codec_context.name, vs.codec_context.width, vs.codec_context.height,
             float(vs.average_rate), vs.frames))
    dur = float(container.duration) / 1e6
    print('duration: %.1f s = %02d:%02d:%02d'
          % (dur, dur // 3600, (dur % 3600) // 60, dur % 60))
    for i, t in enumerate(times):
        container.seek(int(t / tb), stream=vs, backward=True)
        for frame in container.decode(vs):
            ts = float(frame.pts * tb)
            if ts + 1.0 < t:
                continue
            img = frame.to_image()
            # 缩到宽 1280，够看清幻灯片正文，又省 I/O
            if img.width > 1280:
                img = img.resize((1280, round(img.height * 1280 / img.width)))
            name = 'p%02d_t%05d.jpg' % (i, int(ts))
            img.save(os.path.join(outdir, name), quality=90)
            print(name)
            break
    container.close()
    return dur


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else paths.VIDEO
    dur = float(av.open(src).duration) / 1e6
    times = [dur * f for f in (0.02, 0.12, 0.25, 0.38, 0.5, 0.62, 0.75, 0.9)]
    grab(src, times, os.path.join(paths.FRAMES, 'probe'))


if __name__ == '__main__':
    main()
