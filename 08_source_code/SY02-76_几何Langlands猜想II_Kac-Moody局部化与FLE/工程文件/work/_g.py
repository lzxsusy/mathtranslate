# -*- coding: utf-8 -*-
"""Search one needle (from _needle.txt) in source+target of a chapter; print context.

usage: python _g.py ch04 600
"""
import io, re, sys

ROOT = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE\工程文件\work"
SRC = ROOT + r"\source_sections\%s.tex"
TGT = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE\源码\chunks\%s.tex"

ch = sys.argv[1]
span = int(sys.argv[2]) if len(sys.argv) > 2 else 400
needle = io.open(ROOT + r"\_needle.txt", encoding="utf-8").read().strip().split("\n")[0]

for tag, path in (("SOURCE", SRC % ch), ("TARGET", TGT % ch)):
    s = io.open(path, encoding="utf-8").read().replace("\r\n", "\n")
    hits = [m.start() for m in re.finditer(re.escape(needle), s)]
    print("#### %s  hits=%d" % (tag, len(hits)))
    if not hits:
        pat = re.compile(r"\s*".join(re.escape(x) for x in needle.split()))
        hits = [m.start() for m in pat.finditer(s)]
        print("     (loose search hits=%d)" % len(hits))
    for h in hits[:6]:
        line_no = s.count("\n", 0, h) + 1
        print("--- line %d ---" % line_no)
        print(s[max(0, h - span):h + span])
        print("~~~~~~~~")
