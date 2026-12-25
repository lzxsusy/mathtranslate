# -*- coding: utf-8 -*-
"""Transcribe the lecture audio with faster-whisper large-v3 on the local GPU.

usage: python asr.py [audio] [outprefix] [chunk_s]

Resumable: every finished chunk is appended to <outprefix>.json/.srt, so a crash
(or a card that runs out of VRAM) never loses earlier work.  Pitfall copied from
BLK-002: PyAV seek takes time_base units, and batch size 8 OOMs on 6 GB — the
default here is KIT_BATCH=4.

The transcript is **internal only** (rights: no verbatim publication); it is used
to calibrate terminology and to justify [t=] anchors in the Chinese notes.
"""
import json
import os
import sys
import time

import numpy as np
import av

import paths


def _add_cuda_dlls():
    """cublas64_12.dll / cudnn_*.dll ship inside the nvidia-* wheels on Windows."""
    import glob
    import site
    import sysconfig

    roots = []
    for key in ('purelib', 'platlib'):
        try:
            roots.append(sysconfig.get_paths()[key])
        except Exception:
            pass
    try:
        roots.extend(site.getsitepackages())
    except Exception:
        pass
    try:
        roots.append(site.getusersitepackages())
    except Exception:
        pass
    for root in roots:
        for d in glob.glob(os.path.join(root, 'nvidia', '*', 'bin')):
            os.environ['PATH'] = d + os.pathsep + os.environ.get('PATH', '')
            try:
                os.add_dll_directory(d)
            except (AttributeError, OSError):
                pass


_add_cuda_dlls()


def load_audio(path, sr=16000, start=0.0, dur=None):
    container = av.open(path)
    stream = container.streams.audio[0]
    if start:
        container.seek(int(start / float(stream.time_base)), stream=stream, backward=True)
    resampler = av.AudioResampler(format='flt', layout='mono', rate=sr)
    chunks = []
    for frame in container.decode(stream):
        t = float(frame.pts * stream.time_base) if frame.pts is not None else 0.0
        if t < start:
            continue
        if dur is not None and t > start + dur:
            break
        for f in resampler.resample(frame):
            chunks.append(np.frombuffer(f.to_ndarray(), dtype=np.float32).reshape(-1))
    for f in resampler.resample(None):
        chunks.append(np.frombuffer(f.to_ndarray(), dtype=np.float32).reshape(-1))
    audio = np.concatenate(chunks) if chunks else np.zeros(0, dtype=np.float32)
    if dur is not None:
        audio = audio[:int(dur * sr)]
    return audio


def fmt(t):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return ('%02d:%02d:%06.3f' % (int(h), int(m), s)).replace('.', ',')


def dump(rows, outpre):
    json.dump(rows, open(outpre + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    with open(outpre + '.srt', 'w', encoding='utf-8') as f:
        for i, r in enumerate(rows):
            f.write('%d\n%s --> %s\n%s\n\n' % (i + 1, fmt(r['start']), fmt(r['end']), r['text']))


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(paths.LOCAL, 'audio.m4b')
    outpre = sys.argv[2] if len(sys.argv) > 2 else os.path.join(paths.SOURCE, 'asr')
    chunk = float(sys.argv[3]) if len(sys.argv) > 3 else 1800.0

    from faster_whisper import WhisperModel, BatchedInferencePipeline
    t0 = time.time()
    model = WhisperModel(paths.MODEL, device='cuda', compute_type='float16')
    pipe = BatchedInferencePipeline(model)
    print('model %s loaded in %.1f s' % (paths.MODEL, time.time() - t0), flush=True)

    container = av.open(src)
    total = float(container.duration) / 1e6
    container.close()
    n_chunks = int(np.ceil(total / chunk))
    print('audio %.1f s -> %d chunks of %.0f s' % (total, n_chunks, chunk), flush=True)

    rows, done = [], 0.0
    if os.path.exists(outpre + '.json'):
        rows = json.load(open(outpre + '.json', encoding='utf-8'))
        done = max([r['end'] for r in rows], default=0.0)
        print('resume: %d segs up to %.0f s' % (len(rows), done), flush=True)

    for i in range(n_chunks):
        start = i * chunk
        if start + chunk <= done + 1:
            continue
        audio = load_audio(src, start=start, dur=chunk)
        if audio.size == 0:
            continue
        segs, _ = pipe.transcribe(audio, batch_size=paths.BATCH, language='en',
                                  vad_filter=True, condition_on_previous_text=False)
        for seg in segs:
            rows.append({'start': round(start + seg.start, 2),
                         'end': round(start + seg.end, 2),
                         'text': seg.text.strip()})
        rows.sort(key=lambda r: r['start'])
        dump(rows, outpre)
        print('chunk %d/%d %.0f-%.0f s  segs=%d  t=%.0f s'
              % (i + 1, n_chunks, start, min(start + chunk, total), len(rows),
                 time.time() - t0), flush=True)

    print('done: %d segments, %.0f s' % (len(rows), rows[-1]['end'] if rows else 0))


if __name__ == '__main__':
    main()
