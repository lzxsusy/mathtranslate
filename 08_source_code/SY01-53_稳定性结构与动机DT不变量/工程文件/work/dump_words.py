# -*- coding: utf-8 -*-
import fitz, glob, sys, io
pdfs = glob.glob(r"C:\Users\admin\Desktop\_bps_quiver_inbox\bps-quiver\lib\07_0811.2435*.pdf")
doc = fitz.open(pdfs[0])
out = io.open(r"C:\Users\admin\Desktop\_bps_quiver_batch1\ks_0811.2435\work\words_dump.txt", "w", encoding="utf-8")
for p in [int(a) for a in sys.argv[1:]]:
    page = doc[p - 1]
    out.write(f"\n######## PAGE {p} ########\n")
    words = page.get_text("words")
    rows = {}
    for w in words:
        x0, y0, x1, y1, t = w[0], w[1], w[2], w[3], w[4]
        yc = round((y0 + y1) / 2 / 3) * 3
        rows.setdefault(yc, []).append((x0, t, y0, y1))
    for yc in sorted(rows):
        items = sorted(rows[yc])
        line = " ".join(f"{t}" for _, t, _, _ in items)
        out.write(f"{yc:5d} | {line}\n")
out.close()
print("ok")
