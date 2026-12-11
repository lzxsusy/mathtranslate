# -*- coding: utf-8 -*-
"""编译审计：跑 xelatex 三遍，统计 error / 缺字 / 未定义引用 / overfull。"""
import os, re, subprocess, sys
root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
src = os.path.join(root, "源码")
log = os.path.join(src, "main.log")
for i in range(3):
    subprocess.run(["xelatex", "-interaction=nonstopmode", "main.tex"], cwd=src,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
txt = open(log, encoding="utf-8", errors="replace").read()
errs = re.findall(r"^! .*$", txt, re.M)
missing = re.findall(r"Missing character: There is no (.*?) in font", txt)
undef_ref = re.findall(r"LaTeX Warning: Reference `(.*?)' on page", txt)
undef_cite = re.findall(r"LaTeX Warning: Citation `(.*?)' on page", txt)
overfull = re.findall(r"Overfull \\hbox \((\d+\.\d+)pt too wide\)", txt)
pages = re.findall(r"Output written on main.pdf \((\d+) pages", txt)
out = []
out.append("pages=%s" % (pages[-1] if pages else "?"))
out.append("errors=%d" % len(errs))
out.append("missing_char=%d %s" % (len(missing), sorted(set(missing))[:10]))
out.append("undefined_ref=%d %s" % (len(undef_ref), sorted(set(undef_ref))[:10]))
out.append("undefined_cite=%d %s" % (len(undef_cite), sorted(set(undef_cite))[:10]))
out.append("overfull=%d max=%s" % (len(overfull), max([float(x) for x in overfull], default=0)))
for e in errs[:12]: out.append("  ERR " + e.strip())
report = "\n".join(out)
open(os.path.join(root, "工程文件", "reports", "build-audit.txt"), "w", encoding="utf-8").write(report + "\n")
print(report)
