"""Run XeLaTeX three passes on notes/main.tex, parse the log, publish the PDF copy.

usage: python tools/compile_pdf.py [--passes 3]
Writes:
  notes/main.pdf
  notes/BLK-008_BPS几何_四讲视频讲记_v1.pdf  (identical byte copy)
  _local/work/compile_summary.json             (real log counts; gitignored)
Exit code 0 only if all passes succeed with 0 errors, 0 Overfull, 0 missing
characters and 0 undefined references.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

import paths

PDF_NAME = 'BLK-008_BPS几何_四讲视频讲记_v1.pdf'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--passes', type=int, default=3)
    args = ap.parse_args()
    notes = paths.NOTES
    outdir = os.path.join(paths.WORK, 'work')
    os.makedirs(outdir, exist_ok=True)
    passes = []
    for i in range(1, args.passes + 1):
        r = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'main.tex'],
                           cwd=notes, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=600)
        out = r.stdout.decode('utf-8', 'replace')
        with open(os.path.join(outdir, 'compile_pass%d.stdout.txt' % i), 'w', encoding='utf-8') as f:
            f.write(out)
        m = re.search(r'Output written on main\.pdf \((\d+) pages?', out)
        passes.append({'pass': i, 'exit': r.returncode, 'pages': int(m.group(1)) if m else None})
        print('pass %d exit %d pages %s' % (i, r.returncode, m.group(1) if m else '?'))
        if r.returncode != 0:
            tail = '\n'.join(out.splitlines()[-25:])
            print(tail)
            raise SystemExit(r.returncode)
    logpath = os.path.join(notes, 'main.log')
    log = open(logpath, encoding='utf-8', errors='replace').read()
    summary = {
        'engine': 'xelatex', 'passes': args.passes, 'passes_detail': passes,
        'pages': passes[-1]['pages'],
        'errors': len(re.findall(r'^! ', log, re.M)),
        'overfull': log.count('Overfull'),
        'underfull': log.count('Underfull'),
        'missing_characters': log.count('Missing character'),
        'undefined': len(re.findall(r'undefined', log, re.I)),
        'hyperref_token_warnings': log.count('Token not allowed in a PDF string'),
        'warning_lines': [x for x in re.findall(r'(?:Overfull|Underfull|Missing character|LaTeX Warning:|Package hyperref Warning:)[^\n]*', log)][:40],
    }
    src = os.path.join(notes, 'main.pdf')
    dst = os.path.join(notes, PDF_NAME)
    shutil.copyfile(src, dst)
    summary['pdf'] = 'notes/' + PDF_NAME
    summary['pdf_bytes'] = os.path.getsize(dst)
    with open(os.path.join(outdir, 'compile_summary.json'), 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    print(json.dumps({k: summary[k] for k in ('pages', 'errors', 'overfull', 'underfull', 'missing_characters', 'undefined', 'hyperref_token_warnings', 'pdf_bytes')}, ensure_ascii=False))
    if summary['errors'] or summary['overfull'] or summary['missing_characters'] or summary['undefined']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
