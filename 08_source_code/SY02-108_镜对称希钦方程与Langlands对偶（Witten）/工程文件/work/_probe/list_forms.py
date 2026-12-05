# -*- coding: utf-8 -*-
import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

KEYS = ["一次形式", "二次形式", "二次型", "1-形式", "2-形式", "二次微分", "形式场"]
for c in ["c01", "c02", "c03"]:
    zh = open(f"源码/chunks/{c}.tex", encoding="utf-8").read().split("\n")
    print(f"===== {c}  ({len(zh)} lines)")
    for i, l in enumerate(zh, 1):
        hits = [k for k in KEYS if k in l]
        if hits:
            print(f"  {i:>3} [{','.join(hits)}] {l.strip()[:120]}")
