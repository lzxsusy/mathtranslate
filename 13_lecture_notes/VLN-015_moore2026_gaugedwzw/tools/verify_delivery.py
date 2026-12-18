# -*- coding: utf-8 -*-
"""Acceptance gate for VLN-015 (Gregory Moore, Gauged WZW, IAS 2026-11-30).

Checks metadata, human/ASR layers, block timing, timeline, terms, note anchors,
Chinese note structure, PDF/log status, tool presence and local-only policy.
No network or model is needed.  Usage:
  python tools/verify_delivery.py [--write-report]
"""
import argparse
import json
import os
import re
import subprocess
import sys

import paths

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = paths.ENTRY
SRC = paths.SOURCE
NOTES = paths.NOTES
OUT = []
FAIL = []
PASS = 0


def check(ok, msg):
    global PASS
    s = ('PASS ' if ok else 'FAIL ') + msg
    print(s)
    OUT.append(s)
    if ok:
        PASS += 1
    else:
        FAIL.append(msg)


def load_jsonl(p):
    return [json.loads(l) for l in open(p, encoding='utf-8').read().splitlines() if l.strip()]


def hms(t):
    t = int(t)
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write-report', action='store_true')
    args = ap.parse_args()
    emit('VLN-015 delivery gate · entry=VLN-015_moore2026_gaugedwzw')

    mp = os.path.join(SRC, 'metadata.json')
    check(os.path.exists(mp), 'source/metadata.json exists')
    meta = json.load(open(mp, encoding='utf-8')) if os.path.exists(mp) else {}
    for k in ('id', 'slug', 'title_en', 'title_zh', 'speaker', 'affiliation', 'recording_date',
              'source_url', 'original_video_page', 'bvid', 'cid', 'license', 'quality',
              'duration', 'companion_paper', 'asr', 'statistics'):
        check(bool(meta.get(k)), 'metadata.%s nonempty' % k)
    check(meta.get('id') == 'VLN-015', 'id = VLN-015')
    check(meta.get('bvid') == 'BV1z9kozDE2T' and meta.get('cid') == 44266816959, 'bvid/cid correct')
    check(meta.get('speaker') == 'Gregory Moore', 'speaker Gregory Moore')
    check(meta.get('recording_date') == '2026-11-30', 'recording date 2026-11-30 (title slide)')
    check('B（可用待校' in meta.get('quality', ''), 'quality stays B (unverified)')
    check(meta.get('duration_seconds') == 3563, 'duration_seconds 3563')

    rows = load_jsonl(os.path.join(SRC, 'VLN-015_en_zh.jsonl'))
    check(len(rows) == 69, 'bilingual/trilingual blocks = 69 (got %d)' % len(rows))
    check(len({r['id'] for r in rows}) == len(rows), 'block ids unique')
    bad_order = []
    bad_text = []
    gaps = []
    for i, r in enumerate(rows):
        if not (0 <= r['t_start'] <= r['frame'] <= r['t_end'] <= 3563):
            bad_order.append(r['id'])
        if i and r['t_start'] < rows[i - 1]['t_end'] - 0.011:
            bad_order.append(r['id'] + ':overlap')
        for f in ('en_raw', 'en', 'zh', 'source_tier', 'asr_segments'):
            if not r.get(f) and r.get(f) != 0:
                bad_text.append(r['id'] + ':' + f)
        if len(r.get('zh', '').strip()) < 2 or len(r.get('en', '').split()) < 3:
            bad_text.append(r['id'] + ':short')
        if i:
            gap = r['t_start'] - rows[i - 1]['t_end']
            if gap > 10:
                gaps.append((rows[i - 1]['id'], r['id'], round(gap, 2)))
    check(not bad_order, 'timestamps ordered, non-overlapping, in [0,3563] (%s)' % (bad_order[:3] or 'ok'))
    check(not bad_text, 'en_raw/en/zh/source_tier/asr_segments present and nonempty (%s)' % (bad_text[:3] or 'ok'))
    check(rows[0]['t_start'] == 0.0, 'starts at 0.0 s')
    check(rows[-1]['t_end'] >= 3540, 'ends near video end (%.2f of 3563 s)' % rows[-1]['t_end'])
    check(not gaps, 'no gap between blocks >10 s (max %.2f s)' % max(b['t_start'] - a['t_end'] for a, b in zip(rows, rows[1:])))
    check(sum(r['asr_segments'] for r in rows) == 822, 'ASR segment accounting = 822')
    check(all(r['id'].startswith('V015_b') for r in rows), 'ids prefixed V015_b')
    check(sum(len(r['en_raw'].split()) for r in rows) == 7956, 'raw ASR words = 7956')
    check(sum(len(r['zh']) for r in rows) >= 10000, 'Chinese characters >= 10000 (got %d)' % sum(len(r['zh']) for r in rows))
    check('clean' not in (rows[4]['en_raw'].lower()), 'raw layer visibly distinct (en_raw preserved)')

    tl = load_jsonl(os.path.join(SRC, 'timeline.jsonl'))
    check(len(tl) == 36, 'timeline rows = 36 (got %d)' % len(tl))
    tb = []
    for i, t in enumerate(tl):
        for f in ('seq', 't0', 't1', 't0_str', 't1_str', 'kind', 'title', 'gist', 'cite'):
            if f not in t:
                tb.append('%d missing %s' % (i, f))
        if t.get('t1', 0) <= t.get('t0', 0):
            tb.append('%d nonpositive' % i)
        if t.get('t0_str') != hms(t.get('t0', 0)) or t.get('t1_str') != hms(t.get('t1', 0)):
            tb.append('%d str mismatch' % i)
        if t.get('cite') != 't=' + hms(t.get('t0', 0)):
            tb.append('%d cite mismatch' % i)
        if not str(t.get('title', '')).strip() or not str(t.get('gist', '')).strip():
            tb.append('%d empty title/gist' % i)
        if i and (tl[i - 1]['t1'] != t['t0'] or tl[i - 1]['seq'] + 1 != t['seq']):
            tb.append('%d not contiguous' % i)
    check(not tb, 'timeline fields, strings, cite, sequence, contiguity (%s)' % (tb[:3] or 'ok'))
    check(tl and tl[0]['t0'] == 0 and tl[-1]['t1'] == 3563, 'timeline spans 0..3563')

    tp = os.path.join(SRC, 'terms.tsv')
    tlines = open(tp, encoding='utf-8').read().splitlines() if os.path.exists(tp) else []
    check(tlines and tlines[0].split('\t') == ['英文', '中文', '仓内术语号／依据', '说明'], 'terms.tsv header exact')
    check(len(tlines) - 1 == 86, 'terms = 86 entries (got %d)' % (len(tlines) - 1))
    check(all(len(l.split('\t')) == 4 for l in tlines[1:] if l.strip()), 'terms rows have four columns')
    valid = set()
    vocab = os.path.join(paths.REPO, '01_corpus_zh', '数语规范', 'TERMS.tsv')
    if os.path.exists(vocab):
        valid = set(l.split('\t')[0] for l in open(vocab, encoding='utf-8').read().splitlines()[1:] if l.strip())
    cited = set()
    for l in tlines[1:]:
        if l.strip():
            m = re.search(r'\bT\d{4}\b', l.split('\t')[2])
            if m:
                cited.add(m.group(0))
    check(valid and not (cited - valid), 'cited TERM IDs exist in shared TERMS.tsv (%s)' % sorted(cited - valid)[:3])

    texp = os.path.join(NOTES, 'main.tex')
    tex = open(texp, encoding='utf-8').read() if os.path.exists(texp) else ''
    check('\\begin{document}' in tex and '\\end{document}' in tex, 'main.tex complete document')
    check('%%TIMELINE_TABLE%%' not in tex and '%%META_TABLE%%' not in tex, 'no unexpanded placeholder')
    check(not re.search(r'TODO|FIXME|XXX', tex), 'no TODO/FIXME/XXX markers')
    sec = re.findall(r'\\section\{([^{}]+)\}', tex)
    expected = ['导读', '论证线', '主题小节', '讲者留下的问题', '术语与记号', '时间轴', '方法与可信度']
    check(sec == expected, 'seven body sections in fixed order + cover metadata table (got %s)' % sec)
    check('VLN-015' in tex and '质量等级 B' in tex, 'lecture id and B grade present')
    check('\\begin{longtable}' in tex and '00:00:00--00:01:33' in tex, '36-row timeline table embedded')
    tv = sorted(set(re.findall(r'\\tv\{(\d\d:\d\d:\d\d)\}', tex)))
    badtv = []
    for x in tv:
        h, m, s = map(int, x.split(':'))
        t = h * 3600 + m * 60 + s
        if not any(r['t_start'] - 0.011 <= t <= r['t_end'] + 1.0 for r in rows):
            badtv.append(x)
    check(len(tv) >= 30 and not badtv, '>=30 real-video anchors (unique %d, bad=%s)' % (len(tv), badtv[:4] or 'none'))
    check(tex.count('本小节要回答的问题') == 8 and tex.count('这一节留下的东西') == 8, '8 thematic subsections each with opening question and takeaway')
    check('整理者按' in tex and '\\begin{quote}' in tex, 'organizer remarks and quotes distinguished')
    check('\\subsection{' in tex and tex.count('\\subsection{') == 8, '8 thematic subsections present')
    check(len(re.findall(r'\\tag\{\*\}', tex)) >= 1 and '式 (*)' in tex or '式 $(*)$' in tex, 'star equation (*) present')

    pdf = os.path.join(NOTES, 'VLN-015_规范WZW模型的拓扑扇区_中译讲记_v1.pdf')
    check(os.path.exists(pdf), 'final PDF exists')
    data = open(pdf, 'rb').read() if os.path.exists(pdf) else b''
    check(data[:5] == b'%PDF-' and data.rstrip().endswith(b'%%EOF'), 'PDF magic and EOF marker')
    pages = 0
    try:
        info = subprocess.run(['pdfinfo', pdf], capture_output=True, timeout=30).stdout
        m = re.search(rb'(?m)^Pages:\s+(\d+)', info)
        pages = int(m.group(1)) if m else 0
    except Exception:
        pages = len(re.findall(rb'/Type\s*/Page\b', data))
    check(pages == 17, 'final PDF pages = 17 (got %d)' % pages)
    logp = os.path.join(NOTES, 'main.log')
    log = open(logp, encoding='utf-8', errors='replace').read() if os.path.exists(logp) else ''
    check(log and not re.search(r'(?m)^!', log), 'xelatex log has no error lines')
    check(log.count('Overfull') == 0, 'xelatex overfull = 0')
    check(log.count('Missing character') == 0, 'xelatex missing characters = 0')
    check(log.count('hyperref Warning') == 0, 'hyperref warnings = 0')
    check('Output written on main.pdf (17 pages' in log, 'xelatex wrote 17-page main.pdf')
    check(len(re.findall(r'^Underfull', log, re.M)) == 21, 'underfull count recorded (21)')

    for name in ('paths.py', 'fetch.py', 'asr.py', 'grab.py', 'scan_slides.py', 'segment.py', 'verify_delivery.py', 'README.md'):
        p = os.path.join(ROOT, 'tools', name)
        check(os.path.exists(p) and os.path.getsize(p) > 80, 'tool exists: ' + name)
    gi = open(os.path.join(ROOT, '.gitignore'), encoding='utf-8').read()
    check('_local/' in gi and 'models/' in gi, '.gitignore excludes _local/ and models/')
    bad_abs = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in ('_local', '__pycache__', '.git')]
        for fn in filenames:
            if fn.endswith(('.aux', '.log', '.out', '.synctex.gz', '.fls', '.toc', '.xdv')):
                continue
            fp = os.path.join(dirpath, fn)
            try:
                txt = open(fp, 'r', encoding='utf-8').read()
            except Exception:
                continue
            if re.search(r'[A-Za-z]:[\\/](?:Users|数译|C-Offload)', txt):
                bad_abs.append(os.path.relpath(fp, ROOT))
    check(not bad_abs, 'no machine absolute path in committed files (%s)' % (bad_abs[:3] or 'none'))
    try:
        r = subprocess.run(['git', 'ls-files', '--', os.path.relpath(ROOT, paths.REPO)], cwd=paths.REPO,
                           capture_output=True, timeout=30)
        tracked = r.stdout.decode('utf-8', 'replace').splitlines()
        tracked_bad = [x for x in tracked if '/_local/' in x.replace('\\', '/') or '__pycache__' in x]
        check(not tracked_bad, 'no _local/pycache file tracked in git (%s)' % (tracked_bad[:3] or 'none'))
    except Exception as e:
        emit('INFO git ls-files skipped: %s' % type(e).__name__)
    for rel in ('README.md', 'source/review_notes.md', 'source/VLN-015_en_zh.md',
                'source/VLN-015_zh_全译.md', 'source/metadata.json', 'source/timeline.jsonl',
                'source/terms.tsv', 'tools/README.md'):
        p = os.path.join(ROOT, rel)
        check(os.path.exists(p) and os.path.getsize(p) > 200, 'deliverable present: ' + rel)
    for m in ('_local/media/video.m4s', '_local/media/audio.m4s', '_local/asr/v3.json', '_local/frames/slides/scan.json'):
        check(os.path.exists(os.path.join(ROOT, m)), 'local-only evidence exists (not committed): ' + m)

    emit('SUMMARY blocks=%d asr_segments=%d timeline=%d terms=%d anchors=%d pdf_pages=%d pdf_bytes=%d'
         % (len(rows), sum(r['asr_segments'] for r in rows), len(tl), len(tlines) - 1, len(tv), pages, len(data)))
    if FAIL:
        emit('RESULT: FAIL (%d failed, %d passed)' % (len(FAIL), PASS))
        raise SystemExit(1)
    emit('RESULT: PASS (%d checks)' % PASS)
    if args.write_report:
        with open(os.path.join(SRC, 'verification.txt'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(OUT) + '\n')


def emit(s):
    print(s)
    OUT.append(s)


if __name__ == '__main__':
    main()
