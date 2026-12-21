"""Chinese lecture ASR with faster-whisper large-v3 (CUDA float16).

Usage (from the entry directory):
    python tools/asr.py p01 [chunk_s]
    python tools/asr.py p02 [chunk_s]

Raw ASR and SRT live only under _local/asr/ and are gitignored.  They are
drafts, not the published text: the reviewed corpus is built separately.
Sequential greedy decoding writes each segment directly to a live JSONL and
to stdout as soon as it is produced; completed chunks are saved as JSON/SRT.
On this 6 GB laptop GPU, batched decoding was much slower, and the default
six-temperature fallback could pause for minutes on one noisy window.  The
default here is therefore single-pass temperature 0; an operator may override
VLN_FALLBACK=1 when using a faster GPU.  VLN_MODEL may point to a local
CTranslate2 large-v3 directory; no personal path is committed.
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

LANG = os.environ.get('VLN_LANG', 'zh')
BATCH = int(os.environ.get('VLN_BATCH', '4'))
BEAM = int(os.environ.get('VLN_BEAM', '5'))
VAD = os.environ.get('VLN_VAD', '1') == '1'
# Spelling hints only.  The prompt does not supply any sentence or answer.
HOT = (
    '南京大学本科生论坛教师系列第十三讲，胡昊宇老师：韦伊猜想与平展上同调。'
    '黎曼ζ函数，欧拉乘积，狄利克雷，素数定理，黎曼猜想，非平凡零点。'
    '有限域，代数簇，仿射簇，射影簇，概形，素理想，扎里斯基拓扑，剩余域，有理点，闭点。'
    '韦伊，格罗滕迪克，德利涅，阿廷，格罗滕迪克拓扑，平展上同调，艾达尔上同调，'
    '平展映射，伽罗瓦群，基本群，层，ℓ进上同调，l进上同调，紧支上同调，庞加莱对偶，'
    '弗罗贝尼乌斯，Frobenius，特征多项式，有理函数，整系数多项式，函数方程，'
    '黎曼假设，韦伊猜想，绝对值的平方根，权，纯性，混合，偏 polarizations，'
    '同伦，拓扑，奇异上同调，同调，上同调，导出函子，正合列。'
    '德沃克，阿蒂亚，格罗滕迪克，塞尔，德尔萨特，卡茨，拉波波特，'
    '标准猜想，霍奇猜想，泰特猜想，动机，志村簇，朗兰兹纲领，自守形式，伽罗瓦表示，'
    '模曲线，模形式，法尔廷斯，莫德尔猜想，费马大定理，有限单群，Kazhdan，Lusztig，'
    '反常层，反常上同调，D模，傅里叶变换，拉东变换，局部域，分歧理论。'
)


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


add_nvidia_dll_dirs()


def load_audio(path, sr=16000, start=0.0, dur=None):
    """Decode the M4A track with PyAV and resample to mono 16 kHz float."""
    container = av.open(path)
    stream = container.streams.audio[0]
    if start:
        container.seek(int(start / float(stream.time_base)), stream=stream, backward=True)
    resampler = av.AudioResampler(format='flt', layout='mono', rate=sr)
    chunks = []
    for frame in container.decode(stream):
        t = float(frame.pts * stream.time_base) if frame.pts is not None else 0.0
        if t < start - 0.05:
            continue
        if dur is not None and t > start + dur + 0.1:
            break
        for f in resampler.resample(frame):
            chunks.append(np.frombuffer(f.to_ndarray(), dtype=np.float32).reshape(-1))
    for f in resampler.resample(None):
        chunks.append(np.frombuffer(f.to_ndarray(), dtype=np.float32).reshape(-1))
    audio = np.concatenate(chunks) if chunks else np.zeros(0, dtype=np.float32)
    if start:
        # Seek can land before the requested point; trim by sample offset.
        # The decoder's exact first timestamp is not guaranteed across builds,
        # so callers use the independent per-chunk progress saved by our run.
        pass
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
    part = sys.argv[1] if len(sys.argv) > 1 else 'p01'
    assert part in ('p01', 'p02')
    chunk = float(sys.argv[2]) if len(sys.argv) > 2 else 1200.0
    src = os.path.join(paths.MEDIA, part + '_audio.m4s')
    outpre = os.path.join(paths.ASR_DIR, part + '_v3')
    os.makedirs(os.path.dirname(outpre), exist_ok=True)
    from faster_whisper import WhisperModel
    t0 = time.time()
    device = os.environ.get('VLN_DEVICE', 'cuda')
    compute = os.environ.get('VLN_COMPUTE') or ('float16' if device == 'cuda' else 'int8')
    model_path = paths.MODEL_DIR if os.path.isdir(paths.MODEL_DIR) else 'large-v3'
    model = WhisperModel(model_path, device=device, compute_type=compute, cpu_threads=0)
    print('model %s on %s/%s loaded in %.1f s' % (model_path, device, compute, time.time() - t0), flush=True)
    container = av.open(src)
    total = float(container.duration) / 1e6
    container.close()
    n_chunks = int(np.ceil(total / chunk))
    print('media %.1f s -> %d chunks of %.0f s; language=%s batch=%d vad=%s' % (total, n_chunks, chunk, LANG, BATCH, VAD), flush=True)
    rows, done = [], 0.0
    if os.path.exists(outpre + '.json'):
        rows = json.load(open(outpre + '.json', encoding='utf-8'))
        done = max([r['end'] for r in rows], default=0.0)
        print('resume: %d segs already up to %.0f s' % (len(rows), done), flush=True)
    live = outpre + '.live.jsonl'
    if not rows:
        open(live, 'w', encoding='utf-8').close()
    for i in range(n_chunks):
        start = i * chunk
        if start + chunk <= done + 1:
            print('chunk %d/%d (skip, done)' % (i + 1, n_chunks), flush=True)
            continue
        t1 = time.time()
        dur = min(chunk, total - start)
        audio = load_audio(src, start=start, dur=dur + 1.0)
        # One temperature disables the expensive fallback ladder.  On this
        # laptop the six-temperature path could pause for minutes on a single
        # noisy window; this is recorded as an operational detail, not a
        # quality claim.  VLN_FALLBACK=1 restores the library default ladder.
        temps = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0] if os.environ.get('VLN_FALLBACK', '0') == '1' else 0.0
        if os.environ.get('VLN_BATCHED', '0') == '1':
            from faster_whisper import BatchedInferencePipeline
            decoder = BatchedInferencePipeline(model=model)
            seg_iter, info = decoder.transcribe(
                audio, language=LANG, task='transcribe', beam_size=BEAM,
                batch_size=BATCH, vad_filter=VAD,
                vad_parameters=dict(min_silence_duration_ms=500),
                initial_prompt=HOT, condition_on_previous_text=False,
                word_timestamps=False, without_timestamps=False, temperature=temps)
        else:
            seg_iter, info = model.transcribe(
                audio, language=LANG, task='transcribe', beam_size=BEAM,
                vad_filter=VAD,
                vad_parameters=dict(min_silence_duration_ms=500),
                initial_prompt=HOT, condition_on_previous_text=False,
                word_timestamps=False, temperature=temps)
        added = 0
        for s in seg_iter:
            text = s.text.strip()
            if not text:
                continue
            row = {'start': round(s.start + start, 2),
                   'end': round(s.end + start, 2), 'text': text,
                   'avg_logprob': round(float(s.avg_logprob), 4),
                   'no_speech_prob': round(float(s.no_speech_prob), 4)}
            rows.append(row)
            with open(live, 'a', encoding='utf-8') as lf:
                lf.write(json.dumps(row, ensure_ascii=False) + '\n')
            added += 1
            print('[%s %7.2f-%7.2f] %s' % (part, s.start + start, s.end + start, text), flush=True)
        rows.sort(key=lambda r: r['start'])
        dump(rows, outpre)
        print('chunk %d/%d %5.0f-%5.0f s +%d segs (%.0f s wall; %.1fx realtime)'
              % (i + 1, n_chunks, start, min(start + chunk, total), added,
                 time.time() - t1, dur / max(1.0, time.time() - t1)), flush=True)
    print('DONE %d segs -> %s.json/.srt' % (len(rows), outpre), flush=True)


if __name__ == '__main__':
    main()
