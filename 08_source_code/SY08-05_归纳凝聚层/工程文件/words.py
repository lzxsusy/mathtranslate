# -*- coding: utf-8 -*-
"""按坐标 dump 某页的文本行，便于核对交换图布局。
用法: python words.py 55 [y0 y1] [out.txt]
"""
import os, sys
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PDF = os.path.join(ROOT, "底本_Gaitsgory_IndCoherentSheaves_arXiv1105.4857.pdf")

n = int(sys.argv[1])
y0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
y1 = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
out = sys.argv[4] if len(sys.argv) > 4 else "words_out.txt"

doc = pymupdf.open(PDF)
page = doc[n - 1]
r = page.rect
lines = []
for b in page.get_text("dict")["blocks"]:
    if b.get("type") != 0:
        continue
    for l in b["lines"]:
        x, y = l["bbox"][0], l["bbox"][1]
        if not (r.y0 + r.height * y0 <= y <= r.y0 + r.height * y1):
            continue
        txt = "".join(s["text"] for s in l["spans"])
        lines.append((round(y, 1), round(x, 1), txt))
lines.sort()
with open(out, "w", encoding="utf-8") as f:
    for y, x, txt in lines:
        f.write("%7.1f %7.1f  %s\n" % (y, x, txt))
print("wrote", out, len(lines))
