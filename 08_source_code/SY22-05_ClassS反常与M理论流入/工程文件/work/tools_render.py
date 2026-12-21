# -*- coding: utf-8 -*-
"""把成品逐页渲染为 PNG 到工程内 gitignored 的 work/pages_png/，供 look/目检。"""
import os
import pymupdf

root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
pdf = os.path.join(root, "成品", "SY22-05_ClassS反常与M理论流入.pdf")
out = os.path.join(root, "工程文件", "work", "pages_png")
os.makedirs(out, exist_ok=True)
d = pymupdf.open(pdf)
print("pages", d.page_count)
for i, p in enumerate(d):
    txt = p.get_text("text").replace("\n", " ")
    print("=== page", i + 1, "chars", len(txt), "===")
    print(txt[:220])
    pix = p.get_pixmap(dpi=120)
    pix.save(os.path.join(out, "p%02d.png" % (i + 1)))
