# -*- coding: utf-8 -*-
import fitz, glob, sys, io
pdfs = glob.glob(r"C:\Users\admin\Desktop\_bps_quiver_inbox\bps-quiver\lib\07_0811.2435*.pdf")
doc = fitz.open(pdfs[0])
out = io.open(r"C:\Users\admin\Desktop\_bps_quiver_batch1\ks_0811.2435\work\words_region.txt", "w", encoding="utf-8")
p = int(sys.argv[1]); x0 = float(sys.argv[2]); x1 = float(sys.argv[3]); y0 = float(sys.argv[4]); y1 = float(sys.argv[5])
page = doc[p - 1]
d = page.get_text("rawdict")
for b in d["blocks"]:
    for l in b.get("lines", []):
        for s in l["spans"]:
            for c in s["chars"]:
                if x0 <= c["bbox"][0] <= x1 and y0 <= c["bbox"][1] <= y1:
                    out.write(f"x={c['origin'][0]:6.1f} y={c['origin'][1]:6.1f} sz={s['size']:4.1f} font={s['font'][:18]:18s} | {c['c']}\n")
out.close(); print("ok")
