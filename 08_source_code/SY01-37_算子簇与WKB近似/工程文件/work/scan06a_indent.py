# -*- coding: utf-8 -*-
import io, re
p = r"C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks\ch06a.tex"
ls = io.open(p, encoding="utf-8").read().split("\n")
end = re.compile(r"^\s*\\end\{(equation|align|gather|alignat|multline|subequations)\}")
hits = []
for i, l in enumerate(ls):
    if end.match(l):
        nxt = ls[i+1] if i+1 < len(ls) else ""
        if nxt.strip() != "":
            hits.append((i+1, l.strip(), i+2, nxt[:40]))
for h in hits:
    print(h)
print("total", len(hits))
