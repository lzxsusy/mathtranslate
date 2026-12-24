"""Transcribe BLK-017 (Yale p2, cid 37394317621, 7290 s) with faster-whisper large-v3, resumable per chunk. Local raw files keep the p01_v3 name.

Environment overrides:
  BLK_MODEL    local CTranslate2 model directory (paths.MODEL_DIR)
  BLK_DEVICE   cuda | cpu (default cuda)
  BLK_COMPUTE  float16 | int8 | ... (default float16 on cuda)
  BLK_BATCH    batched-inference batch size (default 2 for a 6 GB GPU)
  BLK_CHUNK    seconds per resumable chunk (default 1800)
  BLK_BEAM     beam size (default 5)
  BLK_AUDIO    optional explicit audio path (default _local/media/audio.m4s)
Outputs _local/asr/p01_v3.json, .jsonl and .srt. Checkpoints are rewritten
after every finished chunk, so a kill/OOM never discards earlier work.
"""
import json
import os
import sys
import time

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
try:
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass
import numpy as np
import av
import paths

DEVICE = os.environ.get('BLK_DEVICE', 'cuda')
COMPUTE = os.environ.get('BLK_COMPUTE') or ('float16' if DEVICE == 'cuda' else 'int8')
BATCH = int(os.environ.get('BLK_BATCH', '2'))
CHUNK = float(os.environ.get('BLK_CHUNK', '1800'))
BEAM = int(os.environ.get('BLK_BEAM', '5'))
MODEL = paths.MODEL_DIR

# Terminology prompt only conditions decoding; it is never published as ASR text.
PROMPT = ('Geometric Langlands program, geometric Langlands correspondence. Sam Raskin, Yale University. '
          'Reductive group, Langlands dual group, principal bundle, G-bundle, Bun G, moduli stack, '
          'local system, flat connection, Hecke operator, Hecke category, spherical Hecke algebra, '
          'affine Grassmannian, Satake equivalence, geometric Satake, perverse sheaf, D-module, coherent sheaf, '
          'automorphic form, automorphic sheaf, Hecke eigensheaf, Eisenstein series, cuspidal, constant term, '
          'function field, curve over finite field, Galois representation, Frobenius, trace formula, '
          'Drinfeld, Gaitsgory, Beilinson, Bernstein, Deligne, Laumon, geometric representation theory, '
          'representation of p-adic group, unramified, ramified, Levi subgroup, flag variety, highest weight, '
          'Verma module, Harish-Chandra, character sheaf, etcetera.')

def add_nvidia_dll_dirs():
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
            f.write('%d\n%s --> %s\n%s\n\n' % (i + 1, fmt(r['start']), fmt(r['end']), r['text']))
    with open(outpre + '.jsonl', 'w', encoding='utf-8') as f:
        for i, r in enumerate(rows):
            f.write(json.dumps({'i': i, 'start': r['start'], 'end': r['end'], 'text': r['text']}, ensure_ascii=False) + '\n')

def main():
    add_nvidia_dll_dirs()
    src = os.environ.get('BLK_AUDIO') or os.path.join(paths.MEDIA, 'audio.m4s')
    outpre = os.path.join(paths.ASR_DIR, paths.RAW_NAME + '_v3')
    from faster_whisper import WhisperModel, BatchedInferencePipeline
    t0 = time.time()
    model = WhisperModel(MODEL, device=DEVICE, compute_type=COMPUTE)
    print('model %s on %s/%s batch=%d loaded in %.1f s' % (MODEL, DEVICE, COMPUTE, BATCH, time.time() - t0), flush=True)
    container = av.open(src)
    total = float(container.duration) / 1e6
    audio_stream = container.streams.audio[0]
    if audio_stream.duration and audio_stream.time_base and audio_stream.duration != 9223372036854775807:
        total = float(audio_stream.duration * audio_stream.time_base)
    container.close()
    n_chunks = int(np.ceil(total / CHUNK))
    print('p01 audio %.2f s -> %d chunks of %.0f s' % (total, n_chunks, CHUNK), flush=True)
    rows, done = [], 0.0
    if os.path.exists(outpre + '.json'):
        rows = json.load(open(outpre + '.json', encoding='utf-8'))
        done = max([r['end'] for r in rows], default=0.0)
        print('resume: %d segs already up to %.2f s' % (len(rows), done), flush=True)
    pipe = BatchedInferencePipeline(model=model)
    for i in range(n_chunks):
        start = i * CHUNK
        if start + CHUNK <= done + 1:
            print('chunk %d/%d already complete, skip' % (i + 1, n_chunks), flush=True)
            continue
        t1 = time.time()
        audio = load_audio(src, start=start, dur=min(CHUNK, total - start) + 1.0)
        segs, info_w = pipe.transcribe(audio, language='en', beam_size=BEAM, vad_filter=True,
                                      vad_parameters=dict(min_silence_duration_ms=500),
                                      initial_prompt=PROMPT, condition_on_previous_text=False,
                                      word_timestamps=False, batch_size=BATCH)
        added = 0
        for s in segs:
            rows.append({'start': round(s.start + start, 2), 'end': round(s.end + start, 2), 'text': s.text.strip()})
            added += 1
        rows.sort(key=lambda r: r['start'])
        dump(rows, outpre)
        print('p01 chunk %d/%d %5.0f-%5.0f s +%d segs (%.0f s wall)' % (
            i + 1, n_chunks, start, min(start + CHUNK, total), added, time.time() - t1), flush=True)
        del audio
    print('DONE p01 %d segs -> %s.json/.srt/.jsonl' % (len(rows), outpre), flush=True)

if __name__ == '__main__':
    main()
