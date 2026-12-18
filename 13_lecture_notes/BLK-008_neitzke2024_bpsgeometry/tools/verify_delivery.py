"""Acceptance gates for BLK-008 (BPS geometry, Les Houches 2024, four lectures).

Checks structure, per-lecture coverage, real-timestamp ranges, JSONL row counts
and fields, raw/corrected/translated layers, alignment fields, timelines, terms,
eight-part Chinese notes, PDF metadata, and absence of machine paths / raw media
from the repository.

usage:
  python tools/verify_delivery.py                 # check parts marked 完成, report others PENDING
  python tools/verify_delivery.py --require-complete   # fail unless all four are complete
  python tools/verify_delivery.py --write-report  # also write source/verification.txt
"""
import argparse
import json
import os
import re
import subprocess
import sys

import paths

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

FAIL = []
PASS = 0
ENTRY = paths.ENTRY
SRC = paths.SOURCE
NOTES = paths.NOTES

SECTION_PAGE = {
    '1.1': 1, '1.2': 2, '1.3': 2, '1.4': 4, '1.5': 4, '1.6': 4,
    '2.1': 5, '2.2': 7, '2.3': 8,
    '3.1': 9, '3.2': 9, '3.3': 10,
    '4.1': 12, '4.2': 13, '4.3': 14, '4.4': 15, '4.5': 15, '4.6': 16,
}
PRIMARY = {'p01': ['1.1', '1.2', '1.3', '1.4', '1.5', '1.6'],
           'p02': ['2.1', '2.2', '2.3'],
           'p03': ['3.1', '3.2', '3.3'],
           'p04': ['4.1', '4.2', '4.3', '4.4', '4.5', '4.6']}
EXPECTED_CID = {'p01': 35894004711, 'p02': 35894067762, 'p03': 35894069801, 'p04': 35894133136}
EXPECTED_SECONDS = {'p01': 5807, 'p02': 5674, 'p03': 5634, 'p04': 5889}
EXPECTED_BLOCKS_MIN = {'p01': 80, 'p02': 80, 'p03': 80, 'p04': 80}
EIGHT = ['元数据摘要', '导读', '论证线', '主题小节', '讲者留下的问题', '术语与记号', '时间轴', '方法与可信度']
PDF_NAME = 'BLK-008_BPS几何_四讲视频讲记_v1.pdf'


def check(ok, msg):
    global PASS
    if ok:
        PASS += 1
        print('PASS ' + msg)
    else:
        FAIL.append(msg)
        print('FAIL ' + msg)
    return ok


