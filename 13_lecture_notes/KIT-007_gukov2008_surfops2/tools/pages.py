# -*- coding: utf-8 -*-
"""Render every page of _local/notes.pdf to _local/pages/pNN.png (default 200 dpi)
and write source/pageinfo.json: page count, per-page size, and whether the page
carries a text layer (2008-2010 KITP notes are scans: chars=0).

usage: python pages.py [dpi]
"""
import json
import os
import sys

import fitz

import paths


def main():
    dpi = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    pdf = os.path.join(paths.LOCAL, 'notes.pdf')
    doc = fitz.open(pdf)
    info = []
    for i, page in enumerate(doc):
        out = os.path.join(paths.PAGES, 'p%02d.png' % (i + 1))
        if not os.path.exists(out) or os.path.getsize(out) == 0:
            pix = page.get_pixmap(dpi=dpi)
            pix.save(out)
        info.append({'page': i + 1,
                     'chars': len(page.get_text()),
                     'images': len(page.get_images()),
                     'width': page.rect.width,
                     'height': page.rect.height,
                     'png': os.path.relpath(out, paths.ROOT).replace('\\', '/')})
    doc.close()
    json.dump({'dpi': dpi, 'pages': info},
              open(os.path.join(paths.SOURCE, 'pageinfo.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print('%d pages @ %d dpi -> %s' % (len(info), dpi, paths.PAGES))
    print('text chars total=%d (0 means pure scan)' % sum(p['chars'] for p in info))


if __name__ == '__main__':
    main()
