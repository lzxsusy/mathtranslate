"""Offline structural QA for VLN-020 (published layer only).

    python tools/verify_delivery.py

Checks the 14 metadata fields, eight note sections, corpus blocks and raw
coverage indices, timeline continuity, terminology IDs against the repository
termbase, slide-state table, PDF text, and the no-media/no-absolute-path
red lines.  PASS is delivery QA; it is NOT a human math review or gold label.
"""
import collections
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


def main():
    E, S, N = paths.ENTRY, paths.SOURCE, paths.NOTES
    PDF = os.path.join(N, 'VLN-020_韦伊猜想与平展上同调_中文讲记_v1.pdf')
    for rel in ['README.md', '.gitignore', 'notes/main.tex', 'source/VLN-020_zh.jsonl',
                'source/VLN-020_zh.md', 'source/terms.tsv', 'source/timeline.jsonl',
                'source/metadata.json', 'source/review_notes.md', 'source/slides_shown.tsv',
                'source/corrections.tsv', 'tools/README.md', 'tools/paths.py', 'tools/asr.py',
                'tools/fetch.py', 'tools/scan_slides.py', 'tools/build_states.py',
                'tools/build_corpus.py', 'tools/verify_delivery.py']:
        ok(os.path.isfile(os.path.join(E, rel)) and os.path.getsize(os.path.join(E, rel)) > 0, 'missing/empty ' + rel)
    meta = json.load(open(os.path.join(S, 'metadata.json'), encoding='utf-8'))
    rows = [json.loads(x) for x in open(os.path.join(S, 'VLN-020_zh.jsonl'), encoding='utf-8') if x.strip()]
    st = meta['statistics']
    ok(len(rows) == st['blocks'] == 28, 'block count')
    need = {'id', 'part', 't_start', 't_end', 'frame', 'logical_frame', 'zh_raw', 'zh', 'raw_idx',
            'raw_segments', 'section', 'kind', 'confidence', 'uncertainty', 'source_tier', 'asr_mean_logprob'}
    by_part = collections.defaultdict(list)
    for i, r in enumerate(rows, 1):
        ok(set(r) == need, '%s fields differ' % r.get('id'))
        ok(r['id'] == 'B%04d' % i, 'id sequence at %d' % i)
        ok(r['part'] in ('p01', 'p02'), r['id'] + ' part')
        ok(isinstance(r['t_start'], (int, float)) and r['t_end'] > r['t_start'], r['id'] + ' time')
        ok(isinstance(r['raw_idx'], list) and r['raw_segments'] == len(r['raw_idx']), r['id'] + ' raw count')
        ok(bool(r['zh'].strip()) and len(re.findall(r'[\u4e00-\u9fff]', r['zh'])) >= 8, r['id'] + ' zh too short')
        ok(r['confidence'] in ('high', 'medium', 'low'), r['id'] + ' confidence')
        ok(r['kind'] in ('intro', 'content', 'aside', 'closing', 'gap'), r['id'] + ' kind')
        ok(r['section'].startswith('S'), r['id'] + ' section')
        ok(not re.search(r'TODO|FIXME|占位|\[stub\]', r['zh'], re.I), r['id'] + ' stub')
        ok((r['frame'] is None) == (r['kind'] == 'gap'), r['id'] + ' frame/gap mismatch')
        ok(r['frame'] is None or (isinstance(r['frame'], int) and 1 <= r['frame'] <= 90 and r['frame'] != 38), r['id'] + ' frame')
        ok(r['source_tier'].strip() != '', r['id'] + ' tier')
        by_part[r['part']].append(r)
    ok(set(by_part) == {'p01', 'p02'}, 'parts')
    for part, rs in sorted(by_part.items()):
        last = 0.0
        inds = []
        for r in rs:
            ok(abs(r['t_start'] - last) < 0.02, '%s %s gap/overlap %.3f vs %.3f' % (part, r['id'], last, r['t_start']))
            last = r['t_end']
            inds += r['raw_idx']
        ok(inds == list(range(len(inds))), part + ' raw_idx not exact coverage')
        ok(inds == list(range(st['raw_segments_by_part'][part])), part + ' raw segment count')
        ok(abs(last - meta['audio_stream_seconds'][part]) < 0.1, part + ' endpoint')
    ok(st['raw_segments'] == sum(st['raw_segments_by_part'].values()), 'raw total')
    ok(all(st['confidence'].get(k) == sum(r['confidence'] == k for r in rows) for k in ('high', 'medium', 'low')), 'confidence counts')
    ok(st['zh_chars'] == sum(len(re.findall(r'[\u4e00-\u9fff]', r['zh'])) for r in rows), 'zh char count')
    # Optional local raw check: published zh_raw must be exact concatenation.
    for part, rs in by_part.items():
        rawp = os.path.join(paths.ASR_DIR, part + '_v3.json')
        if os.path.isfile(rawp):
            raw = json.load(open(rawp, encoding='utf-8'))
            ok(len(raw) == st['raw_segments_by_part'][part], part + ' local raw rows')
            for r in rs:
                want = ' '.join(raw[i]['text'].strip() for i in r['raw_idx'] if raw[i]['text'].strip())
                ok(r['zh_raw'].strip() == want, r['id'] + ' zh_raw differs from raw')
    # Human-readable edition
    md = open(os.path.join(S, 'VLN-020_zh.md'), encoding='utf-8').read()
    for r in rows:
        ok(('### ' + r['id'] + ' ') in md, 'md missing ' + r['id'])
    ok(md.count('\n## S') == len(set(r['section'] for r in rows)), 'md section count')
    # Timeline
    tl = [json.loads(x) for x in open(os.path.join(S, 'timeline.jsonl'), encoding='utf-8') if x.strip()]
    ok(len(tl) == st['timeline'] == 28, 'timeline count')
    for part in ('p01', 'p02'):
        pts = [x for x in tl if x['part'] == part]
        ok(abs(pts[0]['t0']) < 0.01 and abs(pts[-1]['t1'] - meta['audio_stream_seconds'][part]) < 0.1, part + ' timeline endpoints')
        for a, b in zip(pts, pts[1:]):
            ok(abs(a['t1'] - b['t0']) < 0.01, part + ' timeline gap')
        for x in pts:
            ok(x['title'] and x['gist'] and x['cite'], 'timeline row fields')
    # Terms
    tr = list(csv.reader(open(os.path.join(S, 'terms.tsv'), encoding='utf-8', newline=''), delimiter='\t'))
    ok(tr[0] == ['en', 'zh', 'term_id', 'note'], 'terms header')
    ids = set()
    tb = os.path.join(paths.REPO, '01_corpus_zh', '数语规范', 'TERMS.tsv')
    for x in csv.DictReader(open(tb, encoding='utf-8-sig', newline=''), delimiter='\t'):
        ids.add(x['术语ID'])
    for row in tr[1:]:
        ok(len(row) == 4 and all(c.strip() for c in row), 'terms malformed: %r' % (row,))
        ok(row[2] == '本条目新增' or row[2] in ids, 'unknown term id: ' + (row[2] if len(row) > 2 else '?'))
    ok(len(tr) - 1 == st['terms'] == 59, 'term count')
    existing = sum(x[2] in ids for x in tr[1:])
    ok(existing == st['terms_existing_ids'], 'existing term id count')
    # Slide states
    sr = list(csv.DictReader(open(os.path.join(S, 'slides_shown.tsv'), encoding='utf-8', newline=''), delimiter='\t'))
    ok(len(sr) == st['slide_rows'] == 137, 'slide table rows')
    slides = [x for x in sr if x['pdf_page']]
    gaps = [x for x in sr if not x['pdf_page']]
    ok(len(slides) == st['slide_states'] == 134 and len(gaps) == st['non_slide_gaps'] == 3, 'slide state counts')
    pages = [int(x['pdf_page']) for x in slides]
    ok(set(pages) == set(range(1, 91)) - {38} and len(set(pages)) == 89, 'shown page set')
    for part in ('p01', 'p02'):
        pts = [x for x in sr if x['part'] == part]
        for a, b in zip(pts, pts[1:]):
            ok(abs(float(a['t_end']) - float(b['t_start'])) < 0.02, part + ' slide table not contiguous')
    # Notes and PDF
    ok(os.path.isfile(PDF) and open(PDF, 'rb').read(5) == b'%PDF-', 'final PDF missing')
    tex = open(os.path.join(N, 'main.tex'), encoding='utf-8').read()
    ok(len(re.findall(r'^\\section\{', tex, flags=re.M)) == 8, 'notes main sections != 8')
    ok(len(re.findall(r'^\\subsection\{', tex, flags=re.M)) == 8, 'notes thematic subsections != 8')
    for k in ['元数据摘要', '导读', '论证线', '主题小节', '讲者留下的问题', '术语与记号表', '时间轴', '方法与可信度']:
        ok(k in tex, 'notes missing ' + k)
    ok('??' not in tex and '%%TERMS_ROWS%%' not in tex, 'TeX has unresolved placeholder')
    import pymupdf as fitz
    d = fitz.open(PDF)
    npages = len(d)
    ok(npages == meta['notes']['pages'] == st['pdf_pages'], 'PDF page count metadata')
    txt = '\n'.join(p.get_text() for p in d)
    for needle in ['韦伊猜想与平展上同调', 'Weil I', 'Poincar', '权', 'Frobenius', 'Riemann']:
        ok(needle in txt, 'PDF extraction missing ' + needle)
    ok('??' not in txt, 'PDF contains unresolved reference ??')
    for k in ['id', '题名', '讲者/机构', '场合', '日期', '来源', '时长', '讲义规模', '语言', '提取日期', '工具链', '质量等级', '权利', '复核']:
        ok(k in tex and k in open(os.path.join(E, 'README.md'), encoding='utf-8').read(), '14-field card missing ' + k)
    # No personal desktop absolute paths in committed scripts/docs. Only generic examples allowed.
    forbidden = re.compile(r'(?:[A-Za-z]:\\\\?Users|[A-Za-z]:\\\\?数译|[A-Za-z]:/Users|[A-Za-z]:/数译)')
    for fn in os.listdir(os.path.join(E, 'tools')):
        if fn.endswith(('.py', '.md')):
            t = open(os.path.join(E, 'tools', fn), encoding='utf-8').read()
            ok(not forbidden.search(t), 'personal absolute path in tools/' + fn)
    ok('_local/' in open(os.path.join(E, '.gitignore'), encoding='utf-8').read(), '.gitignore misses _local/')
    for dp, dn, fn in os.walk(E):
        if os.path.abspath(dp).startswith(os.path.join(E, '_local')):
            continue
        for x in fn:
            ok(not x.lower().endswith(('.m4s', '.mp4', '.wav', '.mp3', '.mov', '.srt', '.jsonl.live')), 'raw media in published layer: ' + x)
            if x.lower().endswith('.pdf'):
                allowed = {os.path.abspath(PDF), os.path.abspath(os.path.join(N, 'main.pdf'))}
                ok(os.path.abspath(os.path.join(dp, x)) in allowed, 'unexpected PDF outside final notes: ' + x)
    if fail:
        print('\nRESULT: FAIL checks=%d failures=%d' % (checks, len(fail)))
        for x in fail[:30]:
            print(' -', x)
        return 1
    print('RESULT: PASS checks=%d blocks=%d raw_segments=%d timeline=%d terms=%d(existing ids=%d) slide_rows=%d pdf_pages=%d' % (
        checks, len(rows), st['raw_segments'], len(tl), len(tr) - 1, existing, len(sr), npages))
    print('confidence:', st['confidence'], 'zh_chars=', st['zh_chars'], 'raw_chars=', st['raw_chars'])
    return 0


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
    raise SystemExit(main())
