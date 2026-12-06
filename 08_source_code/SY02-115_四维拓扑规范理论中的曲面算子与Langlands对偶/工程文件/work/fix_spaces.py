# -*- coding: utf-8 -*-
"""汉字之间的多余空格清理（只处理「汉字 + 空格 + 汉字」，数学与中英之间不动）。"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CH = os.path.join(ROOT, "源码", "chunks")
CJK = r"\u4e00-\u9fff\u3000"
pat = re.compile(r"(?<=[" + CJK + r"])[ \t]+(?=[" + CJK + r"])")

total = 0
for f in sorted(glob.glob(os.path.join(CH, "*.tex"))):
    s = open(f, encoding="utf-8").read()
    hits = len(pat.findall(s))
    if hits:
        s2 = pat.sub("", s)
        open(f, "w", encoding="utf-8", newline="\n").write(s2)
        total += hits
    print("%-8s 清理 %d" % (os.path.basename(f), hits))
print("合计", total)
