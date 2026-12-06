# -*- coding: utf-8 -*-
"""EPS -> PDF（1:1，Letter 页），量 ink bbox，生成带 trim/clip 的 \\includegraphics 行。
宽度语义还原原文 \\epsfxsize=3in：width = ink宽(pt) * 3.0 / EPS BoundingBox 宽(pt)。"""
import os, re, subprocess
from PIL import Image
import numpy as np

GS = r"C:\Users\admin\AppData\Local\Programs\tools\bin\gswin64c.exe"
WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # .../工程文件/work
FIG = os.path.abspath(os.path.join(WORK, "..", "..", "源码", "图"))
RAW = os.path.join(WORK, "src_raw")
DPI = 300
PW, PH = 612.0, 792.0

bb = {}
for n in range(1, 8):
    for line in open(os.path.join(RAW, "wild%d.eps" % n), encoding="latin-1"):
        m = re.match(r"%%BoundingBox:\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)", line)
        if m:
            x0, y0, x1, y1 = map(int, m.groups()); bb[n] = (x1 - x0, y1 - y0); break

def ink(png):
    a = np.array(Image.open(png).convert("L"))
    ys, xs = np.where(a < 250)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1, a.shape[1], a.shape[0]

rows = []
for n in range(1, 8):
    pdf = os.path.join(FIG, "wild%d.pdf" % n)
    subprocess.run([GS, "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=pdfwrite",
                    "-dEPSCrop=false", "-dPDFSETTINGS=/prepress",
                    "-sOutputFile=" + pdf, os.path.join(RAW, "wild%d.eps" % n)], check=True)
    subprocess.run([GS, "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=png16m", "-r%d" % DPI,
                    "-dGraphicsAlphaBits=4", "-sOutputFile=chk%d.png" % n, pdf], check=True)
    x0, y0, x1, y1, W, H = ink("chk%d.png" % n)
    k = 72.0 / DPI
    l, t, r, b = x0 * k, y0 * k, x1 * k, y1 * k
    w = (x1 - x0) * k
    nw = w * 3.0 / bb[n][0]
    line = (r"{\epsfxsize=3in\epsfbox{wild%d.eps}}" % n)
    inc = (r"\includegraphics[width=%.3fin,trim={%.2fpt %.2fpt %.2fpt %.2fpt},clip]{图/wild%d.pdf}"
           % (nw, l, PH - b, PW - r, t, n))
    rows.append((n, nw, l, PH - b, PW - r, t, inc))
    open("chk%d.png" % n, "rb").close()

with open(os.path.join(WORK, "fig_widths.tsv"), "w", encoding="utf-8") as f:
    f.write("fig\twidth_in\tl\tr\tb\tt\tinclude\n")
    for n, nw, l, b, rr, t, inc in rows:
        f.write("wild%d\t%.3f\t%.2f\t%.2f\t%.2f\t%.2f\t%s\n" % (n, nw, l, rr, b, t, inc))
for n, nw, *_ , inc in rows:
    print("fig%d width=%.3fin" % (n, nw))
print("OK")
