# -*- coding: utf-8 -*-
import fitz, glob, os, sys
pdfs = glob.glob(r"C:\Users\admin\Desktop\_bps_quiver_inbox\bps-quiver\lib\07_0811.2435*.pdf")
assert pdfs, "pdf not found"
doc = fitz.open(pdfs[0])
out = r"C:\Users\admin\Desktop\_bps_quiver_batch1\ks_0811.2435\work\pages"
os.makedirs(out, exist_ok=True)
pages = [int(a) for a in sys.argv[1:]] or [27, 30, 31, 33, 34, 36, 39, 40, 41, 42, 43]
for p in pages:
    page = doc[p - 1]
    pix = page.get_pixmap(dpi=130)
    fn = os.path.join(out, f"p{p:03d}.png")
    pix.save(fn)
    print(fn, pix.width, pix.height)
