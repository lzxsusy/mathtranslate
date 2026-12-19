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

BATCH = int(os.environ.get('VLN_BATCH', '4'))
LANG = os.environ.get('VLN_LANG', 'en')
VAD = os.environ.get('VLN_VAD', '0') == '1'  # 6G 卡 large-v3 用 4 稳（BLK-002 坑 #18）


def add_nvidia_dll_dirs():
    """Expose cublas/cudnn DLLs shipped inside the nvidia-* wheels on Windows."""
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


HOT = (
    "Lin Chen, Tsinghua, YMSC, Introduction to Geometric Langlands Theory, "
    "geometric Langlands correspondence, geometric class field theory, "
    "algebraic curve, smooth projective curve, finite field, function field, "
    "ramification, ramified cover, local system, rank one local system, "
    "fundamental group, etale fundamental group, topological fundamental group, "
    "abelian fundamental group, abelianization, Picard scheme, Picard variety, Jacobian, "
    "degree, line bundle, divisor, class group, Artin reciprocity, class field theory, "
    "Frobenius, geometric Frobenius, Weil group, Galois group, algebraic closure, separable closure, "
    "quotient stack, prestack, algebraic stack, groupoid, fiber product, atlas, "
    "Bun_G, Bun_GL_n, vector bundle, principal bundle, G-torsor, G-bundle, moduli space, "
    "Hecke correspondence, Hecke operator, Hecke eigensheaf, spherical Hecke algebra, "
    "Satake isomorphism, geometric Satake, affine Grassmannian, loop group, "
    "local field, local ring, complete local ring, Laurent series, formal disk, punctured disk, "
    "residue field, generic point, special fiber, generic fiber, adele, adelic, "
    "reductive group, semisimple group, Borel subgroup, maximal torus, parabolic, "
    "Langlands dual group, coweight, dominant coweight, weight, character, "
    "sheaf, constructible sheaf, perverse sheaf, derived category, "
    "Fourier transform, Whittaker model, Whittaker coefficient, Laumon, Higgs bundle, "
    "scheme, representable, stabilizer, automorphism, connected, quasi-compact, "
    "connected component, open immersion, closed immersion, smooth morphism, faithfully flat, "
    "fppf, etale, descent, stackification, coarse moduli space, representability"
    ", Grothendieck sheaf-function correspondence, trace of Frobenius, multiplicative local system, "
    "Lang isogeny, Lang map, Abel-Jacobi map, symmetric power, effective divisor, projective bundle, "
    "global sections, quasi-compact, locally of finite type, affine diagonal, representable by algebraic space, "
    "pseudo-functor, fibered category, Cartesian fibration, cover, sieve, groupoid object, internal groupoid, "
    "satellite, six functors, smooth base change, proper base change, Grothendieck trace formula, "
    "Birkhoff decomposition, loop group, parahoric, Iwahori, minuscule, Schubert cell, closure order, "
    "torsion sheaf, torsion-free sheaf, compactified modification, moduli of torsion sheaves, "
    "highest weight, standard representation, exterior power, symmetric power, alternating projection, "
    "Weil representation, Frobenius eigenvalues, Satake parameter, spherical function, convolution"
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

    add_nvidia_dll_dirs()
    from faster_whisper import WhisperModel
    t0 = time.time()
    device = os.environ.get('VLN_DEVICE', 'cuda')
    compute = os.environ.get('VLN_COMPUTE') or ('float16' if device == 'cuda' else 'int8')
    threads = int(os.environ.get('VLN_THREADS', '0')) or None
    beam = int(os.environ.get('VLN_BEAM', '5'))
    model = WhisperModel(paths.MODEL, device=device, compute_type=compute,
                         cpu_threads=threads or 0)
    print("model %s on %s/%s loaded in %.1f s" % (paths.MODEL, device, compute, time.time() - t0), flush=True)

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
