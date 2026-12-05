# -*- coding: utf-8 -*-
"""合并两篇 PDF 为 source/volume.pdf（A: 1-29, B: 30-90），并核对页数。"""
import os
import pymupdf

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "source")

a = pymupdf.open(os.path.join(SRC, "paperA.pdf"))
b = pymupdf.open(os.path.join(SRC, "paperB.pdf"))
print("paperA pages =", a.page_count, " paperB pages =", b.page_count)

out = pymupdf.open()
out.insert_pdf(a)
out.insert_pdf(b)
out.set_metadata({"title": "Geometric Langlands for Irregular Theta Connections and Epipelagic Representations"
                           " / Special Cycle on Shtukas and Categorical Trace",
                  "author": "Tsao-Hsien Chen, Lingfei Yi; Zeyu Wang"})
dst = os.path.join(SRC, "volume.pdf")
out.save(dst, garbage=4, deflate=True)
print("volume.pdf pages =", out.page_count, "bytes =", os.path.getsize(dst))
