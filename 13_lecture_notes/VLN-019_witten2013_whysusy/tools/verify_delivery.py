"""Offline delivery check for VLN-019 (published layer, no network/model call).

  python tools/verify_delivery.py

Checks structure, time monotonicity, nonempty en/zh, confidence vocabulary,
timeline continuity, four-column terms plus real T-ids, metadata statistics,
PDF presence/page count, eight main note sections, and absence of personal
absolute paths in committed tools.  A PASS is structural QA, not human review
of the mathematics or a substitute for listening to the recording.
"""
import csv
import json
import os
import re
import sys

import paths

checks = 0
fail = []


def ok(cond, msg):
    global checks
    checks += 1
    if not cond:
        fail.append(msg)
        print('FAIL:', msg)


ENTRY = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SRC = os.path.join(ENTRY, 'source')
PDF = os.path.join(ENTRY, 'notes', 'VLN-019_超对称为何与众不同_中译讲记_v1.pdf')


def main():
    for rel in ['README.md', '.gitignore', 'notes/main.tex',
                'source/VLN-019_en_zh.jsonl', 'source/VLN-019_en_zh.md',
                'source/VLN-019_zh_全译.md', 'source/terms.tsv', 'source/timeline.jsonl',
                'source/metadata.json', 'source/review_notes.md', 'source/slides_shown.tsv',
                'source/corrections.tsv', 'tools/README.md', 'tools/paths.py',
                'tools/asr.py', 'tools/fetch.py', 'tools/scan_slide_changes.py',
                'tools/match_slides.py', 'tools/build_corpus.py', 'tools/verify_delivery.py']:
        ok(os.path.isfile(os.path.join(ENTRY, rel)) and os.path.getsize(os.path.join(ENTRY, rel)) > 0,
           'missing/empty ' + rel)
    rows = [json.loads(x) for x in open(os.path.join(SRC, 'VLN-019_en_zh.jsonl'), encoding='utf-8') if x.strip()]
    ok(len(rows) == 225, 'block count != 225: %d' % len(rows))
    need = {'id', 't_start', 't_end', 'frame', 'en_raw', 'en', 'zh', 'raw_idx', 'asr_segments',
            'section', 'kind', 'confidence', 'uncertainty', 'source_tier'}
    prev = 0.0
    rawidx = []
    for i, r in enumerate(rows, 1):
        ok(set(r) == need, '%s fields differ' % r.get('id'))
        ok(r['id'] == 'B%04d' % i, 'id sequence at %d' % i)
        ok(isinstance(r['t_start'], (int, float)) and isinstance(r['t_end'], (int, float)) and r['t_end'] > r['t_start'], r['id'] + ' bad time')
        ok(r['t_start'] >= prev - 1e-6, r['id'] + ' overlaps previous')
        prev = r['t_end']
        ok(r['frame'] is None or (isinstance(r['frame'], int) and 1 <= r['frame'] <= 94), r['id'] + ' bad frame')
        ok(bool(r['en_raw'].strip()) and bool(r['en'].strip()) and bool(r['zh'].strip()), r['id'] + ' empty text')
        ok(not re.search(r'TODO|FIXME|待译|占位|\[stub\]', r['en'] + r['zh'], re.I), r['id'] + ' stub marker')
        ok(len(re.findall(r'[\u4e00-\u9fff]', r['zh'])) >= 3, r['id'] + ' zh has too few Chinese chars')
        ok(r['confidence'] in ('high', 'medium', 'low'), r['id'] + ' confidence')
        ok(r['asr_segments'] == len(r['raw_idx']), r['id'] + ' raw count')
        ok(r['kind'] in ('intro', 'content', 'announcement', 'qa', 'closing'), r['id'] + ' kind')
        ok(bool(r['section'].startswith('S0')), r['id'] + ' section')
        rawidx.extend(r['raw_idx'])
    ok(rawidx == list(range(535)), 'raw ASR indices do not cover 0..534 exactly once')
    ok(rows[0]['t_start'] == 0.0 and rows[-1]['t_end'] == 2281.06, 'corpus endpoints')
    ok(sum(1 for r in rows if r['frame'] is None) >= 30, 'camera/null-frame blocks')
    ok(max(r['frame'] or 0 for r in rows) == 94, 'frame max should be 94')
    # markdown exports
    md = open(os.path.join(SRC, 'VLN-019_en_zh.md'), encoding='utf-8').read()
    zh = open(os.path.join(SRC, 'VLN-019_zh_全译.md'), encoding='utf-8').read()
    for r in rows:
        ok(r['id'] in md, 'bilingual md missing ' + r['id'])
        ok(r['id'] in zh, 'zh export missing ' + r['id'])
    ok(md.count('\n## S0') == 8, 'bilingual md section count')
    ok(zh.count('\n## S0') == 8, 'zh md section count')
    # timeline
    tl = [json.loads(x) for x in open(os.path.join(SRC, 'timeline.jsonl'), encoding='utf-8') if x.strip()]
    ok(len(tl) >= 15, 'timeline short')
    ok(tl[0]['t0'] == 0.0 and abs(tl[-1]['t1'] - rows[-1]['t_end']) < 1e-6, 'timeline endpoints')
    for a, b in zip(tl, tl[1:]):
        ok(abs(a['t1'] - b['t0']) < 1e-6, 'timeline gap seq%d/%d' % (a['seq'], b['seq']))
    for i, t in enumerate(tl, 1):
        ok(t['seq'] == i and t['title'] and t['gist'] and t['cite'], 'timeline row %d' % i)
    # terms + termbase
    with open(os.path.join(SRC, 'terms.tsv'), encoding='utf-8', newline='') as f:
        tr = list(csv.reader(f, delimiter='\t'))
    ok(tr[0] == ['en', 'zh', 'term_id', 'note'], 'terms header')
    ids = set()
    tb = os.path.join(paths.REPO, '01_corpus_zh', '数语规范', 'TERMS.tsv')
    if os.path.isfile(tb):
        for x in csv.DictReader(open(tb, encoding='utf-8-sig'), delimiter='\t'):
            ids.add(x['术语ID'])
    for row in tr[1:]:
        ok(len(row) == 4 and all(c.strip() for c in row), 'terms row malformed: %r' % (row,))
        ok(row[2] == '本条目新增' or row[2] in ids, 'term id not in termbase: ' + row[2])
    ok(len(tr) - 1 >= 40, 'too few terms')
    # metadata
    meta = json.load(open(os.path.join(SRC, 'metadata.json'), encoding='utf-8'))
    for k in ['id', 'slug', 'title_en', 'speaker', 'occasion', 'source_url', 'bvid', 'cid', 'part',
              'duration_seconds', 'video', 'asr', 'frame_alignment', 'statistics', 'quality', 'toolchain']:
        ok(k in meta, 'metadata missing ' + k)
    st = meta.get('statistics', {})
    ok(st.get('blocks') == len(rows), 'metadata block count')
    ok(st.get('raw_segments') == 535, 'metadata raw segments')
    ok(st.get('timeline') == len(tl), 'metadata timeline count')
    ok(st.get('terms') == len(tr) - 1, 'metadata term count')
    ok(st.get('asr_segments') is None or st.get('asr_segments') == 535, 'metadata asr_segments')
    ok(all(st.get('confidence', {}).get(k) == sum(1 for r in rows if r['confidence'] == k) for k in ('high', 'medium', 'low')), 'metadata confidence counts')
    # shown slides
    with open(os.path.join(SRC, 'slides_shown.tsv'), encoding='utf-8', newline='') as f:
        sr = list(csv.DictReader(f, delimiter='\t'))
    ok(len(sr) == 98, 'slides_shown should have 98 display states incl revisits: %d' % len(sr))
    pages = [int(x['pdf_page']) for x in sr]
    ok(len(set(pages)) == 94 and min(pages) == 1 and max(pages) == 94, 'shown page set')
    ok(pages[:8] == [1, 2, 3, 4, 5, 6, 5, 4], 'early revisit sequence')
    for a, b in zip(sr, sr[1:]):
        ok(abs(float(a['t_end']) - float(b['t_start'])) < 1e-6, 'shown states not contiguous')
    # PDF and notes
    ok(os.path.isfile(PDF) and open(PDF, 'rb').read(5) == b'%PDF-', 'final PDF missing/magic')
    tex = open(os.path.join(ENTRY, 'notes', 'main.tex'), encoding='utf-8').read()
    ok(len(re.findall(r'^\\section\{', tex, flags=re.M)) == 8, 'notes should have 8 main sections')
    ok(len(re.findall(r'^\\subsection\{', tex, flags=re.M)) == 8, 'notes should have 8 thematic/Q&A subsections')
    for k in ['元数据摘要', '导读', '论证线', '主题小节', '讲者留下的问题与明说的边界', '术语与记号表', '时间轴', '方法与可信度']:
        ok(k in tex, 'notes missing section ' + k)
    try:
        import fitz
        d = fitz.open(PDF)
        ok(len(d) >= 15, 'PDF unexpectedly short: %d' % len(d))
        txt = '\n'.join(p.get_text() for p in d)
        ok('超对称为何与众不同' in txt and 'Goldstone' in txt and 'Stokes' in txt, 'PDF text extraction sanity')
        meta['notes'] = {'pdf': os.path.basename(PDF), 'tex': 'notes/main.tex', 'pages': len(d)}
    except ImportError:
        print('NOTE: PyMuPDF unavailable, skipped PDF page count')
    # tools must not hardcode personal absolute paths
    forbidden = re.compile(r'(?:[A-Za-z]:\\\\?Users|[A-Za-z]:\\\\?数译|[A-Za-z]:/Users|[A-Za-z]:/数译)')
    for fn in os.listdir(os.path.join(ENTRY, 'tools')):
        if fn.endswith(('.py', '.md')):
            t = open(os.path.join(ENTRY, 'tools', fn), encoding='utf-8').read()
            ok(not forbidden.search(t), 'personal absolute path in tools/' + fn)
    ok('_local/' in open(os.path.join(ENTRY, '.gitignore'), encoding='utf-8').read(), '.gitignore misses _local/')
    # local raw files, if present, must stay under _local and not source/notes
    for dp, dn, fn in os.walk(ENTRY):
        if os.path.abspath(dp).startswith(os.path.join(ENTRY, '_local')):
            continue
        for x in fn:
            ok(not x.lower().endswith(('.m4s', '.mp4', '.wav', '.mp3', '.mov', '.srt')), 'raw media in published layer: ' + x)
            if x.lower().endswith('.pdf'):
                # notes/main.pdf is the gitignored build intermediate emitted by
                # xelatex/latex_look; the named copy is the published deliverable.
                allowed = {os.path.abspath(PDF), os.path.abspath(os.path.join(ENTRY, 'notes', 'main.pdf'))}
                ok(os.path.abspath(os.path.join(dp, x)) in allowed, 'unexpected PDF outside final notes: ' + x)
    if fail:
        print('\nRESULT: FAIL  checks=%d failures=%d' % (checks, len(fail)))
        for x in fail[:30]:
            print(' -', x)
        return 1
    print('RESULT: PASS  checks=%d' % checks)
    print('corpus blocks=%d raw_segments=535 raw_words=%d zh_chars=%d timeline=%d terms=%d pdf_pages=%s' %
          (len(rows), st['raw_words'], st['zh_chars'], len(tl), len(tr) - 1, meta.get('notes', {}).get('pages', '?')))
    print('confidence:', st['confidence'], 'changed_blocks:', st['changed_blocks'])
    return 0


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
    raise SystemExit(main())
