# -*- coding: utf-8 -*-
"""三遍 xelatex + 关键计数，产物搬到 成品/。"""
import os, re, shutil, subprocess, sys, io

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
SRC = os.path.join(ROOT, "源码")
MIK = r"C:\Users\admin\AppData\Local\Programs\MiKTeX\miktex\bin\x64"
env = dict(os.environ)
env["PATH"] = MIK + ";" + env.get("PATH", "")

def run(n=3):
    for i in range(n):
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "main.tex"], cwd=SRC, shell=False,
                           env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return r.returncode

run()
log = io.open(os.path.join(SRC, "main.log"), encoding="utf-8", errors="replace").read()
print("error        ", log.count("! "))
print("Overfull hbox", len(re.findall(r"Overfull \\hbox", log)))
print("Overfull vbox", len(re.findall(r"Overfull \\vbox", log)))
print("Missing char ", log.count("Missing character"))
print("undef refs   ", len(re.findall(r"There were undefined references|LaTeX Warning: Reference", log)))
m = re.search(r"Output written on main\.pdf \((\d+) pages?(?:, (\d+) bytes)?\)", log)
if m:
    print("pages        ", m.group(1))
    print("bytes        ", m.group(2) or "-")
    print("sha16        ", __import__("hashlib").sha256(open(os.path.join(SRC,"main.pdf"),"rb").read()).hexdigest()[:16])
if "--deliver" in sys.argv:
    out = os.path.join(ROOT, "成品", "SY02-116_规范理论与野分歧.pdf")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    shutil.copyfile(os.path.join(SRC, "main.pdf"), out)
    print("已交付", out, os.path.getsize(out), "字节")
