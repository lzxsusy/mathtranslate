# -*- coding: utf-8 -*-
"""Dump annotated text lines (with ^ / _ marks derived from font size + baseline)
around a marker, so formulas can be read unambiguously from the PDF text layer."""
import sys
import pymupdf

PDF = "pdf/07_III_0902.0948.pdf"
doc = pymupdf.open(PDF)


def lines_of(page_no):
    page = doc[page_no - 1]
    d = page.get_text("rawdict")
    chars = []
    for blk in d["blocks"]:
        for ln in blk.get("lines", []):
            for sp in ln.get("spans", []):
                for ch in sp.get("chars", []):
                    chars.append((ch["c"], sp["size"], ch["origin"][0], ch["origin"][1]))
    # group by rounded y
    rows = {}
    for c, size, x, y in chars:
        key = round(y / 4.0)
        rows.setdefault(key, []).append((x, c, size, y))
    out = []
    for key in sorted(rows):
        rs = sorted(rows[key])
        base = max(r[3] for r in rs)
        small = [r[2] for r in rs if r[2] < 9.5]
        s = ""
        for x, c, size, y in rs:
            if small and size < 9.5:
                if y < base - 1.5:
                    s += "^" + c
                elif y > base + 0.8:
                    s += "_" + c
                else:
                    s += c
            else:
                s += c
        out.append(s)
    return out


def show(page_no, marker, before=5, after=1):
    ls = lines_of(page_no)
    print(f"=== p{page_no} marker {marker!r}")
    hit = [i for i, l in enumerate(ls) if marker in l]
    if not hit:
        print("  (not found)")
        return
    i = hit[0]
    for l in ls[max(0, i - before): i + after + 1]:
        print("  " + l)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        pno, mk = arg.split(":", 1)
        show(int(pno), mk)
