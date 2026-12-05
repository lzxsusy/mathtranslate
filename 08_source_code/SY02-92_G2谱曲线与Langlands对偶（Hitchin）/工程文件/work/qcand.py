# -*- coding: utf-8 -*-
"""给 hit06 选引文：打印每个印刷页里适合做 quote 的单行英文片段。"""
import re
import sys

P = "工程文件/work/底本_full.txt"
txt = open(P, encoding="utf-8").read()
parts = re.split(r"===== PDF PAGE (\d+) =====", txt)
pages = {}
for i in range(1, len(parts), 2):
    pages[int(parts[i])] = parts[i + 1]

BAD = set("ﬁﬂﬀﬃﬄ")


def ok(line):
    s = line.strip()
    if not (45 <= len(s) <= 175):
        return False
    if any(c in BAD for c in s):
        return False
    if not re.match(r"^[A-Z(]", s):
        return False
    words = re.findall(r"[A-Za-z][A-Za-z'\-]+", s)
    if len(words) < 6:
        return False
    singles = [w for w in words if len(w) == 1]
    if len(singles) > len(words) * 0.4:
        return False
    if s.count(",") > 5:
        return False
    return True


want = [int(x) for x in sys.argv[1:]] or sorted(pages)
n = int(sys.argv[0] and 0) if False else 8
for p in want:
    print("=== page %d ===" % p)
    c = 0
    for ln in pages[p].split("\n"):
        if ok(ln):
            print("  " + ln.strip())
            c += 1
    if c == 0:
        print("  (none)")
