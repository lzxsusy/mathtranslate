"""Transcribe the Raskin lecture with faster-whisper large-v3 on GPU, chunk by chunk.

usage: python asr.py <audio> <outprefix> [chunk_s]

Every chunk is transcribed and appended, so the .json/.srt on disk are always
complete up to the last finished chunk (a crash never loses earlier work).
Pitfall #1 from the elliott-2021-glkw pipeline: PyAV seek takes time_base units.
"""
import os
import sys
import json
import time

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

import numpy as np
import av

MODEL_DIR = os.environ.get('BLK_MODEL') or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '..', '_local', 'models', 'large-v3')

# batch_size 8 OOMs on a 6 GB card when a file needs many chunks: lower it with
# BLK_BATCH=4 (chunk 3/5 of the 2026 Hadamard p1 died with CUDA out of memory).
BATCH = int(os.environ.get('BLK_BATCH', '8'))

# initial_prompt: 100+ terms picked from the SY02-47 notes (§5.1-5.2) and the
# raskin_glc cards, so large-v3 stops writing "Hecker"/"eigensheaves" garbage.
HOT = (
    "Sam Raskin, Dennis Gaitsgory, Jacob Lurie, Nick Rozenblyum, Vladimir Drinfeld, "
    "Gerard Laumon, Laurent Lafforgue, Edward Frenkel, Kari Vilonen, Dima Arinkin, "
    "Alexander Beilinson, Joergen Andersen, Masoud Kamgarpour, Penghui Li, "
    "geometric Langlands, categorical geometric Langlands, classical Langlands, "
    "Hecke functor, Hecke operator, Hecke correspondence, Hecke modification, "
    "Hecke eigensheaf, eigensheaf, eigenvalue, Whittaker coefficient, Whittaker model, "
    "Casselman-Shalika, constant term, cuspidal, cusp form, Eisenstein series, "
    "perverse sheaf, lisse sheaf, local system, flat connection, D-module, "
    "de Rham, Betti, etale, ell-adic, exponential sheaf, Artin-Schreier, "
    "Fourier-Deligne transform, Fourier transform, coefficient functor, "
    "Satake, spherical, affine Grassmannian, loop group, Ran space, factorization, "
    "Bun G, Bun N, Bun T, Borel, parabolic, opposite Borel, semi-stable, stability, "
    "moduli stack, G-bundle, vector bundle, line bundle, Picard, Jacobian, "
    "Abel-Jacobi, symmetric power, symmetric group, divisor, genus, projective curve, "
    "Langlands dual group, G-vee, split reductive group, cocharacter, coweight, "
    "weight, dominant, highest weight, irreducible representation, symmetric power "
    "representation, tensor product, symmetric monoidal, DG category, derived category, "
    "IndCoh, QCoh, coherent, nilpotent, Nilp, quasi-coherent, compact object, "
    "colimit, adjoint, right adjoint, fully faithful, t-structure, t-exact, heart, "
    "presentable, smooth pullback, proper pushforward, compactly supported cohomology, "
    "cohomology, localisation, Kac-Moody, critical level, chiral, vertex algebra, "
    "Riemann-Hilbert, automorphic form, modular form, q-expansion, adeles, "
    "function field, one-form, Higgs bundle, Hitchin, geometric Satake, "
    "Arinkin-Gaitsgory, Drinfeld-Gaitsgory, Gaitsgory-Rozenblyum, Beraldo, "
    "second adjointness, generic rank, semi-simple, irreducible, dualising"
)


def load_audio(path, sr=16000, start=0.0, dur=None):
    """Decode a media file (or a [start, start+dur) window) to mono float32."""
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
    json.dump(rows, open(outpre + '.json', 'w', encoding='utf-8'),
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
    model = WhisperModel(MODEL_DIR, device='cuda', compute_type='float16')
    batch = BatchedInferencePipeline(model)
    print('model loaded in %.1f s' % (time.time() - t0), flush=True)

    container = av.open(src)
    total = float(container.duration) / 1e6
    container.close()
    print('audio %.1f s -> %.0f chunks of %.0f s'
          % (total, np.ceil(total / chunk), chunk), flush=True)

    n_chunks = int(np.ceil(total / chunk))
    # resume: keep whatever a previous (crashed) run already transcribed
    rows, done = [], 0.0
    if os.path.exists(outpre + '.json'):
        rows = json.load(open(outpre + '.json', encoding='utf-8'))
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
        try:
            import torch
            torch.cuda.empty_cache()
        except Exception:
            pass
        print('chunk %d/%d  %5.0f-%5.0f s  +%d segs  (%.0f s wall)'
              % (i + 1, n_chunks, start,
                 min(start + chunk, total), added, time.time() - t1), flush=True)
    print('DONE %d segs -> %s.json/.srt' % (len(rows), outpre), flush=True)


if __name__ == '__main__':
    main()
