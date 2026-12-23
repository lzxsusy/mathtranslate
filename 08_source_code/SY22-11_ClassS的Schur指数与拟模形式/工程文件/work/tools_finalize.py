# -*- coding: utf-8 -*-
"""SY22-11：三遍 xelatex，统计 error / Overfull hbox / Overfull vbox / Underfull hbox / Underfull vbox /
Missing character / 未定义引用，并把成品拷到 成品/SY22-11_ClassS的Schur指数与拟模形式.pdf。

硬门按任务书：全部计数为 0 才返回 0。
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEX = os.path.join(ROOT, "源码")
NAME = "SY22-11_ClassS的Schur指数与拟模形式"
OUT = os.path.join(ROOT, "成品")
MIKTEX = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"
env = dict(os.environ)
env["PATH"] = MIKTEX + ";" + env.get("PATH", "")

log = os.path.join(TEX, "main.log")
okpass = 0
for i in range(3):
    p = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                       cwd=TEX, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       timeout=900)
    print("pass", i + 1, "exit", p.returncode)
    if p.returncode != 0:
        tail = p.stdout.decode("utf-8", "replace").splitlines()[-40:]
        print("\n".join(tail))
        out = p.stdout
        try:
            io = open(os.path.join(TEX, "main.stdout.txt"), "wb")
            io.write(out)
            io.close()
        except Exception:
            pass
        break
    okpass += 1

if not os.path.exists(log):
    print("no main.log")
    sys.exit(1)
txt = open(log, encoding="utf-8", errors="replace").read()


def cnt(pat, s=txt):
    return len(re.findall(pat, s))


errs = cnt(r"(?m)^!")
oh = cnt(r"Overfull \\hbox")
ov = cnt(r"Overfull \\vbox")
mc = cnt(r"Missing character")
undef = cnt(r"Reference .* undefined") + cnt(r"Citation .* undefined")
uh = cnt(r"Underfull \\hbox")
uv = cnt(r"Underfull \\vbox")
print("passes_ok=%d errors=%d overfull_hbox=%d overfull_vbox=%d missing_char=%d undef_ref=%d underfull_hbox=%d underfull_vbox=%d" %
      (okpass, errs, oh, ov, mc, undef, uh, uv))
for m in re.finditer(r"(?m)^.{0,120}(?:Overfull \\[hv]box|Underfull \\[hv]box|Missing character).{0,160}", txt):
    print("  ", m.group(0)[:260])
for m in re.finditer(r"(?m)^(?:LaTeX|Package).*Warning:.*$", txt):
    print("  WARN", m.group(0)[:260])

pdf = os.path.join(TEX, "main.pdf")
rc = 1 if (okpass != 3 or errs or oh or ov or mc or undef or uh or uv) else 0
if os.path.exists(pdf):
    os.makedirs(OUT, exist_ok=True)
    dst = os.path.join(OUT, NAME + ".pdf")
    shutil.copyfile(pdf, dst)
    data = open(dst, "rb").read()
    mm = re.search(r"Output written on main\.pdf \((\d+) pages", txt)
    print("pdf:", dst)
    print("bytes:", len(data))
    print("pages:", mm.group(1) if mm else "?")
    print("sha256_16:", hashlib.sha256(data).hexdigest()[:16])
    print("sha256:", hashlib.sha256(data).hexdigest())
sys.exit(rc)
