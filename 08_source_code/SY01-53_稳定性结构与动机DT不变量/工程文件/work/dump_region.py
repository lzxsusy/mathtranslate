# -*- coding: utf-8 -*-
import fitz, glob, sys, io
pdfs = glob.glob(r"C:\Users\admin\Desktop\_bps_quiver_inbox\bps-quiver\lib\07_0811.2435*.pdf")
doc = fitz.open(pdfs[0])
out = io.open(r"C:\Users\admin\Desktop\_bps_quiver_batch1\ks_0811.2435\work\words_region.txt", "w", encoding="utf-8")
p = int(sys.argv[1]); y0 = float(sys.argv[2]); y1 = float(sys.argv[3])
page = doc[p - 1]
for w in page.get_text("words"):
    if y0 <= w[1] <= y1:
        out.write(f"x={w[0]:6.1f}-{w[2]:6.1f} y={w[1]:6.1f}-{w[3]:6.1f} size={w[3]-w[1]:5.1f} | {w[4]}\n")
out.close(); print("ok")
