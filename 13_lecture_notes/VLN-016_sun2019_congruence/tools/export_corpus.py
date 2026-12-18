"""Derive the human-readable views and correction ledger from the authored JSONL.

The single source of truth for the bilingual corpus is source/<ID>_en_zh.jsonl.
This script only formats it; it never invents or rewrites content.

usage: python tools/export_corpus.py
Outputs: source/<ID>_en_zh.md, source/<ID>_zh_全译.md, source/corrections.tsv,
         source/notes_map.tsv (from timeline.jsonl).
"""
import csv, json, os, re
import paths

ALLOWED_KIND = {'lecture', 'aside', 'question', 'answer', 'intro', 'summary'}


def hms(t):
    t = int(round(float(t)))
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def main():
    src = os.path.join(paths.SOURCE, paths.ID + '_en_zh.jsonl')
    rows = [json.loads(l) for l in open(src, encoding='utf-8') if l.strip()]
    md = ['# %s · 英中对照语料（三层：raw / en / zh）' % paths.ID, '',
          '> 讲者：%s；题名：%s。质量等级 B（可用待校）：`en_raw` 是未改的 Whisper large-v3 输出；'
          '`en` 是据上下文与公开材料的透明轻校，不是逐句回听稿；`zh` 是逐块中译。' % (paths.SPEAKER, paths.TITLE_EN), '',
          '> 机器可读唯一底稿：`%s_en_zh.jsonl`。' % paths.ID, '']
    zhfull = ['# %s · 中文全译稿（按块）' % paths.ID, '',
              '> 与 `%s_en_zh.jsonl` 逐块对应；`〔?〕` 标出存疑的读数/译名，不表示已核实。' % paths.ID, '']
    for r in rows:
        md += ['## %s · [t=%s]–[t=%s]' % (r['id'], hms(r['t_start']), hms(r['t_end'])), '',
               '**ASR 原始（未校）**  ' + r['en_raw'], '',
               '**English（轻校）**  ' + r['en'], '',
               '**中文**  ' + r['zh'], '']
        zhfull += ['### %s · [t=%s]' % (r['id'], hms(r['t_start'])), '', r['zh'], '']
    open(os.path.join(paths.SOURCE, paths.ID + '_en_zh.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(md) + '\n')
    open(os.path.join(paths.SOURCE, paths.ID + '_zh_全译.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(zhfull) + '\n')
    # Real TAB file.  One row per block whose lightly-edited English differs from raw ASR.
    with open(os.path.join(paths.SOURCE, 'corrections.tsv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['block_id', 't_start', 't_end', 'en_raw', 'en', 'uncertainty'])
        for r in rows:
            a = re.sub(r'\s+', ' ', r['en_raw']).strip()
            b = re.sub(r'\s+', ' ', r['en']).strip()
            if a != b:
                w.writerow([r['id'], r['t_start'], r['t_end'], a, b, r.get('uncertainty', '')])
    # Topic-to-block map from the authored timeline (one row per theme).
    tl = [json.loads(l) for l in open(os.path.join(paths.SOURCE, 'timeline.jsonl'), encoding='utf-8') if l.strip()]
    with open(os.path.join(paths.SOURCE, 'notes_map.tsv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['seq', 't0', 't1', 'theme', 'blocks', 'status'])
        for t in tl:
            ids = [r['id'] for r in rows if min(r['t_end'], float(t['t1'])) - max(r['t_start'], float(t['t0'])) > 0.5]
            w.writerow([t['seq'], t['t0'], t['t1'], t['title'], ','.join(ids), '据录音整理；无官方讲义可锚定' if paths.KIND == 'BLK' else '对应录像主题；可对照官方幻灯片'])
    print('exported %d blocks; %d timeline themes' % (len(rows), len(tl)))


if __name__ == '__main__':
    main()
