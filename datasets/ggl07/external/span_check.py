# -*- coding: utf-8 -*-
"""Check super/subscripts in the PDF text layer: print size and origin-y of each
character around a target substring, so H^2 vs H_2 and like can be decided."""
import sys
import pymupdf

PDF = "pdf/07_III_0902.0948.pdf"
doc = pymupdf.open(PDF)


def probe(page_no, needle_window, before=6, after=14):
    page = doc[page_no - 1]
    d = page.get_text("rawdict")
    rows = []  # (char, size, origin_y)
    for blk in d["blocks"]:
        for ln in blk.get("lines", []):
            for sp in ln.get("spans", []):
                for ch in sp.get("chars", []):
                    rows.append((ch["c"], sp["size"], ch["origin"][1]))
    text = "".join(r[0] for r in rows)
    idx = text.find(needle_window)
    if idx < 0:
        print(f"p{page_no}: window {needle_window!r} not found")
        return
    print(f"p{page_no}: ...{text[max(0,idx-before):idx+after]}...")
    for c, size, y in rows[max(0, idx - before):idx + after]:
        print(f"  {c!r} size={size:.2f} y={y:.2f}")


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        pno, win = arg.split(":", 1)
        probe(int(pno), win)
        print()
