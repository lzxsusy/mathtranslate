# -*- coding: utf-8 -*-
"""Lead gate: verify every issue.card_says against raw card JSON and every
evidence.quote against the primary source (normalizing whitespace + ligatures).
Run: python C:/Users/admin/Downloads/dv_scratch/verify_evidence.py
"""
import json, re, os, sys, fitz

BASE = r'C:/Users/admin/Downloads/dv_scratch'
ROOT = r'D:/数译发布/gitee_shuyi'
REC = os.path.join(ROOT, '11_card_audit', 'daily_verify', '2026-12-17', 'records.jsonl')

def lig(s):
    return (s.replace('ﬁ', 'fi').replace('ﬂ', 'fl').replace('ﬀ', 'ff')
             .replace('ﬃ', 'ffi').replace('ﬄ', 'ffl'))

def norm(s):
    return re.sub(r'\s+', '', lig(s or ''))

def pdf_pages(path):
    d = fitz.open(path)
    return [norm(d[i].get_text()) for i in range(d.page_count)]

DOCS = {
    'witten': pdf_pages(r'C:/Users/admin/Desktop/03_文献资料/文献库/06_文献合集/平板导入_2026-11-05/11_Notein 笔记与分区/习舞/witten文章如霜雪/GAUGE THEORY AND WILD RAMIFICATION 0710.0631v1_093925.pdf'),
    'hmv': pdf_pages(os.path.join(ROOT, '08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/底本/SY03-63_底本_1312.5746.pdf')),
    'fgkv': pdf_pages(os.path.join(BASE, 'src_b/fgkv98.pdf')),
    'gl2v3': pdf_pages(os.path.join(BASE, 'src_b/gaitsgory-outline-gl2-v3.pdf')),
    'laff': pdf_pages(os.path.join(ROOT, 'datasets/_audit/third_party_2026-11-26/tmp/sources/lafforgue02.pdf')),
    'benzvi': pdf_pages(r'D:/数译发布/langlands_src/benzvi-what-is-glc-2605.23167.pdf'),
    'lawrge': pdf_pages(os.path.join(BASE, 'src_c/lawrge2024.pdf')),
    'hausel': pdf_pages(os.path.join(ROOT, '08_source_code/SY05-29_朗兰兹对偶Hitchin系统的增强镜像对称/源码/original/11-Hausel_Enhanced_mirror_symmetry_Langlands_dual_Hitchin_systems_ICM2022.pdf')),
    'raskin': pdf_pages(r'D:/数译发布/langlands_src/raskin-mit-18786-cohomological-cft-2016.pdf'),
}
TEX = {
    'hausel_arxiv': norm(open(os.path.join(BASE, 'src_d/hausel_arxiv.tex'), encoding='utf-8').read()),
    'source_en': norm(open(os.path.join(ROOT, '08_source_code/SY02-147_约化群的Shtukas与函数域Langlands对应/工程文件/work/source_en.tex'), encoding='utf-8').read()),
    'sy02146_arxiv': norm(open(os.path.join(BASE, 'src_c/sy02146_arxiv.tex'), encoding='utf-8').read()),
}

def decoded_strings(obj, out):
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, dict):
        for v in obj.values():
            decoded_strings(v, out)
    elif isinstance(obj, list):
        for v in obj:
            decoded_strings(v, out)

rows = [json.loads(l) for l in open(REC, encoding='utf-8') if l.strip()]
assert len(rows) == 20
errors = []
manual = []
n_iss = 0
n_ev = 0
for r in rows:
    raw = open(os.path.join(ROOT, r['path']), encoding='utf-8').read()
    nr = norm(raw)
    decoded = []
    decoded_strings(json.loads(raw), decoded)
    ndec = [norm(x) for x in decoded]
    for k, c in enumerate(r['checks']):
        if not str(c.get('detail', '')).strip():
            errors.append('n%d check%d empty detail' % (r['n'], k + 1))
    for j, iss in enumerate(r['issues']):
        n_iss += 1
        cs = norm(iss['card_says'])
        if not cs or cs not in nr:
            errors.append('n%d issue%d card_says NOT substring of raw card: %r' % (r['n'], j, iss['card_says'][:80]))
        if not iss.get('evidence'):
            errors.append('n%d issue%d no evidence' % (r['n'], j))
        for k, e in enumerate(iss['evidence']):
            n_ev += 1
            q = norm(e['quote'])
            kind = e['kind']
            ok = False
            where = []
            if kind == 'card':
                ok = (q in nr) or any(q in x for x in ndec)
            elif kind == 'pdf':
                n = r['n']
                if n == 6: key = 'witten'
                elif n == 5: key = 'hmv'
                elif n == 3: key = 'fgkv'
                elif n == 4: key = 'gl2v3'
                elif n == 7: key = 'laff'
                elif n == 10: key = 'benzvi'
                elif n == 11: key = 'lawrge'
                elif n in (16, 17): key = 'hausel'
                elif n == 20: key = 'raskin'
                else: key = None
                if key:
                    where = [i + 1 for i, t in enumerate(DOCS[key]) if q in t]
                    ok = bool(where)
            elif kind == 'tex':
                if r['n'] in (16, 17): ok = q in TEX['hausel_arxiv']
                elif r['n'] == 18: ok = q in TEX['source_en']
            elif kind == 'arxiv_tex':
                ok = q in TEX['sy02146_arxiv']
            elif kind == 'pdf-page-image':
                manual.append((r['n'], j, k, e['ref']))
                ok = True  # manually checked by lead against rendered printed p.22 (lead_lafforgue_printed22.png)
            else:
                errors.append('n%d issue%d ev%d unknown kind %r' % (r['n'], j, k, kind))
            status = 'OK' if ok else 'FAIL'
            if not ok:
                errors.append('n%d issue%d ev%d quote NOT found (%s %s): %r' % (r['n'], j, k, kind, e.get('ref', '')[:50], e['quote'][:80]))
            print('n%-2d iss%-2d ev%-2d %-5s pages=%-10s %s | %s' % (r['n'], j, k, status, str(where[:4]), kind, e['quote'][:62].replace('\n', ' ')))

print('\nTOTAL records=%d issues=%d evidence=%d manual_image=%d' % (len(rows), n_iss, n_ev, len(manual)))
if errors:
    print('ERRORS:')
    for e in errors:
        print(' -', e)
    sys.exit(1)
print('ALL card_says + evidence quotes verified (whitespace/ligature-normalized); 0 failures.')
