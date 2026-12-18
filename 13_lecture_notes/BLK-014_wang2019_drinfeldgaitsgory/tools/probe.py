"""Read-only visual probe: stream metadata + a handful of frames for human review.

No transcript is inferred from these frames.  Images are saved ONLY under the
gitignored _local/frames/probe/ and are never committed.

usage: python tools/probe.py [video] [t1,t2,...]
"""
import json, os, sys
import av
import paths


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(paths.MEDIA, paths.RAW_NAME + '.mp4')
    times = [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [10, 120, 600, 1200, 1800, 2400, 3000]
    out = os.path.join(paths.FRAMES, 'probe')
    os.makedirs(out, exist_ok=True)
    c = av.open(src)
    vs = c.streams.video[0]
    info = {'width': vs.codec_context.width, 'height': vs.codec_context.height,
            'fps': round(float(vs.average_rate), 4), 'video_seconds': round(float(vs.duration * vs.time_base), 3)}
    if c.streams.audio:
        a = c.streams.audio[0]
        info['audio'] = {'codec': a.codec_context.name, 'sample_rate': a.codec_context.sample_rate,
                         'channels': a.codec_context.channels,
                         'seconds': round(float(a.duration * a.time_base), 3)}
    print(json.dumps(info, ensure_ascii=False))
    made = []
    for t in times:
        if t >= info['video_seconds']:
            continue
        target = int(t / float(vs.time_base)) + int(vs.start_time or 0)
        c.seek(target, stream=vs, backward=True)
        for f in c.decode(vs):
            if f.pts is not None and float(f.pts * f.time_base) >= t - 0.01:
                p = os.path.join(out, 'p%02d_%06.1f.jpg' % (paths.PART, float(f.pts * f.time_base)))
                f.to_image().save(p, quality=88)
                made.append(p)
                break
    c.close()
    with open(os.path.join(out, 'probe_p%02d.json' % paths.PART), 'w', encoding='utf-8') as f:
        json.dump({'stream': info, 'times': times, 'files': [os.path.basename(x) for x in made]}, f, ensure_ascii=False, indent=1)
    for p in made:
        print(p)


if __name__ == '__main__':
    main()
