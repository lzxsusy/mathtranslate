"""Turn the untouched faster-whisper output into stable raw blocks.

No words are edited here. Each VAD utterance becomes one block; only the
one-second decode overlap at 1800-second checkpoint boundaries is clamped.
Output: _local/work/blocks_raw.json. Run after tools/asr.py finishes.
"""
import json
import os
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import paths

RAW = os.path.join(paths.ASR_DIR, 'p01_v3.json')
OUT = os.path.join(paths.WORK, 'work', 'blocks_raw.json')

def main():
    rows = json.load(open(RAW, encoding='utf-8'))
    blocks = []
    for i, r in enumerate(rows):
        start, end = float(r['start']), float(r['end'])
        chunk_end = (int(start // 1800) + 1) * 1800.0
        if end > chunk_end:
            end = chunk_end
        if end > paths.SECONDS:
            end = float(paths.SECONDS)
        if not (0 <= start < end <= paths.SECONDS):
            raise SystemExit('bad timing at raw row %d: %r' % (i, r))
        blocks.append({'id': 'b%03d' % (len(blocks) + 1), 'raw_index': i + 1,
                       't_start': round(start, 2), 't_end': round(end, 2),
                       'frame': round((start + end) / 2, 2),
                       'en_raw': r['text'].strip(), 'asr_segments': 1})
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(blocks, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    lens = [len(b['en_raw'].split()) for b in blocks]
    dur = [b['t_end'] - b['t_start'] for b in blocks]
    print('segmented %d raw rows -> %d blocks; %d words; duration %.1f--%.1f s; avg %.1f s / %.0f words' %
          (len(rows), len(blocks), sum(lens), min(dur), max(dur), sum(dur)/len(dur), sum(lens)/len(lens)))

if __name__ == '__main__':
    main()
