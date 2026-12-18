"""Transcribe VLN-016 (Binyong Sun) with faster-whisper large-v3, resumable per 1200 s chunk."""
import json, os, sys, time
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
try:
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass
import numpy as np
import av
import paths

MODEL = paths.MODEL_DIR if os.path.isdir(paths.MODEL_DIR) else 'large-v3'
CHUNK = float(os.environ.get('VLN_CHUNK', '1200'))
PROMPT = "Binyong Sun, Chinese Academy of Sciences, joint work with Jian-Shu Li. Low degree cohomologies of congruence groups. continuous cohomology, Lie algebra cohomology, relative Lie algebra cohomology, congruence subgroups, arithmetic groups, automorphic forms, automorphic representations, Franke's filtration, Franke filtration, induced representations, parabolic subgroup, Eisenstein series, Eisenstein cohomology, vanishing of cohomology, cohomological representations, cohomological automorphic representations, discrete series, tempered representations, residual spectrum, cuspidal spectrum, symmetric space, locally symmetric space, locally symmetric spaces, arithmetic locally symmetric spaces, SL_n, GL_n, SO_n, Sp_n, Levi subgroup, minimal parabolic, Borel subgroup, parabolic induction, standard representation, fundamental rank, deficiency, Galois cohomology, algebraic group, restriction of scalars, Weil group, real reductive group, semisimple Lie group, maximal compact subgroup, rank, Cartan subalgebra, Weyl group, infinitesimal character, Matsushima's formula, Borel-Serre compactification."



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
    page = int(sys.argv[1])
    add_nvidia_dll_dirs()
    src = os.path.join(paths.MEDIA, paths.RAW_NAME + '.mp4')
    outpre = os.path.join(paths.ASR_DIR, paths.RAW_NAME + '_v3')
    from faster_whisper import WhisperModel, BatchedInferencePipeline
    t0 = time.time()
    device = os.environ.get('VLN_DEVICE', 'cuda')
    compute = os.environ.get('VLN_COMPUTE') or ('float16' if device == 'cuda' else 'int8')
    beam = int(os.environ.get('VLN_BEAM', '5'))
    model = WhisperModel(MODEL, device=device, compute_type=compute)
    print('p%02d model %s on %s/%s loaded in %.1f s' % (page, MODEL, device, compute, time.time() - t0), flush=True)
    container = av.open(src)
    total = float(container.duration) / 1e6
    audio_stream = container.streams.audio[0]
    if audio_stream.duration and audio_stream.time_base and audio_stream.duration != 9223372036854775807:
        total = float(audio_stream.duration * audio_stream.time_base)
    container.close()
    n_chunks = int(np.ceil(total / CHUNK))
    print('p%02d media %.2f s -> %d chunks of %.0f s' % (page, total, n_chunks, CHUNK), flush=True)
    rows, done = [], 0.0
    if os.path.exists(outpre + '.json'):
        rows = json.load(open(outpre + '.json', encoding='utf-8'))
        done = max([r['end'] for r in rows], default=0.0)
        print('resume: %d segs already up to %.0f s' % (len(rows), done), flush=True)
    for i in range(n_chunks):
        start = i * CHUNK
        if start + CHUNK <= done + 1:
            continue
        t1 = time.time()
        audio = load_audio(src, start=start, dur=min(CHUNK, total - start) + 1.0)
        if os.environ.get('VLN_BATCHED', '1') == '1':
            pipe = BatchedInferencePipeline(model=model)
            segs, info_w = pipe.transcribe(audio, language='en', beam_size=beam, vad_filter=True,
                                          vad_parameters=dict(min_silence_duration_ms=500),
                                          initial_prompt=PROMPT, condition_on_previous_text=False,
                                          word_timestamps=False, batch_size=int(os.environ.get('VLN_BATCH', '8')))
        else:
            segs, info_w = model.transcribe(audio, language='en', beam_size=beam, vad_filter=False,
                                           initial_prompt=PROMPT, condition_on_previous_text=False,
                                           word_timestamps=False)
        added = 0
        for s in segs:
            rows.append({'start': round(s.start + start, 2), 'end': round(s.end + start, 2), 'text': s.text.strip()})
            added += 1
        rows.sort(key=lambda r: r['start'])
        dump(rows, outpre)
        print('p%02d chunk %d/%d %5.0f-%5.0f s +%d segs (%.0f s wall, %.2fx)' % (
            page, i + 1, n_chunks, start, min(start + CHUNK, total), added, time.time() - t1,
            (min(CHUNK, total - start)) / max(0.1, time.time() - t1)), flush=True)
    print('DONE p%02d %d segs -> %s.json/.srt/.jsonl' % (page, len(rows), outpre), flush=True)


if __name__ == '__main__':
    main()
