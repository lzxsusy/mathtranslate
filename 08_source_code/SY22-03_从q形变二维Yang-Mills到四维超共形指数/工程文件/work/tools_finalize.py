# -*- coding: utf-8 -*-
"""三遍 xelatex，统计 error / Overfull hbox / Overfull vbox / Underfull / Missing character / 未定义引用，拷到 成品/。"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEX = os.path.join(ROOT, "源码")
NAME = "SY22-03_从q形变二维Yang-Mills到四维超共形指数"
OUT = os.path.join(ROOT, "成品")
MIKTEX = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"
env = dict(os.environ)
env["PATH"] = MIKTEX + ";" + env.get("PATH", "")

log = os.path.join(TEX, "main.log")
for i in range(3):
    p = subprocess.run(["xelatex", "-interaction=nonstopmode", "main.tex"],
                       cwd=TEX, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       timeout=1200)
    print("pass", i + 1, "exit", p.returncode)
    if p.returncode != 0:
        tail = p.stdout.decode("utf-8", "replace").splitlines()[-50:]
        print("\n".join(tail))
        break

txt = open(log, encoding="utf-8", errors="replace").read()


def cnt(pat, s=txt):
    return len(re.findall(pat, s))


errs = cnt(r"(?m)^!")
oh = cnt(r"Overfull \\hbox")
ov = cnt(r"Overfull \\vbox")
mc = cnt(r"Missing character")
undef = cnt(r"Reference .* undefined") + cnt(r"Citation .* undefined")
uh = cnt(r"Underfull \\hbox")
uhv = cnt(r"Underfull \\vbox")
print("errors=%d overfull_hbox=%d overfull_vbox=%d missing_char=%d undef_ref=%d underfull_hbox=%d underfull_vbox=%d"
      % (errs, oh, ov, mc, undef, uh, uhv))
for m in re.finditer(r"(?m)^.{0,120}(?:Overfull \\[hv]box|Underfull \\[hv]box|Missing character|^!).{0,180}", txt):
    print("  ", m.group(0)[:300])
warns = cnt(r"Package hyperref Warning")
print("hyperref warnings:", warns)

pdf = os.path.join(TEX, "main.pdf")
ok = False
if os.path.exists(pdf):
    os.makedirs(OUT, exist_ok=True)
    dst = os.path.join(OUT, NAME + ".pdf")
    shutil.copyfile(pdf, dst)
    data = open(dst, "rb").read()
    print("pdf:", dst, len(data), "bytes", "sha256:", hashlib.sha256(data).hexdigest())
    mm = re.search(r"Output written on main\.pdf \((\d+) pages", txt)
    print("pages:", mm.group(1) if mm else "?")
    ok = True
sys.exit(0 if (ok and not (errs or oh or ov or mc or undef or uh or uhv)) else 1)
