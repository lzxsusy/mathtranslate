"""Transcribe the VLN-015 talk with faster-whisper large-v3, resumable.

The public DASH audio is read directly through PyAV.  Raw drafts stay under
_local/asr/ and are never committed as-is; the published corpus keeps a
clearly labelled raw-ASR column alongside corrected English and Chinese.

usage:
  VLN_MODEL=<large-v3 directory> python tools/asr.py [chunk_s]

Environment: VLN_DEVICE (cuda), VLN_COMPUTE (float16), VLN_BEAM (5),
VLN_BATCH (4), VLN_LANG (en), VLN_VAD (0).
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

BATCH = int(os.environ.get('VLN_BATCH', '4'))
LANG = os.environ.get('VLN_LANG', 'en')
VAD = os.environ.get('VLN_VAD', '0') == '1'


def add_nvidia_dll_dirs():
    """Make wheel-bundled cuBLAS/cuDNN DLLs visible to CTranslate2 on Windows."""
    if os.name != 'nt':
        return
    import site
    roots = list(site.getsitepackages())
    user = site.getusersitepackages()
    if user:
        roots.append(user)
    for root in roots:
        ndir = os.path.join(root, 'nvidia')
        if not os.path.isdir(ndir):
            continue
        for name in os.listdir(ndir):
            bindir = os.path.join(ndir, name, 'bin')
            if os.path.isdir(bindir):
                os.environ['PATH'] = bindir + os.pathsep + os.environ.get('PATH', '')
                try:
                    os.add_dll_directory(bindir)
                except OSError:
                    pass


add_nvidia_dll_dirs()

HOT = (
    "Gregory Moore, Rutgers University, IAS, November 30 2026. "
    "Topological Sector of the Gauged WZW Model. "
    "gauged Wess-Zumino-Witten model, GKO coset, Goddard-Kent-Olive, modular tensor category, "
    "conformal field theory, Hilbert space, partition function, Frobenius algebra, "
    "commutative Frobenius algebra, symmetric tensor category, topological field theory, "
    "Wilson loop, Wilson line, selection rule, simple current, center of group, "
    "level k, affine Lie algebra, weight lattice, integrable representation, "
    "Verlinde formula, fusion rules, S-matrix, F-symbols, anomaly, spin Chern-Simons, "
    "Drinfeld center, End(B), boundary state, Ishibashi state, orbifold, "
    "Kazhdan-Lusztig, modular invariant, ribbon category, trace, quantum dimensions. "
)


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
    os.makedirs(os.path.dirname(outpre), exist_ok=True)
    with open(outpre + '.json', 'w', encoding='utf-8') as f:
        json.dump(rows, f, ensure_ascii=False, indent=0)
    with open(outpre + '.srt', 'w', encoding='utf-8') as f:
        for i, r in enumerate(rows):
            f.write('%d\n%s --> %s\n%s\n\n'
                    % (i + 1, fmt(r['start']), fmt(r['end']), r['text']))


def main():
    chunk = float(sys.argv[1]) if len(sys.argv) > 1 else float(os.environ.get('VLN_CHUNK', '1800'))
    src = os.path.join(paths.MEDIA, 'audio.m4s')
    outpre = os.path.join(paths.ASR_DIR, 'v3')

    from faster_whisper import WhisperModel
    t0 = time.time()
    device = os.environ.get('VLN_DEVICE', 'cuda')
    compute = os.environ.get('VLN_COMPUTE') or ('float16' if device == 'cuda' else 'int8')
    threads = int(os.environ.get('VLN_THREADS', '0')) or None
    beam = int(os.environ.get('VLN_BEAM', '5'))
    model_path = paths.MODEL_DIR if os.path.isdir(paths.MODEL_DIR) else 'large-v3'
    model = WhisperModel(model_path, device=device, compute_type=compute,
                         cpu_threads=threads or 0)
    print('model %s on %s/%s loaded in %.1f s'
          % (model_path, device, compute, time.time() - t0), flush=True)

    container = av.open(src)
    total = float(container.duration) / 1e6
    if not container.streams.audio:
        raise SystemExit('no audio stream')
    container.close()
    n_chunks = int(np.ceil(total / chunk))
    print('media %.2f s -> %d chunks of %.0f s' % (total, n_chunks, chunk), flush=True)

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
        audio = load_audio(src, start=start, dur=min(chunk, total - start) + 1.0)
        segs, info_w = model.transcribe(
            audio, language=LANG, beam_size=beam, vad_filter=VAD,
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
        print('chunk %d/%d  %5.0f-%5.0f s  +%d segs  (%.0f s wall)'
              % (i + 1, n_chunks, start, min(start + chunk, total), added,
                 time.time() - t1), flush=True)
    print('DONE %d segs -> %s.json/.srt' % (len(rows), outpre), flush=True)


if __name__ == '__main__':
    main()
