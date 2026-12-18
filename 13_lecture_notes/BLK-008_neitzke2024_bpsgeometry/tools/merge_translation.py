"""Merge translated batch TSVs into the per-lecture bilingual corpus.

Inputs:
  _local/work/<part>_raw_blocks.jsonl          (segment.py)
  _local/work/<part>_*_out.tsv                 (id<TAB>en<TAB>zh; one file per batch)
  _local/work/<part>_*_fixes.tsv                (optional; id<TAB>raw<TAB>corrected<TAB>why)

Outputs:
  source/<part>/BLK-008_<part>_en_zh.jsonl
  source/<part>/BLK-008_<part>_en_zh.md
  source/<part>/BLK-008_<part>_fixes.tsv
Rows keep en_raw (unmodified ASR) separate from en (lightly copy-edited) and zh.
Alignment fields (section/page/kind/confidence) are added by align.py.
"""
import argparse
import csv
import glob
import io
import json
import os
import re
import sys

import paths


def hms(t):
    t = int(float(t))
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def read_tsv(path):
    txt = open(path, 'r', encoding='utf-8-sig', newline='').read()
    return list(csv.reader(io.StringIO(txt), delimiter='\t'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--part', required=True)
    ap.add_argument('--allow-partial', action='store_true')
    args = ap.parse_args()
    key, info = paths.part_dir(args.part)
    work = os.path.join(paths.WORK, 'work')
    raw_path = os.path.join(work, key + '_raw_blocks.jsonl')
    blocks = [json.loads(l) for l in open(raw_path, encoding='utf-8') if l.strip()]
    ids = [b['id'] for b in blocks]
    got = {}
    for fp in sorted(glob.glob(os.path.join(work, key + '_*_out.tsv'))):
        rows = read_tsv(fp)
        if not rows:
            continue
        header = [c.strip().lower() for c in rows[0]]
        if header[:3] != ['id', 'en', 'zh']:
            print('BAD HEADER in', fp, rows[0], file=sys.stderr)
            continue
        for r in rows[1:]:
            if not any(x.strip() for x in r):
                continue
            if len(r) < 3:
                print('BAD ROW in', fp, r[:3], file=sys.stderr)
                continue
            rid, en, zh = r[0].strip(), r[1].strip(), r[2].strip()
            if rid not in ids:
                print('UNKNOWN ID', rid, 'in', fp, file=sys.stderr)
                continue
            if rid in got:
                print('DUPLICATE ID', rid, 'in', fp, 'ignoring', file=sys.stderr)
                continue
            got[rid] = (en, zh, os.path.basename(fp))
    missing = [i for i in ids if i not in got]
    print('%s: blocks=%d translated=%d missing=%d' % (key, len(ids), len(got), len(missing)))
    if missing:
        print('missing ids:', ' '.join(missing[:30]), '...' if len(missing) > 30 else '')
    outdir = os.path.join(paths.SOURCE, key)
    os.makedirs(outdir, exist_ok=True)
    out_jsonl = os.path.join(outdir, 'BLK-008_%s_en_zh.jsonl' % key)
    rows = []
    for b in blocks:
        if b['id'] not in got:
            continue
        en, zh, batch = got[b['id']]
        row = {
            'id': b['id'], 'part': key,
            't_start': b['t_start'], 't_end': b['t_end'], 'frame': b['frame'],
            'en_raw': b['en_raw'], 'en': en, 'zh': zh,
            'asr_segments': b.get('asr_segments'),
            'source_tier': 'raw ASR large-v3; copy-edited English; Chinese translation; B-level unverified',
        }
        rows.append(row)
    # basic sanity
    bad = []
    for r in rows:
        if not r['en'] or len(r['zh']) < 2 or not r['en_raw']:
            bad.append(r['id'])
        if not (0 <= r['t_start'] <= r['t_end'] <= info['seconds'] + 1):
            bad.append(r['id'] + ':time')
        if not re.search(r'[\u4e00-\u9fff]', r['zh']):
            bad.append(r['id'] + ':no-cjk')
    if bad:
        print('SANITY ISSUES:', bad[:20])
    with open(out_jsonl, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    md = os.path.join(outdir, 'BLK-008_%s_en_zh.md' % key)
    with open(md, 'w', encoding='utf-8') as f:
        f.write('# BLK-008 %s · %s · 英中对照语料（B 级）\n\n' % (key, info['title']))
        f.write('> Andrew Neitzke, *BPS geometry*, Les Houches 2024 · Bilibili `%s` %s · cid %s · %s（%d s）\n>\n'
                % (paths.BVID, key, info['cid'], info['duration'], info['seconds']))
        f.write('> **层次**：`ASR 未校`＝large-v3 原始输出（仅标点分词，未改词）；`校订英文`＝轻度清理口语重复、补标点与术语拼写，不是经讲者审定的逐字稿；`中文`＝据校订英文、官方 preliminary notes 与 SY01-50 术语所作的 B 级翻译。原始草稿原件只在本地 `_local/asr/%s/`。\n\n' % key)
        for r in rows:
            f.write('## %s · [t=%s–%s] · frame %s s\n\n' % (r['id'], hms(r['t_start']), hms(r['t_end']), r['frame']))
            f.write('- **ASR（未校）**：%s\n' % r['en_raw'])
            f.write('- **校订英文**：%s\n' % r['en'])
            f.write('- **中文**：%s\n\n' % r['zh'])
    # fixes
    fixes = []
    for fp in sorted(glob.glob(os.path.join(work, key + '_*_fixes.tsv'))):
        rr = read_tsv(fp)
        for r in rr[1:]:
            if len(r) >= 4 and any(x.strip() for x in r):
                fixes.append((r[0].strip(), r[1].strip(), r[2].strip(), r[3].strip()))
        # header may have other names; keep as-is
        if rr and not any('raw' in c.lower() or '原' in c for c in rr[0]):
            pass
    fixpath = os.path.join(outdir, 'BLK-008_%s_fixes.tsv' % key)
    with open(fixpath, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['id', 'asr_raw', 'corrected', 'reason'])
        for x in fixes:
            w.writerow(x)
    print('wrote', out_jsonl, len(rows), 'rows; fixes', len(fixes))
    if missing and not args.allow_partial:
        raise SystemExit(2)


if __name__ == '__main__':
    main()
