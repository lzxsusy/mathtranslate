# -*- coding: utf-8 -*-
"""按关键词在底本里找整行（含页码），供选 quote。用法：python findline.py 关键词 [关键词2 ...]"""
import re
import sys

txt = open("工程文件/work/底本_full.txt", encoding="utf-8").read()
parts = re.split(r"===== PDF PAGE (\d+) =====", txt)
pairs = [(int(parts[i]), parts[i + 1]) for i in range(1, len(parts), 2)]
for kw in sys.argv[1:]:
    print("### " + kw)
    hit = 0
    for p, body in pairs:
        for ln in body.split("\n"):
            if kw.lower() in ln.lower():
                print("  p%-2d %s" % (p, ln.strip()[:150]))
                hit += 1
                if hit >= 4:
                    break
        if hit >= 4:
            break
    if not hit:
        print("  (none)")
