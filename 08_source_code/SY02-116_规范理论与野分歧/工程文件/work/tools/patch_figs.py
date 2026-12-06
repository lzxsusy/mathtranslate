# -*- coding: utf-8 -*-
import os, re, glob
WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lines = {}
for row in open(os.path.join(WORK, "fig_widths.tsv"), encoding="utf-8").read().splitlines()[1:]:
    c = row.split("\t"); lines[c[0]] = c[6]
pat = re.compile(r"\\includegraphics\[width=3in\]\{图/(wild\d)\.pdf\}")
tot = 0
for f in glob.glob(os.path.join(WORK, "src_chunks", "ch*.tex")) + \
         glob.glob(os.path.join(WORK, "..", "..", "源码", "chunks", "ch*.tex")):
    s = open(f, encoding="utf-8").read()
    s2, k = pat.subn(lambda m: lines[m.group(1)], s)
    if k:
        open(f, "w", encoding="utf-8").write(s2); tot += k
        print(os.path.basename(f), k)
print("patched", tot)
