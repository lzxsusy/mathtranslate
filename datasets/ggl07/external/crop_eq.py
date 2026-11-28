# -*- coding: utf-8 -*-
"""Render a narrow crop around an equation marker, so the formula can be read
visually (fractions, super/subscripts) at low token cost."""
import sys
import pymupdf

PDF = "pdf/07_III_0902.0948.pdf"
OUT = "out/07_ggl07/external"
doc = pymupdf.open(PDF)

for arg in sys.argv[1:]:
    pno, marker = arg.split(":", 1)
    page = doc[int(pno) - 1]
    rects = page.search_for(marker)
    if not rects:
        print(f"p{pno}: marker {marker!r} not found")
        continue
    r = rects[0]
    clip = pymupdf.Rect(60, r.y0 - 95, page.rect.x1 - 60, r.y1 + 40)
    pix = page.get_pixmap(dpi=200, clip=clip)
    name = f"{OUT}/crop_p{int(pno):03d}_{marker.strip('().')}.png"
    pix.save(name)
    print(f"{name}  {pix.width}x{pix.height}")