def hms(t):
    t = int(t)
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def load_jsonl(p):
    return [json.loads(l) for l in open(p, encoding='utf-8').read().splitlines() if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--require-complete', action='store_true')
    ap.add_argument('--write-report', action='store_true')
    args = ap.parse_args()
    print('BLK-008 delivery gate · entry=%s' % os.path.basename(ENTRY))
    meta_path = os.path.join(SRC, 'metadata.json')
    check(os.path.exists(meta_path), 'source/metadata.json exists')
    meta = json.load(open(meta_path, encoding='utf-8')) if os.path.exists(meta_path) else {}
    for k in ('id', 'slug', 'title_en', 'speaker', 'affiliation', 'recording_dates', 'source_url', 'bvid',
              'official_notes_url', 'license', 'quality', 'total_seconds', 'parts'):
        check(bool(meta.get(k)), 'metadata.%s nonempty' % k)
    check(meta.get('id') == 'BLK-008', 'series id = BLK-008 (BLK, not VLN)')
    check(meta.get('bvid') == 'BV1L1FxzmEhX', 'bvid BV1L1FxzmEhX (not Nekrasov BV1mDcNz2Er7)')
    check(meta.get('total_seconds') == 23004, 'total_seconds = 23004 (06:23:24)')
    check('B' in str(meta.get('quality', '')) and 'A 级' not in str(meta.get('quality', '')).split('未达')[0], 'quality stays B')
    parts = meta.get('parts', [])
    check(len(parts) == 4, 'metadata has four parts')
    for p in parts:
        check(p.get('cid') == EXPECTED_CID.get(p.get('part')), 'cid %s = %s' % (p.get('part'), EXPECTED_CID.get(p.get('part'))))
        check(p.get('seconds') == EXPECTED_SECONDS.get(p.get('part')), 'seconds %s = %s' % (p.get('part'), EXPECTED_SECONDS.get(p.get('part'))))

    completed = [p for p in parts if p.get('status') == '完成']
    pending = [p['part'] for p in parts if p.get('status') != '完成']
    print('INFO completed parts: %s; pending: %s' % ([p['part'] for p in completed], pending))
    if args.require_complete:
        check(not pending, 'all four parts complete (pending=%s)' % pending)

    total_rows = 0
    for p in completed:
        key = p['part']
        secs = p['seconds']
        print('\n--- %s · %s · cid %s · %s s ---' % (key, p['title_zh'], p['cid'], secs))
        jpath = os.path.join(SRC, key, 'BLK-008_%s_en_zh.jsonl' % key)
        check(os.path.exists(jpath), '%s en_zh.jsonl exists' % key)
        if not os.path.exists(jpath):
            continue
        rows = load_jsonl(jpath)
        total_rows += len(rows)
        check(len(rows) >= EXPECTED_BLOCKS_MIN[key], '%s bilingual blocks >= %d (got %d)' % (key, EXPECTED_BLOCKS_MIN[key], len(rows)))
        ids = [r['id'] for r in rows]
        check(len(set(ids)) == len(ids), '%s block ids unique' % key)
        check(all(i.startswith(key + '_b') for i in ids), '%s ids prefixed %s_bNNN' % (key, key))
        req = ('id', 'part', 't_start', 't_end', 'frame', 'en_raw', 'en', 'zh', 'asr_segments', 'section', 'page', 'kind', 'confidence', 'source_tier')
        missing = [r.get('id') for r in rows if any(k not in r for k in req)]
        check(not missing, '%s every row has all required fields' % key)
        bad_order = []
        prev_t = -1
        prev_end = -1
        for r in rows:
            if not (0 <= r['t_start'] < r['t_end'] <= secs + 0.01):
                bad_order.append(r['id'] + ':range')
            if r['t_start'] < prev_t or r['t_start'] + 0.01 < prev_end:
                bad_order.append(r['id'] + ':overlap/order')
            if r['t_start'] < prev_t:
                bad_order.append(r['id'] + ':not ordered')
            prev_t = r['t_start']; prev_end = r['t_end']
            if not (r['t_start'] - 0.02 <= r['frame'] <= r['t_end'] + 0.02):
                bad_order.append(r['id'] + ':frame')
        check(not bad_order, '%s timestamps ordered, non-overlapping, in [0,%d]; frame midpoint inside block (%s)' % (key, secs, bad_order[:4] or 'ok'))
        gaps = [(a['id'], b['id'], round(b['t_start'] - a['t_end'], 1)) for a, b in zip(rows, rows[1:]) if b['t_start'] - a['t_end'] > 35]
        check(not gaps, '%s no unaccounted silence gap >35 s (%s)' % (key, gaps or 'none'))
        check(rows[0]['t_start'] <= 2.0, '%s starts at opening (%.2f s)' % (key, rows[0]['t_start']))
        check(rows[-1]['t_end'] >= secs - 30, '%s ends near video end (%.2f of %d s)' % (key, rows[-1]['t_end'], secs))
        bad_text = []
        for r in rows:
            if not r['en_raw'].strip() or not r['en'].strip() or len(r['zh'].strip()) < 2 or not re.search(r'[\u4e00-\u9fff]', r['zh']):
                bad_text.append(r['id'] + ':empty')
            if len(r['en'].split()) < 0.4 * len(r['en_raw'].split()):
                bad_text.append(r['id'] + ':en-too-short')
            # very short backchannels such as "Okay. Okay, so." / "Yeah." are real blocks; only emptiness is invalid
        check(not bad_text, '%s en_raw / corrected en / Chinese zh nonempty and layered (%s)' % (key, bad_text[:5] or 'ok'))
        check(all(r['part'] == key for r in rows), '%s part field consistent' % key)
        check(all(r['source_tier'] for r in rows), '%s source_tier present' % key)
        # alignment
        align_bad = []
        for r in rows:
            sec, page = r.get('section'), r.get('page')
            if sec is not None:
                if sec not in SECTION_PAGE or page != SECTION_PAGE[sec]:
                    align_bad.append(r['id'] + ':section/page')
            elif page is not None:
                align_bad.append(r['id'] + ':page-without-section')
            if r.get('kind') not in ('exposition', 'example', 'question', 'aside', 'summary', 'qa', 'transition', 'preview'):
                align_bad.append(r['id'] + ':kind')
            if r.get('confidence') not in ('high', 'medium', 'low'):
                align_bad.append(r['id'] + ':confidence')
        check(not align_bad, '%s every block has valid section/page/kind/confidence; unpinned are null (%s)' % (key, align_bad[:4] or 'ok'))
        got_sec = {r['section'] for r in rows if r.get('section')}
        check(all(s in got_sec for s in PRIMARY[key]), '%s covers primary official sections %s (got %s)' % (key, PRIMARY[key], sorted(got_sec)))
        # timeline
        tpath = os.path.join(SRC, key, 'BLK-008_%s_timeline.jsonl' % key)
        check(os.path.exists(tpath), '%s timeline exists' % key)
        if os.path.exists(tpath):
            tl = load_jsonl(tpath)
            check(15 <= len(tl) <= 40, '%s timeline has 15–40 theme rows (got %d)' % (key, len(tl)))
            tb = []
            for i, t in enumerate(tl):
                for f in ('seq', 'part', 't0', 't1', 't0_str', 't1_str', 'kind', 'title', 'gist', 'cite'):
                    if f not in t:
                        tb.append('%d missing %s' % (i, f))
                if t.get('t1', 0) <= t.get('t0', 0):
                    tb.append('%d nonpositive' % i)
                if t.get('t0_str') != hms(t.get('t0', 0)) or t.get('t1_str') != hms(t.get('t1', 0)):
                    tb.append('%d str mismatch' % i)
                if t.get('cite') != 't=' + hms(t.get('t0', 0)):
                    tb.append('%d cite mismatch' % i)
                if t.get('part') != key:
                    tb.append('%d wrong part' % i)
                if len(str(t.get('title', ''))) > 40 or not str(t.get('gist', '')).strip():
                    tb.append('%d title/gist' % i)
                if i and (tl[i-1]['t1'] != t['t0'] or tl[i-1]['seq'] + 1 != t['seq']):
                    tb.append('%d not contiguous/sequential' % i)
            check(not tb, '%s timeline fields, strings, cite, contiguity (%s)' % (key, tb[:5] or 'ok'))
            check(tl and tl[0]['t0'] == 0 and tl[-1]['t1'] == secs, '%s timeline spans 0..%d' % (key, secs))
        nm = os.path.join(SRC, key, 'BLK-008_%s_notes_map.md' % key)
        check(os.path.exists(nm) and os.path.getsize(nm) > 300, '%s notes_map exists (>300 bytes)' % key)
        fx = os.path.join(SRC, key, 'BLK-008_%s_fixes.tsv' % key)
        check(os.path.exists(fx), '%s fixes.tsv exists' % key)
        if os.path.exists(fx):
            fl = open(fx, encoding='utf-8').read().splitlines()
            check(fl and fl[0] == 'id\tasr_raw\tcorrected\treason', '%s fixes header exact' % key)
            badfix = [l[:40] for l in fl[1:] if l.strip() and len(l.split('\t')) != 4]
            check(len(fl) - 1 >= 20 and not badfix, '%s fixes has >=20 substantive entries and 4 columns (%d rows, bad=%s)' % (key, len(fl) - 1, badfix[:2]))
            badid = [l.split('\t')[0] for l in fl[1:] if l.strip() and l.split('\t')[0] not in set(ids)]
            check(not badid, '%s fixes ids all valid (%s)' % (key, badid[:3] or 'ok'))
        # note fragment
        fragp = os.path.join(NOTES, 'lectures', key + '.tex')
        check(os.path.exists(fragp), '%s note fragment exists' % key)
        if os.path.exists(fragp):
            tex = open(fragp, encoding='utf-8').read()
            check('%%META_TABLE%%' not in tex and '%%TIMELINE_TABLE%%' not in tex, '%s fragment has no unexpanded placeholder' % key)
            subs = re.findall(r'\\subsection\{([^{}]+)\}', tex)
            check(subs == EIGHT, '%s eight subsections in fixed order (got %s)' % (key, subs))
            subsub = re.findall(r'\\subsubsection\{', tex)
            check(4 <= len(subsub) <= 8, '%s thematic subsections 4–8 (got %d)' % (key, len(subsub)))
            check(tex.count('本小节要回答的问题') >= len(subsub) and tex.count('这一节留下的东西') >= len(subsub),
                  '%s every thematic subsection has opening question and closing takeaway' % key)
            check('整理者按' in tex, '%s distinguishes organizer remarks' % key)
            ts = sorted(set(re.findall(r'\[t=(\d{2}:\d{2}:\d{2})\]', tex)))
            badt = []
            for x in ts:
                h, m, s = map(int, x.split(':'))
                tsec = h * 3600 + m * 60 + s
                if not any(int(r['t_start']) <= tsec <= r['t_end'] + 1.0 for r in rows):
                    badt.append(x)
            check(len(ts) >= 30 and not badt, '%s >=30 real video anchors, all inside block intervals (%d unique, bad=%s)' % (key, len(ts), badt[:4]))
            pts = sorted(set(int(x) for x in re.findall(r'\[p=(\d+)\]', tex)))
            check(all(1 <= x <= 18 for x in pts) and len(pts) >= 2, '%s [p=N] official PDF pages valid 1..18 (%s)' % (key, pts))
            check(not re.search(r'TODO|FIXME|待补写|XXX', tex), '%s no placeholder markers' % key)
            check(('第 %s：' % key[-1]) in tex or ('第 %d 讲' % int(key[-1])) in tex, '%s lecture heading present' % key)

    # terms
    tp = os.path.join(SRC, 'terms.tsv')
    check(os.path.exists(tp), 'source/terms.tsv exists')
    if os.path.exists(tp):
        lines = open(tp, encoding='utf-8').read().splitlines()
        check(lines[0] == '英文\t中文\t仓内术语号／依据\t说明', 'terms.tsv header four columns exact')
        check(len(lines) - 1 >= 100, 'terms.tsv >=100 entries (got %d)' % (len(lines) - 1))
        check(all(len(l.split('\t')) == 4 for l in lines[1:] if l.strip()), 'terms.tsv all rows 4 columns')
        check(sum(1 for l in lines[1:] if l.startswith('BPS scene')) == 0, 'terms.tsv sanity')
        # every cited TERM id must exist in the shared vocabulary
        terms_repo = os.path.join(paths.REPO, '01_corpus_zh', '数语规范', 'TERMS.tsv')
        if os.path.exists(terms_repo):
            valid_ids = set(l.split('\t')[0] for l in open(terms_repo, encoding='utf-8').read().splitlines()[1:] if l.strip())
            cited = set()
            for l in lines[1:]:
                m = re.search(r'\bT\d{4}\b', l.split('\t')[2])
                if m:
                    cited.add(m.group(0))
            bad = sorted(x for x in cited if x not in valid_ids)
            check(not bad, 'all %d cited TERM IDs exist in shared TERMS.tsv (bad=%s)' % (len(cited), bad[:5]))

    # main.tex + PDF
    main_tex = os.path.join(NOTES, 'main.tex')
    check(os.path.exists(main_tex), 'notes/main.tex exists')
    if os.path.exists(main_tex):
        mt = open(main_tex, encoding='utf-8').read()
        check('\\end{document}' in mt and '\\begin{document}' in mt, 'main.tex complete document')
        check('%%META_TABLE%%' not in mt and '%%TIMELINE_TABLE%%' not in mt and 'TODO' not in mt, 'main.tex no placeholder/TODO')
        for p in completed:
            check(('lectures/%s.tex' % p['part']) in mt, 'main.tex includes %s' % p['part'])
    pdf = os.path.join(NOTES, PDF_NAME)
    check(os.path.exists(pdf), 'final PDF exists: ' + PDF_NAME)
    pages = 0
    if os.path.exists(pdf):
        data = open(pdf, 'rb').read()
        check(data[:5] == b'%PDF-' and data.rstrip().endswith(b'%%EOF'), 'final PDF magic and EOF marker')
        try:
            info = subprocess.run(['pdfinfo', pdf], capture_output=True, timeout=30).stdout.decode('utf-8', 'replace')
            m = re.search(r'(?m)^Pages:\s+(\d+)', info)
            pages = int(m.group(1)) if m else 0
        except Exception:
            pages = 0
        if not pages:
            pages = len(re.findall(rb'/Type\s*/Page\b', data))
        check(pages >= 8 * max(len(completed), 1), 'final PDF pages >= 8 per completed lecture (pages=%d, completed=%d)' % (pages, len(completed)))
        # compile summary from committed metadata if present
        comp = meta.get('xelatex') or {}
        if comp:
            check(comp.get('errors') == 0, 'xelatex errors = 0 (got %s)' % comp.get('errors'))
            check(comp.get('overfull') == 0, 'xelatex overfull = 0 (got %s)' % comp.get('overfull'))
            check(comp.get('missing_characters') == 0, 'xelatex missing characters = 0 (got %s)' % comp.get('missing_characters'))
            check(comp.get('undefined') == 0, 'xelatex undefined = 0 (got %s)' % comp.get('undefined'))
            check(comp.get('pages') == pages, 'metadata.xelatex.pages matches pdfinfo (%s vs %s)' % (comp.get('pages'), pages))
            check(comp.get('passes', 0) >= 3, 'xelatex at least 3 recorded passes')

    # tools / hygiene
    for name in ('paths.py', 'fetch.py', 'grab.py', 'probe_frames.py', 'asr.py', 'segment.py', 'make_batches.py',
                 'merge_translation.py', 'align.py', 'build_notes.py', 'verify_delivery.py', 'build_aggregate.py', 'README.md'):
        fp = os.path.join(ENTRY, 'tools', name)
        check(os.path.exists(fp) and os.path.getsize(fp) > 80, 'tool exists: ' + name)
    bad_abs = []
    for dirpath, dirnames, filenames in os.walk(ENTRY):
        dirnames[:] = [d for d in dirnames if d not in ('_local', '__pycache__', '.git')]
        for fn in filenames:
            if fn.endswith(('.aux', '.log', '.out', '.synctex.gz', '.fls', '.toc')) or fn == 'main.pdf':
                continue
            fp = os.path.join(dirpath, fn)
            try:
                txt = open(fp, 'r', encoding='utf-8').read()
            except Exception:
                continue
            if re.search(r'[A-Za-z]:[\\/](?:Users|数译)', txt):
                bad_abs.append(os.path.relpath(fp, ENTRY))
    check(not bad_abs, 'no machine absolute path in committed files (%s)' % (bad_abs[:5] or 'none'))
    gi = open(os.path.join(ENTRY, '.gitignore'), encoding='utf-8').read()
    check('_local/' in gi and 'models/' in gi, '.gitignore excludes _local/ and models/')
    # tracked files under _local must be none
    try:
        r = subprocess.run(['git', 'ls-files', '--', os.path.relpath(ENTRY, paths.REPO)], cwd=paths.REPO, capture_output=True, timeout=30)
        out = r.stdout.decode('utf-8', 'replace')
        tracked_bad = [x for x in out.splitlines() if '/_local/' in x.replace('\\', '/') or x.startswith('13_lecture_notes/BLK-008_neitzke2024_bpsgeometry/_local')]
        check(not tracked_bad, 'no _local file is tracked in git (%s)' % (tracked_bad[:3] or 'none'))
    except Exception as e:
        print('INFO git ls-files check skipped:', type(e).__name__)
    for media in ('_local/media/p01/video.m4s', '_local/media/p01/audio.m4s', '_local/asr/p01/v3.json'):
        check(os.path.exists(os.path.join(ENTRY, media)), 'local-only evidence present (not committed): ' + media)
    if os.path.exists(os.path.join(SRC, 'verification.txt')):
        check(os.path.getsize(os.path.join(SRC, 'verification.txt')) > 500, 'committed verification.txt present')

    print('\nSUMMARY completed_parts=%d rows=%d pdf_pages=%d pending=%s' % (len(completed), total_rows, pages, pending))
    if FAIL:
        print('RESULT: FAIL (%d failed, %d passed)' % (len(FAIL), PASS))
        if args.write_report:
            open(os.path.join(SRC, 'verification.txt'), 'w', encoding='utf-8').write(REPORT.getvalue() if REPORT else '')
        raise SystemExit(1)
    print('RESULT: PASS (%d checks)' % PASS)
    if args.write_report and REPORT is not None:
        REPORT.write('\nRESULT: PASS (%d checks)\n' % PASS)
        open(os.path.join(SRC, 'verification.txt'), 'w', encoding='utf-8').write(REPORT.getvalue())


class Tee:
    def __init__(self):
        self.parts = []
    def write(self, s):
        self.parts.append(s)
    def getvalue(self):
        return ''.join(self.parts)


if __name__ == '__main__':
    REPORT = Tee()
    real = sys.stdout
    class W:
        def write(self, s):
            real.write(s); REPORT.write(s)
            return len(s)
        def flush(self):
            real.flush()
    sys.stdout = W()
    try:
        main()
    finally:
        sys.stdout = real
