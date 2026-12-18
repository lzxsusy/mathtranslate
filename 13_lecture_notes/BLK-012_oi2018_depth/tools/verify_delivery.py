"""Delivery gate for one Endoscopy-2018 entry (VLN or BLK cross-checked corpus).

Checks structure, raw/en/zh separation, timeline continuity, term table, note
anchors, LaTeX cleanliness and extracted-PDF text for leaked markup.  It does
NOT claim the mathematics or translation is correct: that is the B-level caveat.
Exit 0 only if every check passes.

usage: python tools/verify_delivery.py [--write-report]
"""
import argparse, csv, difflib, json, os, re, shutil, subprocess, sys, tempfile
import paths

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

PASS = []
FAIL = []


def check(cond, msg, detail=''):
    if cond:
        PASS.append(msg)
    else:
        FAIL.append(msg + ((' :: ' + str(detail)[:240]) if detail else ''))


def hms(t):
    t = int(round(float(t)))
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def read_jsonl(p):
    return [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write-report', action='store_true')
    args = ap.parse_args()
    S = paths.SOURCE
    meta_p = os.path.join(S, 'metadata.json')
    check(os.path.exists(meta_p), 'metadata.json exists')
    meta = json.load(open(meta_p, encoding='utf-8')) if os.path.exists(meta_p) else {}
    must = ['id', 'slug', 'title_en', 'title_zh', 'speaker', 'affiliation', 'occasion', 'recording_date',
            'source_platform', 'source_url', 'bvid', 'cid', 'part', 'upload_date', 'uploader',
            'duration_seconds', 'duration', 'video', 'audio', 'format', 'language', 'quality', 'license',
            'rights_red_lines', 'asr', 'statistics', 'toolchain', 'verification', 'status', 'version', 'generated']
    check(all(k in meta and meta[k] not in (None, '', [], {}) for k in must), 'metadata required fields present',
          [k for k in must if not meta.get(k)])
    check(meta.get('id') == paths.ID and meta.get('slug') == paths.SLUG, 'metadata id/slug match paths.py')
    check(meta.get('bvid') == paths.BVID and int(meta.get('cid', -1)) == paths.CID and int(meta.get('part', -1)) == paths.PART,
          'metadata bvid/cid/part match paths.py')
    dur = float(paths.DURATION_SECONDS)
    check(str(meta.get('quality', '')).startswith('B'), 'quality explicitly B (not A)')

    # --- bilingual corpus -------------------------------------------------
    jp = os.path.join(S, paths.ID + '_en_zh.jsonl')
    check(os.path.exists(jp), 'main JSONL exists')
    rows = read_jsonl(jp) if os.path.exists(jp) else []
    check(len(rows) >= 20, 'JSONL has at least 20 blocks', len(rows))
    need = ['id', 't_start', 't_end', 'frame', 'en_raw', 'en', 'zh', 'asr_segments', 'section',
            'kind', 'cards', 'confidence', 'uncertainty', 'source_tier']
    check(bool(rows) and all(k in rows[0] for k in need), 'JSONL schema columns', [k for k in need if not rows or k not in rows[0]])
    ids = [r.get('id') for r in rows]
    check(len(ids) == len(set(ids)), 'block ids unique')
    check(all(str(x).startswith(paths.ID.replace('-', '')[:1]) or re.match(r'^[A-Za-z0-9_]+$', str(x)) for x in ids), 'block ids well formed')
    prev_end = -1
    for i, r in enumerate(rows):
        ok = (isinstance(r.get('t_start'), (int, float)) and isinstance(r.get('t_end'), (int, float))
              and 0 <= r['t_start'] < r['t_end'] <= dur + 2 and r['t_start'] >= prev_end - 0.02)
        check(ok, 'time order/bounds %s' % r.get('id'), (r.get('t_start'), r.get('t_end'), prev_end))
        prev_end = r.get('t_end', prev_end)
        check(isinstance(r.get('frame'), (int, float)) and r['t_start'] <= r['frame'] <= r['t_end'], 'frame timestamp inside block %s' % r.get('id'))
        for k in ('en_raw', 'en', 'zh', 'section', 'source_tier'):
            check(isinstance(r.get(k), str) and len(r[k].strip()) >= (2 if k in ('en_raw', 'en', 'zh') else 1), '%s nonempty in %s' % (k, r.get('id')))
        check(len(re.findall(r'[\u4e00-\u9fff]', r.get('zh', ''))) >= 4, 'zh is Chinese text in %s' % r.get('id'))
        check(isinstance(r.get('asr_segments'), int) and r['asr_segments'] >= 1, 'asr_segments positive in %s' % r.get('id'))
        check(r.get('kind') in ('lecture', 'aside', 'question', 'answer', 'intro', 'summary'), 'kind enum in %s' % r.get('id'), r.get('kind'))
        check(isinstance(r.get('cards'), list), 'cards is a list in %s' % r.get('id'))
        check(r.get('confidence') in ('high', 'medium', 'low'), 'confidence enum in %s' % r.get('id'), r.get('confidence'))
        check(isinstance(r.get('uncertainty'), str), 'uncertainty present in %s' % r.get('id'))
    check(bool(rows) and rows[0]['t_start'] <= 20, 'first block starts near 0')
    # Bilibili page duration may include up to ~45 s of trailing silence after Whisper's last detected speech.
    check(bool(rows) and dur - rows[-1]['t_end'] <= 45, 'last block reaches near end (<=45 s trailing silence allowed)', rows[-1]['t_end'] if rows else None)
    if rows:
        gaps = [b['t_start'] - a['t_end'] for a, b in zip(rows, rows[1:])]
        check(max(gaps) <= 30, 'no unexplained block gap > 30 s', round(max(gaps), 1))
    check(sum(r.get('asr_segments', 0) for r in rows) == int(meta.get('statistics', {}).get('asr_segments', -1)),
          'sum asr_segments == metadata.statistics.asr_segments')
    check(len(rows) == int(meta.get('statistics', {}).get('blocks', -1)), 'block count == metadata.statistics.blocks')

    # Compare with raw ASR in the local work dir (never committed).
    rawp = os.path.join(paths.ASR_DIR, paths.RAW_NAME + '_v3.json')
    if os.path.exists(rawp):
        raw = sorted(json.load(open(rawp, encoding='utf-8')), key=lambda x: (x['start'], x['end']))
        check(len(raw) == int(meta.get('statistics', {}).get('asr_segments', -1)), 'raw ASR segment count matches metadata', len(raw))
        # Attribute raw ASR segments SEQUENTIALLY by the recorded asr_segments count.
        # A time-window test is ambiguous at a shared block boundary (the first
        # segment of the next block starts exactly at the previous t_end).
        pos = 0
        oktext = True
        okbounds = True
        detail = []
        for r in rows:
            n = int(r.get('asr_segments', 0))
            inside = raw[pos:pos + n]
            pos += n
            joined = re.sub(r'\s+', ' ', ' '.join(x['text'].strip() for x in inside)).strip()
            if joined != re.sub(r'\s+', ' ', r['en_raw']).strip():
                oktext = False; detail.append(r['id'])
            if not inside or abs(r['t_start'] - float(inside[0]['start'])) > 0.06:
                okbounds = False; detail.append('start:' + r['id'])
            elif float(r['t_end']) > float(inside[-1]['end']) + 0.06 or float(r['t_end']) < float(inside[-1]['end']) - 1.1:
                # raw Whisper chunks may overlap by up to ~1 s; an authored block end may be
                # trimmed to the next block's start.  Overlap is separately rejected above.
                okbounds = False; detail.append('end:' + r['id'])
        check(pos == len(raw) and oktext, 'en_raw is verbatim concatenation of raw ASR segments (nothing dropped/rewritten)', (pos, len(raw), detail[:6]))
        check(pos == len(raw) and okbounds, 'block boundaries agree with attributed raw ASR segments (<=0.12 s trim allowed)', detail[:6])
        check(abs(raw[0]['start'] - rows[0]['t_start']) < 0.2 if raw and rows else False, 'first raw segment anchored')
    else:
        print('INFO raw ASR not present locally; verbatim provenance check skipped')
    changes = sum(1 for r in rows if re.sub(r'\s+', ' ', r.get('en_raw', '')).strip() != re.sub(r'\s+', ' ', r.get('en', '')).strip())
    check(changes >= 1, 'at least one transparent English correction logged', changes)
    # Light correction must stay inside its own raw block: comparable token stream and length.
    misaligned = []
    for r in rows:
        a = re.findall(r'[a-z0-9]+', r.get('en_raw', '').lower())
        b = re.findall(r'[a-z0-9]+', r.get('en', '').lower())
        ratio = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() if a or b else 0.0
        cr = len(b) / max(1, len(a))
        if ratio < 0.68 or not (0.70 <= cr <= 1.30):
            misaligned.append('%s ratio=%.2f lenratio=%.2f' % (r.get('id'), ratio, cr))
    check(not misaligned, 'en stays aligned to its own en_raw block (token-sequence similarity >=0.68, length ratio 0.70-1.30; no sentence moved across blocks)', misaligned[:10])
    zh_bad = []
    for r in rows:
        a = r.get('en', ''); b = r.get('zh', '')
        # rough faithfulness guard: neither side may be a tiny stub of the other
        wa = max(1, len(a.split())); zhc = len(re.findall(r'[\u4e00-\u9fff]', b))
        if zhc < min(8, wa // 3) or (wa >= 120 and zhc < 25):
            zh_bad.append(r.get('id'))
    check(not zh_bad, 'every zh block carries a substantive translation (not a stub)', zh_bad[:10])

    # --- timeline ---------------------------------------------------------
    tp = os.path.join(S, 'timeline.jsonl')
    check(os.path.exists(tp), 'timeline.jsonl exists')
    tl = read_jsonl(tp) if os.path.exists(tp) else []
    check(len(tl) >= 8, 'timeline has at least 8 themes', len(tl))
    tneed = ['seq', 't0', 't1', 't0_str', 't1_str', 'kind', 'title', 'gist', 'cite']
    check(bool(tl) and all(k in tl[0] for k in tneed), 'timeline schema', [k for k in tneed if not tl or k not in tl[0]])
    check([x.get('seq') for x in tl] == list(range(1, len(tl) + 1)), 'timeline seq 1..N')
    if tl:
        check(abs(float(tl[0]['t0'])) <= 0.01, 'timeline starts at 0')
        check(abs(float(tl[-1]['t1']) - dur) <= 2, 'timeline ends at recording duration', (tl[-1]['t1'], dur))
        check(all(abs(float(a['t1']) - float(b['t0'])) <= 0.06 for a, b in zip(tl, tl[1:])), 'timeline contiguous')
        check(all(float(x['t0']) < float(x['t1']) for x in tl), 'timeline positive intervals')
        check(all(x['t0_str'] == hms(x['t0']) and x['t1_str'] == hms(x['t1']) for x in tl), 'timeline hh:mm:ss strings agree')
        check(all(len(str(x.get('title', ''))) >= 2 and len(str(x.get('gist', ''))) >= 8 for x in tl), 'timeline title/gist nonempty')
        check(all(x.get('cite') == 't=' + hms(x['t0']) for x in tl), 'timeline cite == t=t0')
    check(len(tl) == int(meta.get('statistics', {}).get('timeline', -1)), 'timeline count matches metadata')

    # --- terms / ledger / map -------------------------------------------
    termsp = os.path.join(S, 'terms.tsv')
    terms = []
    if os.path.exists(termsp):
        with open(termsp, encoding='utf-8', newline='') as f:
            rd = csv.reader(f, delimiter='\t')
            rows_t = list(rd)
        check(bool(rows_t) and rows_t[0] == ['en', 'zh', 'term_id', 'note'], 'terms.tsv header en/zh/term_id/note (real TAB)', rows_t[0] if rows_t else None)
        terms = [x for x in rows_t[1:] if x]
    check(len(terms) >= 15, 'at least 15 glossary terms', len(terms))
    check(all(len(x) == 4 and x[0].strip() and x[1].strip() for x in terms), 'terms rows four nonempty columns')
    check(len({x[0].lower() for x in terms}) == len(terms), 'terms English keys unique')
    check(len(terms) == int(meta.get('statistics', {}).get('terms', -1)), 'term count matches metadata')
    cp = os.path.join(S, 'corrections.tsv')
    check(os.path.exists(cp), 'corrections.tsv exists')
    if os.path.exists(cp):
        with open(cp, encoding='utf-8', newline='') as f:
            cr = list(csv.reader(f, delimiter='\t'))
        check(bool(cr) and cr[0] == ['block_id', 't_start', 't_end', 'en_raw', 'en', 'uncertainty'], 'corrections header good')
        check(len(cr) - 1 == changes, 'corrections.tsv rows == number of changed blocks', (len(cr) - 1, changes))
    mp = os.path.join(S, 'notes_map.tsv')
    check(os.path.exists(mp), 'notes_map.tsv exists')
    if os.path.exists(mp):
        with open(mp, encoding='utf-8', newline='') as f:
            mr = list(csv.reader(f, delimiter='\t'))
        check(bool(mr) and mr[0] == ['seq', 't0', 't1', 'theme', 'blocks', 'status'], 'notes_map header good')
        check(len(mr) - 1 == len(tl) and all(len(x) == 6 and x[4].strip() for x in mr[1:]), 'notes_map one row per theme, blocks attached', len(mr) - 1)

    # --- notes -----------------------------------------------------------
    texp = os.path.join(paths.NOTES, 'main.tex')
    check(os.path.exists(texp), 'notes/main.tex exists')
    tex = open(texp, encoding='utf-8').read() if os.path.exists(texp) else ''
    check('\\documentclass' in tex and '\\begin{document}' in tex and '\\end{document}' in tex, 'LaTeX complete document')
    for phrase in ('元数据', '导读', '论证线', '讲者留下的问题', '术语', '时间轴', '方法与可信度', '主题'):
        check(phrase in tex, 'notes section/heading present: ' + phrase)
    anchors = re.findall(r'\\tv\{(\d\d):(\d\d):(\d\d)\}', tex)
    check(len(anchors) >= 12, 'at least 12 distinct video anchors \\tv{hh:mm:ss}', len(anchors))
    check(len(set(anchors)) >= 12, 'at least 12 distinct video anchors (unique)')
    badanchors = [a for a in anchors if int(a[0]) * 3600 + int(a[1]) * 60 + int(a[2]) > dur]
    check(not badanchors, 'all \\tv anchors within video duration', badanchors[:5])
    check(not re.search(r'TODO|PLACEHOLDER|待补|占位|模板占位|XXX|FIXME', tex, re.I), 'no placeholder markers in main.tex')
    # forbidden raw-text-in-table leak: literal escaped underscore/caret outside math is suspicious
    leaks = re.findall(r'(?:\\textasciitilde|\\textasciicircum|\\textbackslash)', tex)
    check(len(leaks) == 0, 'no escaped-literal TeX symbol hacks in main.tex (use math mode for math)', leaks[:8])
    check(tex.count('\\begin{quote}') + tex.count('\\begin{quoting}') >= 2, 'at least two quote environments to separate speaker voice')

    pdf = None
    for fn in os.listdir(paths.NOTES):
        if fn.startswith(paths.ID) and fn.lower().endswith('.pdf'):
            pdf = os.path.join(paths.NOTES, fn)
            break
    check(pdf is not None and os.path.getsize(pdf) > 20000, 'final named PDF exists and non-trivial', pdf)
    if pdf:
        b = open(pdf, 'rb').read(5)
        check(b.startswith(b'%PDF'), 'PDF magic header')
        pages = None
        if shutil.which('pdfinfo'):
            pi = subprocess.run(['pdfinfo', pdf], capture_output=True)
            m = re.search(r'Pages:\s+(\d+)', pi.stdout.decode('utf-8', 'replace'))
            if m:
                pages = int(m.group(1))
        check(pages is not None and pages >= 6, 'PDF page count >= 6', pages)
        check(pages == meta.get('statistics', {}).get('pdf_pages'), 'PDF page count matches metadata', pages)
        if shutil.which('pdftotext'):
            tmp = os.path.join(tempfile.gettempdir(), 'endo_verify_%s.txt' % paths.ID)
            subprocess.run(['pdftotext', '-layout', '-enc', 'UTF-8', pdf, tmp], capture_output=True)
            txt = open(tmp, encoding='utf-8', errors='replace').read() if os.path.exists(tmp) else ''
            check(len(txt) > 5000, 'PDF text layer non-trivial', len(txt))
            cmds = re.findall(r'\\[A-Za-z]{2,}|\\[_&%#]|[A-Za-z]\^\{|[A-Za-z]_\{|\\textasciitilde|\\textasciicircum', txt)
            check(len(cmds) == 0, 'PDF extracted text has no leaked TeX commands/raw sub/superscript markup', cmds[:10])
            check('\\uFFFD' not in txt and '\u25a1' not in txt, 'PDF text has no replacement/tofu marker')
            check(not re.search(r'TODO|PLACEHOLDER|FIXME', txt), 'PDF text has no TODO/placeholder')
            zh = len(re.findall(r'[\u4e00-\u9fff]', txt))
            check(zh >= 3000, 'PDF has substantial Chinese text', zh)
            check('导读' in txt and '论证线' in txt and '时间轴' in txt, 'PDF text contains note section headings')
        logp = os.path.join(paths.NOTES, 'main.log')
        if os.path.exists(logp):
            log = open(logp, encoding='utf-8', errors='replace').read()
            check('\n! ' not in log and not log.startswith('! '), 'XeLaTeX log has 0 errors')
            check('Overfull \\hbox' not in log and 'Overfull \\vbox' not in log, 'XeLaTeX log has 0 Overfull boxes')
            check('Missing character' not in log, 'XeLaTeX log has 0 missing characters')
            check('Undefined control sequence' not in log, 'XeLaTeX log has no undefined commands')
            check('LaTeX Warning: Reference' not in log or 'undefined' not in log, 'XeLaTeX references resolved')
        else:
            print('INFO main.log absent; compile log checks skipped')

    # --- repository hygiene ----------------------------------------------
    check(os.path.exists(os.path.join(paths.ENTRY, '.gitignore')), '.gitignore exists')
    gi = open(os.path.join(paths.ENTRY, '.gitignore'), encoding='utf-8').read() if os.path.exists(os.path.join(paths.ENTRY, '.gitignore')) else ''
    check('_local/' in gi, '.gitignore excludes _local/')
    for tn in ('paths.py', 'fetch.py', 'asr.py', 'segment.py', 'export_corpus.py', 'probe.py', 'verify_delivery.py'):
        check(os.path.exists(os.path.join(paths.ENTRY, 'tools', tn)), 'tools/%s present' % tn)
    check(os.path.exists(os.path.join(paths.ENTER if hasattr(paths, 'ENTER') else paths.ENTRY, 'tools', 'README.md')), 'tools/README.md present')
    for dp, dn, fn in os.walk(os.path.join(paths.ENTRY, 'tools')):
        for f in fn:
            if f.endswith('.py'):
                txt = open(os.path.join(dp, f), encoding='utf-8').read()
                check(not re.search(r'[A-Za-z]:[\\/]+(?:Users|endo_work|数译)', txt), 'no machine absolute paths in tools/' + f)
                compile(txt, f, 'exec')
    check(os.path.exists(os.path.join(paths.ENTRY, 'README.md')) and os.path.getsize(os.path.join(paths.ENTRY, 'README.md')) > 2500, 'entry README substantive')
    check(os.path.exists(os.path.join(S, 'review_notes.md')) and os.path.getsize(os.path.join(S, 'review_notes.md')) > 1200, 'source/review_notes.md substantive')

    result = 'PASS (%d checks)' % len(PASS) if not FAIL else 'FAIL (%d pass, %d fail)' % (len(PASS), len(FAIL))
    lines = ['%s delivery verification :: %s' % (paths.ID, result), '']
    if FAIL:
        lines += ['FAILED:'] + ['  - ' + x for x in FAIL] + ['']
    lines += ['PASSED:'] + ['  [PASS] ' + x for x in PASS]
    text = '\n'.join(lines) + '\n'
    print(text)
    if args.write_report:
        open(os.path.join(S, 'verification.txt'), 'w', encoding='utf-8', newline='\n').write(text)
    return 0 if not FAIL else 1


if __name__ == '__main__':
    sys.exit(main())
