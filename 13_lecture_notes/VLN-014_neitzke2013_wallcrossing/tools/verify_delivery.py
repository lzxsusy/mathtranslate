"""Lightweight, dependency-free checks for the published VLN-014 package."""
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
            rows.append(json.loads(line))
    return rows


meta = json.loads((SRC / 'metadata.json').read_text(encoding='utf-8'))
for k in ('id', 'title_en', 'speaker', 'recording_date', 'source_url',
          'original_archive', 'license', 'duration'):
    check(bool(meta.get(k)), 'metadata.%s' % k)
check(meta.get('id') == 'VLN-014', 'id = VLN-014')

rows = load_jsonl(SRC / 'VLN-014_en_zh.jsonl')
check(len(rows) >= 200, 'bilingual blocks >= 200 (got %d)' % len(rows))
check(len({r['id'] for r in rows}) == len(rows), 'block ids unique')
tprev = -1
bad_order = 0
bad_text = 0
gaps = []
for r in rows:
    if not (0 <= r['t_start'] <= r['t_end'] <= 7658):
        bad_order += 1
    if r['t_start'] < tprev:
        bad_order += 1
    if not r['en'].strip() or len(r['zh'].strip()) < 2:
        bad_text += 1
    if 't_start' not in r or 't_end' not in r or 'frame' not in r:
        bad_text += 1
    tprev = r['t_start']
check(bad_order == 0, 'timestamps ordered and in range')
check(bad_text == 0, 'en/zh nonempty; t_start/t_end/frame present')
check(rows[0]['t_start'] <= 2 and rows[-1]['t_end'] >= 7640,
      'coverage from opening to ending (%.0f..%.0f s)' % (rows[0]['t_start'], rows[-1]['t_end']))
for a, b in zip(rows, rows[1:]):
    gap = b['t_start'] - a['t_end']
    # Headers keep whole seconds; natural pauses between utterances are up to ~6 s.
    # A missing translation part would leave a gap of hundreds of seconds.
    if gap > 10:
        gaps.append((a['id'], b['id'], gap))
check(not gaps, 'contiguous block coverage (gaps >10 s: %s)' % (gaps or 'none'))

tl = load_jsonl(SRC / 'timeline.jsonl')
check(len(tl) >= 40, 'timeline rows >= 40 (got %d)' % len(tl))
check(all(tl[i]['t0'] < tl[i]['t1'] for i in range(len(tl))), 'timeline positive intervals')
check(all(tl[i]['t1'] == tl[i+1]['t0'] for i in range(len(tl)-1)),
      'timeline theme intervals contiguous')
check(tl[0]['t0'] == 0 and tl[-1]['t1'] == 7657, 'timeline spans 0..7657 s')

terms = (SRC / 'terms.tsv').read_text(encoding='utf-8').splitlines()
check(len(terms) >= 40 and terms[0].startswith('英文\t'), 'terms.tsv header and >=40 entries')
check(all(len(x.split('\t')) == 4 for x in terms[1:] if x.strip()), 'terms.tsv four columns')

pdf = NOTES / 'VLN-014_穿墙现象导论_中译讲记_v1.pdf'
check(pdf.exists() and pdf.read_bytes()[:5] == b'%PDF-', 'final PDF exists with PDF magic')
if pdf.exists():
    data = pdf.read_bytes()
    pages = 0
    try:
        import subprocess
        info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, timeout=20)
        m = re.search(rb'(?m)^Pages:\s+(\d+)', info.stdout)
        pages = int(m.group(1)) if m else 0
    except Exception:
        pass
    if not pages:
        # Some XeTeX builds put page objects in compressed object streams.
        pages = len(re.findall(rb'/Type\s*/Page\b', data))
    check(pages >= 15, 'final PDF has >=15 pages (found %d)' % pages)
    check(data.rstrip().endswith(b'%%EOF'), 'final PDF has EOF marker')
tex = (NOTES / 'main.tex').read_text(encoding='utf-8')
check('\\end{document}' in tex and 'VLN-014' in tex, 'main.tex complete')
check(not re.search(r'TODO|FIXME|式 \(5\.\?\)', tex), 'no placeholder markers in main.tex')

for name in ('paths.py', 'asr.py', 'fetch.py', 'grab.py', 'scan_slides.py', 'verify_delivery.py'):
    p = ROOT / 'tools' / name
    text = p.read_text(encoding='utf-8') if p.exists() else ''
    check(bool(text), 'tool exists: ' + name)
    bad = re.search(r'[A-Za-z]:[\\/](?:Users|数译)', text)
    check(not bad, 'no machine absolute path in ' + name)

gi = (ROOT / '.gitignore').read_text(encoding='utf-8')
check('_local/' in gi, '.gitignore excludes _local/')
for p in (ROOT / 'README.md', ROOT / 'tools' / 'README.md', SRC / 'review_notes.md',
          SRC / 'VLN-014_en_zh.md', SRC / 'VLN-014_zh_全译.md'):
    check(p.exists() and p.stat().st_size > 200, 'deliverable present: ' + p.relative_to(ROOT).as_posix())

print('\nSUMMARY records=%d en_words=%d zh_chars=%d timeline=%d terms=%d pdf_bytes=%s'
      % (len(rows), sum(len(r['en'].split()) for r in rows),
         sum(len(r['zh']) for r in rows), len(tl), len(terms) - 1,
         pdf.stat().st_size if pdf.exists() else 0))
if fail:
    print('RESULT: FAIL (%d checks)' % len(fail))
    raise SystemExit(1)
print('RESULT: PASS')
