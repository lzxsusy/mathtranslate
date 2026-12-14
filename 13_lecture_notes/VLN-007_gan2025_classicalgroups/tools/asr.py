"""faster-whisper large-v3 转写（GPU）。逐段追加，崩了可断点续跑。

usage: python asr.py [video] [outprefix] [chunk_s]

产物只落 _local/asr/（PACM 权利口径：不出逐字稿、不发布 srt）。
注意：PyAV seek 的单位是 time_base 不是秒（BLK-001 坑 #1）。
"""
import json
import os
import sys
import time

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

import numpy as np
import av

import paths

BATCH = int(os.environ.get('VLN_BATCH', '4'))  # 6G 卡 large-v3 用 4 稳（BLK-002 坑 #18）

HOT = (
    "Wee Teck Gan, Tsinghua, YMSC, Hua Luogeng lecture, Langlands program, "
    "classical groups, general linear group, orthogonal group, symplectic group, "
    "unitary group, exceptional groups, simple Lie group, Dynkin diagram, "
    "local field, global field, p-adic, adeles, ring of adeles, diagonal embedding, "
    "irreducible representation, automorphic form, automorphic representation, "
    "cuspidal, Eisenstein series, discrete spectrum, continuous spectrum, "
    "modular form, Hecke operator, Galois representation, absolute Galois group, "
    "separable closure, Langlands dual group, L-parameter, L-packet, local Langlands, "
    "local reciprocity, global reciprocity, class field theory, quadratic reciprocity, "
    "L-function, epsilon factor, Weil group, Weil-Deligne group, Langlands group, "
    "A-parameter, algebraic automorphic representation, Harris-Taylor, Henniart, "
    "functoriality, functorial lifting, Jacquet-Langlands, quaternion algebra, "
    "theta correspondence, GSp4, Takeda, stable conjugacy, stable trace formula, "
    "endoscopy, endoscopic group, transfer factor, twisted endoscopy, "
    "Kottwitz, Shelstad, Arthur, Ngo Bao Chau, fundamental lemma, quasi-split, "
    "SO(2n+1), Sp(2n), GL(N), reductive group, character, distribution, "
    "conjugacy class, conjugacy over algebraic closure, vector space complement"
)


def load_audio(path, sr=16000, start=0.0, dur=None):
    container = av.open(path)
    stream = container.streams.audio[0]
    if start:
        container.seek(int(start / float(stream.time_base)), stream=stream,
                       backward=True)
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
    os.makedirs(os.path.dirname(outpre), exist_ok=True)
    json.dump(rows, open(outpre + '.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=0)
    with open(outpre + '.srt', 'w', encoding='utf-8') as f:
        for i, r in enumerate(rows):
            f.write('%d\n%s --> %s\n%s\n\n'
                    % (i + 1, fmt(r['start']), fmt(r['end']), r['text']))


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else paths.VIDEO
    outpre = sys.argv[2] if len(sys.argv) > 2 else paths.ASR_PREFIX
    chunk = float(sys.argv[3]) if len(sys.argv) > 3 else 1800.0

    from faster_whisper import WhisperModel
    t0 = time.time()
    device = os.environ.get('VLN_DEVICE', 'cuda')
    compute = os.environ.get('VLN_COMPUTE') or ('float16' if device == 'cuda' else 'int8')
    threads = int(os.environ.get('VLN_THREADS', '0')) or None
    beam = int(os.environ.get('VLN_BEAM', '5'))
    model = WhisperModel(paths.MODEL_DIR, device=device, compute_type=compute,
                         cpu_threads=threads or 0)
    print("model %s on %s/%s loaded in %.1f s" % (paths.MODEL_DIR, device, compute, time.time() - t0), flush=True)

    container = av.open(src)
    total = float(container.duration) / 1e6
    has_audio = len(container.streams.audio)
    container.close()
    if not has_audio:
        raise SystemExit('no audio stream')
    print('media %.1f s -> %d chunks of %.0f s'
          % (total, int(np.ceil(total / chunk)), chunk), flush=True)

    n_chunks = int(np.ceil(total / chunk))
    rows, done = [], 0.0
    if os.path.exists(outpre + '.json'):
        rows = json.load(open(outpre + '.json', encoding='utf-8'))
        done = max([r['end'] for r in rows], default=0.0)
        print('resume: %d segs already up to %.0f s' % (len(rows), done), flush=True)

    for i in range(n_chunks):
        start = i * chunk
        if start + chunk <= done + 1:
            print('chunk %d/%d (skip, done)' % (i + 1, n_chunks), flush=True)
            continue
        t1 = time.time()
        audio = load_audio(src, start=start,
                           dur=min(chunk, total - start) + 1.0)
        segs, info = model.transcribe(
            audio, language='en', beam_size=beam, vad_filter=True,
            initial_prompt=HOT, condition_on_previous_text=False,
            vad_parameters=dict(min_silence_duration_ms=400),
        )
        added = 0
        for s in segs:
            rows.append({'start': round(s.start + start, 2),
                         'end': round(s.end + start, 2),
                         'text': s.text.strip()})
            added += 1
        rows.sort(key=lambda r: r['start'])
        dump(rows, outpre)
        try:
            import torch
            torch.cuda.empty_cache()
        except Exception:
            pass
        print('chunk %d/%d  %5.0f-%5.0f s  +%d segs  (%.0f s wall)'
              % (i + 1, n_chunks, start, min(start + chunk, total), added,
                 time.time() - t1), flush=True)
    print('DONE %d segs -> %s.json/.srt' % (len(rows), outpre), flush=True)


if __name__ == '__main__':
    main()
