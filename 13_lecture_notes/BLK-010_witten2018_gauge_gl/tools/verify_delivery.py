"""Lightweight checks for the published BLK-010 package (no network/model)."""
from pathlib import Path
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'source'
NOTES = ROOT / 'notes'
fail = []


def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok:
        fail.append(msg)


def load_jsonl(p):
    rows = []
    for i, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1):
        if line.strip():
            try:
                rows.append(json.loads(line))
            except Exception as e:
                fail.append('%s:%d %s' % (p.name, i, e))
    return rows


meta = json.loads((SRC / 'metadata.json').read_text(encoding='utf-8'))
for k in ('id', 'title_en', 'speaker', 'recording_date', 'source_url',
          'original_archive', 'license', 'duration', 'format'):
    check(bool(meta.get(k)), 'metadata.%s' % k)
check(meta.get('id') == 'BLK-010', 'id = BLK-010')
check(meta.get('speaker') == 'Edward Witten', 'speaker = Edward Witten')
check(meta.get('snapshot_pdf', {}).get('board_images') == 82, '82 official board snapshots recorded')

rows = load_jsonl(SRC / 'BLK-010_en_zh.jsonl')
check(len(rows) >= 110, 'bilingual blocks >= 110 (got %d)' % len(rows))
check(len({r['id'] for r in rows}) == len(rows), 'block ids unique')
check([r['id'] for r in rows] == ['B%04d' % i for i in range(1, len(rows) + 1)], 'block ids consecutive')
tprev = -1
bad_order = 0
bad_text = 0
gaps = []
for r in rows:
    if not (0 <= r['t_start'] <= r['t_end'] <= 3917):
        bad_order += 1
    if r['t_start'] < tprev:
        bad_order += 1
    if not (len(r['en'].strip()) >= 20 and len(r['zh'].strip()) >= 10):
        bad_text += 1
    if not all(k in r for k in ('t_start', 't_end', 'frame', 'source_tier')):
        bad_text += 1
    tprev = r['t_start']
check(bad_order == 0, 'timestamps ordered and in range')
check(bad_text == 0, 'en/zh substantive; required fields present')
if rows:
    check(rows[0]['t_start'] <= 2 and rows[-1]['t_end'] >= 3850,
          'coverage from opening to ending (%.0f..%.0f s)' % (rows[0]['t_start'], rows[-1]['t_end']))
for a, b in zip(rows, rows[1:]):
    gap = b['t_start'] - a['t_end']
    if gap > 25:
        gaps.append((a['id'], b['id'], gap))
check(not gaps, 'contiguous block coverage (silent ASR pauses >25 s: %s)' % (gaps or 'none'))
check(all(0 < len(r['en'].split()) and len(r['zh']) > 0 for r in rows), 'no empty translations')

tl = load_jsonl(SRC / 'timeline.jsonl')
check(len(tl) >= 16, 'timeline rows >= 16 (got %d)' % len(tl))
check(all(tl[i]['t0'] < tl[i]['t1'] for i in range(len(tl))), 'timeline positive intervals')
check(all(tl[i]['t1'] == tl[i + 1]['t0'] for i in range(len(tl) - 1)),
      'timeline theme intervals contiguous')
check(tl[0]['t0'] == 0 and tl[-1]['t1'] == 3916, 'timeline spans 0..3916 s')
check(all(x.get('title') and x.get('gist') and x.get('cite') for x in tl), 'timeline title/gist/cite present')

terms = (SRC / 'terms.tsv').read_text(encoding='utf-8').splitlines()
check(len(terms) >= 41 and terms[0].startswith('英文\t'), 'terms.tsv header and >=40 entries')
check(all(len(x.split('\t')) == 4 for x in terms[1:] if x.strip()), 'terms.tsv four columns')

pdfs = list(NOTES.glob('BLK-010_*中译讲记_v1.pdf'))
check(len(pdfs) == 1, 'one named final PDF in notes/')
pdf = pdfs[0] if pdfs else NOTES / 'BLK-010_witten2018_中译讲记_v1.pdf'
check(pdf.exists() and pdf.read_bytes()[:5] == b'%PDF-', 'final PDF exists with PDF magic')
pages = 0
if pdf.exists():
    import subprocess
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, timeout=30)
    m = re.search(rb'(?m)^Pages:\s+(\d+)', info.stdout)
    pages = int(m.group(1)) if m else 0
    check(pages >= 12, 'final PDF has >=12 pages (found %d)' % pages)
    data = pdf.read_bytes()
    check(data.rstrip().endswith(b'%%EOF'), 'final PDF has EOF marker')
tex = (NOTES / 'main.tex').read_text(encoding='utf-8')
check('\\end{document}' in tex and 'BLK-010' in tex, 'main.tex complete and identifies BLK-010')
check(not re.search(r'TODO|FIXME|待补|占位', tex), 'no placeholder markers in main.tex')
for name in ('paths.py', 'asr.py', 'fetch.py', 'grab.py', 'verify_delivery.py'):
    p = ROOT / 'tools' / name
    text = p.read_text(encoding='utf-8') if p.exists() else ''
    check(bool(text), 'tool exists: ' + name)
    check(not re.search(r'[A-Za-z]:[\\/](?:Users|数译)', text), 'no machine absolute path in ' + name)
gi = (ROOT / '.gitignore').read_text(encoding='utf-8')
check('_local/' in gi, '.gitignore excludes _local/')
for p in (ROOT / 'README.md', ROOT / 'tools' / 'README.md', SRC / 'review_notes.md',
          SRC / 'BLK-010_en_zh.md', SRC / 'BLK-010_zh_全译.md'):
    check(p.exists() and p.stat().st_size > 200, 'deliverable present: ' + p.relative_to(ROOT).as_posix())

print('\nSUMMARY records=%d en_words=%d zh_chars=%d timeline=%d terms=%d pdf_pages=%s pdf_bytes=%s'
      % (len(rows), sum(len(r['en'].split()) for r in rows),
         sum(len(r['zh']) for r in rows), len(tl), len(terms) - 1, pages,
         pdf.stat().st_size if pdf.exists() else 0))
if fail:
    print('RESULT: FAIL (%d checks)' % len(fail))
    raise SystemExit(1)
print('RESULT: PASS')
