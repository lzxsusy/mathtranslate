# -*- coding: utf-8 -*-
from PIL import Image
import sys

p = sys.argv[1]
im = Image.open(p).convert("L")
w, h = im.size
px = im.load()
thr = 128
rows = []
for y in range(60, h - 40):
    first = None
    for x in range(40, w - 40):
        if px[x, y] < thr:
            first = x
            break
    rows.append((y, first))

lines = []
cur = []
for y, f in rows:
    if f is None:
        if cur:
            lines.append(cur)
            cur = []
    else:
        cur.append((y, f))
if cur:
    lines.append(cur)

for L in lines:
    ys = [a for a, _ in L]
    # first line of the band = first 12 rows; take the median of their first-x
    head = [b for _, b in L[:12]]
    tail = [b for _, b in L[-12:]]
    print("y=%4d..%4d  head_firstx=%3d  tail_firstx=%3d" % (min(ys), max(ys), min(head), min(tail)))
