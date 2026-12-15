"""Transcribe one Nekrasov lecture with faster-whisper large-v3.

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
    "BIMSA Beijing Institute of Mathematical Sciences and Applications, integrable many-body systems, "
    "Calogero-Moser system, Calogero-Moser, elliptic Calogero-Moser, rational Calogero-Moser, trigonometric Calogero-Moser, "
    "Ruijsenaars-Schneider model, Ruijsenaars-Schneider, Toda lattice, Toda system, periodic Toda, affine Toda, "
    "Gaudin model, Gaudin system, spin chain, XXX spin chain, XXZ spin chain, Heisenberg spin chain, "
    "Bethe ansatz, Bethe equation, Bethe roots, algebraic Bethe ansatz, coordinate Bethe ansatz, "
    "Lax matrix, Lax pair, spectral curve, spectral data, Baker-Akhiezer function, Hitchin system, "
    "quantum integrability, classical integrability, integrable system, Hamiltonian reduction, symplectic reduction, "
    "Seiberg-Witten curve, Seiberg-Witten, prepotential, Coulomb branch, moduli space, "
    "four-dimensional N=2, five-dimensional, three-dimensional, two-dimensional, "
    "hyperkahler, quiver variety, symplectic quotient, moment map, "
    "Whitham hierarchy, Whitham, isomonodromic, Painleve, conformal block, Virasoro, W-algebra, "
    "Toda field theory, Liouville, Macdonald polynomial, Jack polynomial, Schur function, "
    "elliptic function, theta function, Weierstrass, Jacobi, Eisenstein, modular, "
    "localization, Nekrasov partition function, Omega background, instanton, "
    "Donaldson-Thomas, Gromov-Witten, topological string, Calabi-Yau, "
    "quantum mechanics, harmonic oscillator, Calogero, Moser, Ruijsenaars, Schneider, Olshanetsky, Perelomov, "
    "Hitchin, Hitchin fibration, integrable hierarchy, KdV, KP, Toda hierarchy, "
    "surface defect, line defect, Wilson loop, loop operator, heavy quark, quark, "
    "S-duality, mirror symmetry, Seiberg duality, AGT correspondence, "
    "Nekrasov, Shatashvili, Gaiotto, Witten, Seiberg, Pestun, Okounkov, Nekrasov-Okounkov, "
    "Bethe/gauge correspondence, Bethe/gauge, quantum cohomology, quiver, "
    "Whittaker, Kac-Moody, affine Lie algebra, Yangian, quantum affine algebra, "
    "semiclassical, Planck constant, quantization, quantum counterpart, "
    "symmetric product, symmetric power, Hilbert scheme, instanton moduli, "
    "elliptic curve, genus one, torus, punctured torus, Riemann surface, "
    "gluon, monopole, dyon, hypermultiplet, vector multiplet, chiral multiplet, superfield, "
    "Born-Oppenheimer, Born, Oppenheimer, adiabatic, WKB, "
    "affine, trigonometric, rational, elliptic, relativistic, nonrelativistic, "
    "Nikita Nekrasov, supersymmetric gauge theories, supersymmetry, gauge theory, "
    "localization, equivariant localization, instanton counting, instantons, "
    "moduli space of instantons, ADHM construction, ADHM data, quiver gauge theory, "
    "quiver diagram, hypermultiplet, vector multiplet, chiral multiplet, squashed sphere, "
    "Omega background, Nekrasov partition function, Seiberg-Witten, Seiberg-Witten curve, "
    "prepotential, Donaldson-Thomas invariants, Gromov-Witten invariants, "
    "Calabi-Yau threefold, geometric engineering, gauge origami, qq-character, "
    "quantum toroidal algebra, W-algebra, Bethe ansatz, partitions, Young diagrams, "
    "fixed point formula, Atiyah-Bott, localization formula, equivariant cohomology, "
    "characteristic classes, Chern class, Euler class, tangent space, normal bundle, "
    "superpotential, BPS states, BPS quiver, wall crossing, integrable systems, "
    "cohomological Hall algebra, stable envelope, Maulik-Okounkov, quantum cohomology, "
    "six-dimensional gauge theory, five-dimensional gauge theory, four-dimensional gauge theory, "
    "compactification, defects, surface defects, line defects, instanton moduli space, "
    "framed instantons, U(1), SU(2), SU(N), gauge group, flavor symmetry, "
    "topological string, topological vertex, McKay correspondence, orbifold, "
    "Hilbert scheme, moduli of points, framed sheaves, torsion free sheaves, "
    "coherent sheaves, derived category, localization in equivariant K-theory, "
    "K-theoretic instanton counting, refined topological string, motivic invariants, "
    "degree, genus, curve counting, local Calabi-Yau, twisted supersymmetry, "
    "topological twist, supersymmetric localization, superspace, superfield, "
    "partition function, correlation function, expectation value, path integral, "
    "Feynman diagram, Feynman integral, matrix model, matrix integral, "
    "Coulomb branch, Higgs branch, moduli space, quaternionic, hyperkähler, "
    "N equals two, N equals one, N equals four, two-dimensional, four-dimensional, "
    "five-dimensional, six-dimensional, ten-dimensional, string theory, M-theory, "
    "D-branes, D3-branes, D4-branes, NS5-branes, M5-branes, brane, branes, "
    "orientifold, instanton partition function, Nekrasov-Shatashvili, Pestun, "
    "Losev, Moore, Nekrasov-Okounkov, Alday-Gaiotto-Tachikawa, AGT correspondence, "
    "Alday, Gaiotto, Tachikawa, Witten, Gromov, Witten, Atiyah, Bott, Duistermaat, Heckman, "
    "Okounkov, Maulik, Schiffmann, Vafa, Ooguri, Vafa-Witten, Donaldson, Thomas, "
    "Kontsevich, Soibelman, Givental, Kapustin, Seiberg, Nekrasov, Shatashvili, "
    "Gaiotto, Moore, Neitzke, Nakajima, Yoshioka, Goettsche, Kool, Shende, "
    "gauge origami, origami, quiver variety, Nakajima quiver variety, "
    "Hilbert series, plethystic, plethystic exponential, symmetric product, "
    "symmetric algebra, symmetric function, Schur function, Macdonald polynomial, "
    "Jack polynomial, Selberg integral, Dotsenko-Fateev, conformal block, "
    "Virasoro, W_N, Toda field theory, Liouville, Chern-Simons, "
    "cohomology, equivariant, torus, fixed points, weights, characters, "
    "instanton, anti-instanton, zero modes, fermion, boson, Grassmann, "
    "supersymmetric quantum mechanics, supersymmetric sigma model, "
    "holomorphic, antiholomorphic, chiral ring, chiral algebra, "
    "F-theory, type IIA, type IIB, heterotic, compactification, "
    "Seiberg duality, S-duality, mirror symmetry, homological mirror symmetry, "
    "topological vertex, Donaldson-Thomas partition function, "
    "refined Donaldson-Thomas, motivic Donaldson-Thomas, quiver with potential, "
    "stability condition, Bridgeland stability, wall-crossing formula, "
    "quantum dilogarithm, pentagon relation, cluster algebra, "
    "Toda, affine Lie algebra, Kac-Moody, quantum affine algebra, "
    "Yangian, R-matrix, transfer matrix, integrable lattice model, "
    "XXX spin chain, spin chain, Baxter equation, spectral curve, "
    "Bethe equations, Bethe roots, eigenvalue, eigenvector, diagonalization, "
    "Hamiltonian, Seiberg-Witten differential, period, elliptic curve, "
    "modular form, Eisenstein series, Jacobi theta function, "
    "elliptic genus, topological string partition function, "
    "holomorphic anomaly, Gopakumar-Vafa, BPS numbers, "
    "magnetic monopole, dyon, hypermultiplet, vector, "
    "nonabelian, abelian, non-Abelian, Coulomb, Higgs, mixed branch, "
    "instanton counting, framed quiver, handsaw quiver, spiked instanton, "
    "origami, gauge origami, renormalization, beta function, "
    "gravitational, string, K-theory, cohomology, homology, "
    "M-theory, Calabi-Yau, conifold, resolved conifold, "
    "local P2, local CP2, local P1, local Fano, Fano, "
    "Hilbert scheme of points, punctual Hilbert scheme, "
    "HOMFLY, knot homology, colored HOMFLY, "
    "Wilson loop, 't Hooft loop, surface operator, line operator, "
    "Ramond, Neveu-Schwarz, superconformal, superconformal index, "
    "ellipsoid, hemisphere, hemisphere partition function, "
    "Vafa-Witten theory, Kapustin-Witten, Khovanov, "
    "5d N=1, 4d N=2, 3d N=2, 2d N=(2,2), 1d N=4, "
    "U(1) instanton, SU(2) instanton, SU(N) instanton, "
    "ADHM equations, moment map, hyperkähler quotient, symplectic quotient, "
    "GIT quotient, stable points, stability, "
    "torification, localization, Jeffrey-Kirwan, "
    "supersymmetric Yang-Mills, super Yang-Mills, "
    "Omega-deformation, equivariant integration, "
    "divisor, intersection number, local curve, rational curve"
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
