"""Transcribe one Sheridan lecture with faster-whisper large-v3 on the local GPU.

usage: python asr.py <audio> <outprefix> [chunk_s]

Resumable: every finished chunk is appended to <outprefix>.jsonl/.srt, so a
crash (or OOM) never loses earlier work.  PyAV seek takes time_base units.
Default batch size 4 (6 GB card; 8 can OOM on long lectures).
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
BATCH = int(os.environ.get('BLK_BATCH', '4'))

# initial_prompt: terminology for homological mirror symmetry, Fukaya
# categories, and the quintic, so large-v3 stops mangling the core names.
HOT = (
    "Nick Sheridan, Maxim Kontsevich, Kenji Fukaya, Yong-Geun Oh, Hiroshi Ohta, "
    "Kaoru Ono, Paul Seidel, Mohammed Abouzaid, Tim Perutz, Alexander Givental, "
    "Vladimir Batyrev, Denis Auroux, Ivan Smith, Mark Gross, Bernd Siebert, "
    "Kai Behrend, Richard Thomas, Andrei Caldararu, Maximilian Schlichting, "
    "homological mirror symmetry, mirror symmetry, mirror quintic, Fermat quintic, "
    "quintic threefold, Calabi-Yau, Calabi-Yau threefold, Fano, hypersurface, "
    "toric variety, toric manifold, Landau-Ginzburg, Landau-Ginzburg model, "
    "symplectic manifold, symplectic form, symplectic cohomology, monotone, "
    "Lagrangian submanifold, Lagrangian, exact Lagrangian, special Lagrangian, "
    "Fukaya category, Fukaya algebra, A-infinity algebra, A-infinity category, "
    "A-infinity functor, curved A-infinity algebra, Maurer-Cartan, Maurer-Cartan element, "
    "bounding chain, bounding cochain, weak bounding cochain, curvature, unobstructed, "
    "Floer homology, Floer cohomology, Lagrangian Floer homology, Heegaard Floer, "
    "homological algebra, derived category, derived category of coherent sheaves, "
    "coherent sheaves, perfect complexes, matrix factorization, matrix factorizations, "
    "graded, Z-graded, Z/2-graded, shift, suspension, cohomology, homology, chain complex, "
    "Koszul, Koszul complex, Hochschild homology, Hochschild cohomology, cyclic, "
    "idempotent, split-generate, split-generator, generator, generation, essential image, "
    "full subcategory, triangulated category, pretriangulated, enhancement, dg category, "
    "A-infinity quotient, quotient, localization, localize, deformation, deformation theory, "
    "formal, Maurer-Cartan, obstruction, obstructed, disk, holomorphic disk, "
    "J-holomorphic curve, holomorphic curve, pseudoholomorphic, Gromov-Witten, "
    "Gromov-Witten invariants, open Gromov-Witten invariants, enumerative, curve count, "
    "genus, degree, degree d, rational curve, Novikov ring, Novikov field, valuation, "
    "tropical, pearl, necklace, anchor, anchoring, Maslov, Maslov index, grading, "
    "spin, spin structure, relatively spin, orientation, sign, B-model, A-model, "
    "state space, superpotential, potential, disk potential, symplectic form, "
    "quantum cohomology, quantum product, bulk deformation, bulk, Kodaira-Spencer, "
    "nilpotent, thick, thimble, Lefschetz fibration, Lefschetz thimble, Vanishing cycle, "
    "Seidel element, Dehn twist, Picard-Lefschetz, mirror map, period, Gauss-Manin, "
    "Hodge bundle, Hodge theory, variation of Hodge structure, Deligne-Mumford, "
    "orbifold, orbifold cohomology, quotient stack, blow-up, deformation, "
    "localization, equivariant, equivariant cohomology, torus, toric, Delzant, "
    "moment map, polytope, Newton polytope, fan, Batyrev, reflexive polytope, "
    "tropical manifold, analytic, non-archimedean, Novikov field, valuation ring, "
    "tropical geometry, wall-crossing, wall crossing, excess, intersection, "
    "self-intersection, transversality, equivariant, symplectomorphism, "
    "Hamiltonian, Hamiltonian diffeomorphism, fiber, cotangent bundle, "
    "cotangent, cotangent fiber, zero section, graph, diagonal, correspondence, "
    "Floer, Piunikhin-Salamon-Schwarz, PSS, isomorphism, quasi-isomorphism, "
    "homotopy equivalence, Maurer-Cartan"
)


def load_audio(path, sr=16000, start=0.0, dur=None):
    """Decode a media file (or a [start, start+dur) window) to mono float32."""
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
    print('model %s' % MODEL_DIR, flush=True)
    model = WhisperModel(MODEL_DIR, device='cuda', compute_type='float16')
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
