"""Assemble the local, reviewed part files into the three published source views.

Inputs (gitignored): _local/translate/raw_part{1..4}_final.json and
_local/translate/part{1..4}.jsonl.  The raw file supplies authoritative times;
the part files supply checked English (`en`) and Chinese (`zh`).

Outputs: source/BLK-010_en_zh.jsonl, source/BLK-010_en_zh.md,
source/BLK-010_zh_全译.md.  Run from anywhere:

    python tools/build_corpus.py
"""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent.parent
LOCAL = ROOT / '_local' / 'translate'
SRC = ROOT / 'source'
sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def hms(t):
    t = int(round(float(t)))
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def main():
    rows = []
    for part in range(1, 5):
        raw = json.loads((LOCAL / ('raw_part%d_final.json' % part)).read_text(encoding='utf-8'))
        got = []
        for line in (LOCAL / ('part%d.jsonl' % part)).read_text(encoding='utf-8').splitlines():
            if line.strip():
                got.append(json.loads(line))
        if len(raw) != len(got):
            raise SystemExit('part %d count mismatch: raw %d, translated %d' % (part, len(raw), len(got)))
        for j, (g, r) in enumerate(zip(raw, got), 1):
            if r['id'] != 'p%d-%02d' % (part, j - 1):
                raise SystemExit('id/order mismatch: %s' % r['id'])
            if not r['en'].strip() or not r['zh'].strip():
                raise SystemExit('empty translation: ' + r['id'])
            rows.append({'id': 'B%04d' % (len(rows) + 1),
                         't_start': round(float(g['t0']), 2),
                         't_end': round(float(g['t1']), 2),
                         'frame': None,
                         'en': r['en'].strip(),
                         'zh': r['zh'].strip(),
                         'source_tier': 'ASR large-v3 draft + contextually checked English + Chinese translation; B-level unverified copy'})
    if len(rows) != 110:
        raise SystemExit('expected 110 blocks, got %d' % len(rows))
    SRC.mkdir(exist_ok=True)
    with (SRC / 'BLK-010_en_zh.jsonl').open('w', encoding='utf-8', newline='\n') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False, separators=(',', ':')) + '\n')
    head = ('# BLK-010 · Edward Witten · Gauge Theory, Geometric Langlands, and All That\n\n'
            '> PIRSA:18030085，2018-03-22。**B 级（可用待校）**：全程 large-v3 原始转写后逐块校订英文并全译中文；'
            '不是逐字听校稿。`EN` 为校订英文（去掉纯口头填充），`中文` 为完整口述中译。时间锚点对应官方录像。\n\n'
            '机器可读版本：[BLK-010_en_zh.jsonl](BLK-010_en_zh.jsonl)；连续中文稿：[BLK-010_zh_全译.md](BLK-010_zh_全译.md)。\n\n')
    with (SRC / 'BLK-010_en_zh.md').open('w', encoding='utf-8', newline='\n') as f:
        f.write(head)
        for r in rows:
            f.write('## %s · %s–%s\n\n**EN.** %s\n\n**中文.** %s\n\n' %
                    (r['id'], hms(r['t_start']), hms(r['t_end']), r['en'], r['zh']))
    with (SRC / 'BLK-010_zh_全译.md').open('w', encoding='utf-8', newline='\n') as f:
        f.write('# BLK-010 中文全译稿 · 规范理论、几何 Langlands，以及这一切\n\n'
                '> Edward Witten，PIRSA:18030085，2018-03-22。以下为按官方录像时间顺序的完整口述中译，'
                '共 110 块，时间取整到秒；问答、犹豫与讲者自谦尽量保留。质量等级 B（未逐句回听）。\n\n')
        for r in rows:
            f.write('**[%s–%s]** %s\n\n' % (hms(r['t_start']), hms(r['t_end']), r['zh']))
    stats = {'blocks': len(rows), 'en_words': sum(len(r['en'].split()) for r in rows),
             'zh_chars': sum(len(r['zh']) for r in rows), 't_first': rows[0]['t_start'],
             't_last': rows[-1]['t_end']}
    (ROOT / '_local' / 'corpus_stats.json').write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps(stats, ensure_ascii=False))


if __name__ == '__main__':
    main()
