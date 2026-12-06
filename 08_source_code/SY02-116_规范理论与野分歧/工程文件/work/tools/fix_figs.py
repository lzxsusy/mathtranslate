# -*- coding: utf-8 -*-
"""把 \epsfbox 形式与 [width=3in] 形式统一换成裁切好的 includegraphics（幂等）。"""
import io, re, glob

inc = {}
for line in io.open("工程文件/work/fig_widths.tsv", encoding="utf-8"):
    f = line.rstrip("\n").split("\t")
    if len(f) >= 7 and f[0].startswith("wild"):
        inc[f[0]] = f[6]

pat_eps = re.compile(r"\{\\epsfxsize=3in\\epsfbox\{(wild\d)\.eps\}\}")
pat_inc = re.compile(r"\\includegraphics\[width=3in\]\{图/(wild\d)\.pdf\}")

def mk(n):
    return lambda m: inc[n]

total = 0
for p in glob.glob("工程文件/work/src_chunks/ch*.tex") + glob.glob("源码/chunks/ch*.tex"):
    s = io.open(p, encoding="utf-8").read()
    new = s
    for n in inc:
        new = re.sub(r"\{\\epsfxsize=3in\\epsfbox\{" + n + r"\.eps\}\}", lambda m, t=inc[n]: t, new)
        new = re.sub(r"\\includegraphics\[width=3in\]\{图/" + n + r"\.pdf\}", lambda m, t=inc[n]: t, new)
    if new != s:
        io.open(p, "w", encoding="utf-8", newline="\n").write(new)
        print("%s  已统一" % p)
        total += 1
print("共处理文件", total)
