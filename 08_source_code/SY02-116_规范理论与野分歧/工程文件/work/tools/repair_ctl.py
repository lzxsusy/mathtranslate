# -*- coding: utf-8 -*-
"""把 Python 转义吞掉反斜杠留下的控制字符还原：\a \b \v \f。"""
import io, sys, os
MAP = {chr(7): "\\a", chr(8): "\\b", chr(11): "\\v", chr(12): "\\f"}
def fix(path):
    s = io.open(path, encoding="utf-8").read()
    n = sum(s.count(k) for k in MAP)
    for k, v in MAP.items():
        s = s.replace(k, v)
    io.open(path, "w", encoding="utf-8", newline="\n").write(s)
    print("%s  修复 %d 处" % (path, n))
for p in sys.argv[1:]:
    fix(p)
