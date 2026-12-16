"""Transcribe one Ben-Zvi lecture with faster-whisper large-v3.

usage: BLK_PART=p01 python asr.py <audio> <outprefix> [chunk_s]

Environment:
  BLK_DEVICE   cuda | cpu   (default: cuda if available)
  BLK_COMPUTE  float16 | int8_float16 | int8 | float32
  BLK_BATCH    batched-inference batch size (default 4 on GPU, 8 on CPU)
  BLK_THREADS  cpu_threads for CPU inference (default 16)
  BLK_MODEL    model directory (see paths.py)

Resumable: every finished chunk is appended to <outprefix>.jsonl/.srt, so a
crash (or OOM) never loses earlier work.  PyAV seek takes time_base units.
"""
import json
import os
import sys
import time

import numpy as np
import av

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402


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
    for root in roots:
        for d in glob.glob(os.path.join(root, 'nvidia', '*', 'bin')):
            os.environ['PATH'] = d + os.pathsep + os.environ.get('PATH', '')
            try:
                os.add_dll_directory(d)
            except (AttributeError, OSError):
                pass


_add_cuda_dlls()

MODEL_DIR = paths.MODEL_DIR
DEVICE = os.environ.get('BLK_DEVICE', 'cuda')
COMPUTE = os.environ.get('BLK_COMPUTE', 'float16' if DEVICE == 'cuda' else 'int8')
BATCH = int(os.environ.get('BLK_BATCH', '4' if DEVICE == 'cuda' else '8'))
THREADS = int(os.environ.get('BLK_THREADS', '16'))

# initial_prompt: terminology of supersymmetric gauge theory, localization,
# instanton counting and gauge origami, so large-v3 stops mangling core names.
HOT = (
    "Isaac Newton Institute, David Ben-Zvi, The Langlands Program as Electric-Magnetic Duality. "
    "Geometric Langlands, automorphic forms, L-functions, periods, electric-magnetic duality, "
    "N=4 supersymmetric Yang-Mills, Kapustin-Witten, topological quantum field theory, "
    "Hitchin moduli space, Higgs bundles, Hecke operators, sheaves, Bun_G, LocSys, "
    "arithmetic topology, Mazur, Morishita, Kapranov, Reznikov, Kim, knots, three-manifolds, "
    "Spec Z, Galois representations, trace formula, Langlands duality, Sakellaridis, Venkatesh."
)


def load_audio(path, sr=16000, start=0.0, dur=None):
    """Decode a media file (or a [start, start+dur) window) to mono float32."""
    container = av.open(path)
    stream = container.streams.audio[0]
    if start:
        container.seek(int(start / float(stream.time_base)), stream=stream, backward=True)
    # Keep stereo and pick the louder channel.  The Bilibili 480p audio tracks
    # of this series are almost perfectly out of phase (L/R correlation ~ -0.98),
    # so the usual mono downmix cancels the speech.  Taking one channel fixes it.
    resampler = av.AudioResampler(format='flt', layout='stereo', rate=sr)
    chunks = []
    def take_mono(f):
        arr = f.to_ndarray()
        nch = f.layout.nb_channels
        if nch == 1:
            return arr.reshape(-1).astype(np.float32, copy=False)
        if f.format.is_planar:
            x = arr.reshape(nch, -1).T
        else:
            x = arr.reshape(-1, nch)
        rms = np.sqrt((x.astype(np.float64) ** 2).mean(axis=0))
        return x[:, int(np.argmax(rms))].astype(np.float32, copy=False)
    for frame in container.decode(stream):
        t = float(frame.pts * stream.time_base) if frame.pts is not None else 0.0
        if t < start:
            continue
        if dur is not None and t > start + dur:
            break
        for f in resampler.resample(frame):
            chunks.append(take_mono(f))
    for f in resampler.resample(None):
        chunks.append(take_mono(f))
    audio = np.concatenate(chunks) if chunks else np.zeros(0, dtype=np.float32)
    if dur is not None:
        audio = audio[:int(dur * sr)]
    return audio


def fmt(t):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return ('%02d:%02d:%06.3f' % (int(h), int(m), s)).replace('.', ',')


def dump(rows, outpre):
    json.dump(rows, open(outpre + '.jsonl', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=0)
    with open(outpre + '.srt', 'w', encoding='utf-8') as f:
        for i, r in enumerate(rows):
            f.write('%d\n%s --> %s\n%s\n\n'
                    % (i + 1, fmt(r['start']), fmt(r['end']), r['text']))


def main():
    src, outpre = sys.argv[1], sys.argv[2]
    chunk = float(sys.argv[3]) if len(sys.argv) > 3 else 1800.0

    from faster_whisper import WhisperModel, BatchedInferencePipeline
    t0 = time.time()
    print('model %s device=%s compute=%s batch=%d threads=%d'
          % (MODEL_DIR, DEVICE, COMPUTE, BATCH, THREADS), flush=True)
    kwargs = {}
    if DEVICE == 'cpu':
        kwargs['cpu_threads'] = THREADS
    model = WhisperModel(MODEL_DIR, device=DEVICE, compute_type=COMPUTE, **kwargs)
    batch = BatchedInferencePipeline(model)
    print('model loaded in %.1f s' % (time.time() - t0), flush=True)

    container = av.open(src)
    total = float(container.duration) / 1e6
    container.close()
    n_chunks = int(np.ceil(total / chunk))
    print('audio %.1f s -> %d chunks of %.0f s' % (total, n_chunks, chunk), flush=True)

    rows, done = [], 0.0
    if os.path.exists(outpre + '.jsonl'):
        rows = json.load(open(outpre + '.jsonl', encoding='utf-8'))
        done = max([r['end'] for r in rows], default=0.0)
        print('resume: %d segs already up to %.0f s' % (len(rows), done), flush=True)

    for i in range(n_chunks):
        start = i * chunk
        if start + chunk <= done + 1:
            print('chunk %d/%d  %5.0f-%5.0f s  (skip, already done)'
                  % (i + 1, n_chunks, start, min(start + chunk, total)), flush=True)
            continue
        t1 = time.time()
        audio = load_audio(src, start=start, dur=chunk)
        segs, info = batch.transcribe(
            audio, batch_size=BATCH, language='en', beam_size=5, vad_filter=True,
            initial_prompt=HOT,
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
        print('chunk %d/%d  %5.0f-%5.0f s  +%d segs  (%.0f s wall)'
              % (i + 1, n_chunks, start, min(start + chunk, total), added, time.time() - t1), flush=True)
    print('DONE %d segs -> %s.jsonl/.srt' % (len(rows), outpre), flush=True)


if __name__ == '__main__':
    main()
