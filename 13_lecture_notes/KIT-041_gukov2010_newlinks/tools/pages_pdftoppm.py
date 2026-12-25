# -*- coding: utf-8 -*-
"""Fallback renderer: same outputs as pages.py, but using poppler pdftoppm + pypdf
(used 2026-12-19 because the bundled python runtime has no PyMuPDF/fitz).
usage: python pages_pdftoppm.py [dpi]
"""
import os
import sys
import glob
import json
import subprocess

from pypdf import PdfReader

import paths


def main():
    dpi = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    pdf = os.path.join(paths.LOCAL, 'notes.pdf')
    os.makedirs(paths.PAGES, exist_ok=True)
    prefix = os.path.join(paths.PAGES, '_r')
    subprocess.run(['pdftoppm', '-r', str(dpi), '-png', pdf, prefix], check=True)
    files = sorted(glob.glob(prefix + '-*.png'))
    rd = PdfReader(pdf)
    info = []
    for i, f in enumerate(files, 1):
        out = os.path.join(paths.PAGES, 'p%02d.png' % i)
        os.replace(f, out)
        p = rd.pages[i - 1]
        try:
            txt = p.extract_text() or ''
        except Exception:
            txt = ''
        info.append({'page': i,
                     'chars': len(txt),
                     'images': 1,
                     'width': float(p.mediabox.width),
                     'height': float(p.mediabox.height),
                     'png': os.path.relpath(out, paths.ROOT).replace('\\', '/')})
    json.dump({'dpi': dpi, 'pages': info},
              open(os.path.join(paths.SOURCE, 'pageinfo.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print('%d pages @ %d dpi -> %s' % (len(info), dpi, paths.PAGES))
    print('text chars total=%d' % sum(p['chars'] for p in info))


if __name__ == '__main__':
    main()
