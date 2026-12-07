# -*- coding: utf-8 -*-
import io, re
p = r"C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks\ch06a.tex"
src = io.open(p, encoding="utf-8").read()
ls = src.split("\n")
end = re.compile(r"^\s*\\end\{(equation|align|gather|alignat|multline|subequations|align\*)\}")
begin = re.compile(r"^\s*\\begin\{(equation|align|gather|alignat|multline|subequations)\}")
out = []
changed = 0
for i, l in enumerate(ls):
    out.append(l)
    if end.match(l):
        nxt = ls[i + 1] if i + 1 < len(ls) else ""
        if nxt.strip() != "" and not begin.match(nxt):
            out.append("")
            changed += 1
io.open(p, "w", encoding="utf-8").write("\n".join(out))
print("inserted blank lines:", changed)
