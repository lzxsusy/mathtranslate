# -*- coding: utf-8 -*-
"""SY02-108 出厂脚本：三遍 xelatex + 统计 + 拷成品 + 打印 sha256"""
import os
import re
import shutil
import subprocess
import hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
NAME = "SY02-108_镜对称希钦方程与Langlands对偶"
MIXTEX = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"
SRCDIR = os.path.join(ROOT, "源码")
NGBOOK = os.path.join(ROOT, "成品")
PDF = os.path.join(SRCDIR, "main.pdf")

def main():
    xelatex = os.path.join(MIXTEX, "xelatex.exe")
    log = ""
    for i in range(3):
        r = subprocess.run([xelatex, "-interaction=nonstopmode", "main.tex"],
                           cwd=SRCDIR, capture_output=True)
        lp = os.path.join(SRCDIR, "main.log")
        if os.path.exists(lp):
            with open(lp, encoding="utf-8", errors="replace") as f:
                log = f.read()
        print("pass %d rc=%d" % (i + 1, r.returncode))

    err = len(re.findall(r"^!", log, re.M))
    oh = len(re.findall(r"Overfull \\hbox", log))
    ov = len(re.findall(r"Overfull \\vbox", log))
    mc = len(re.findall(r"Missing character", log))
    ur = len(re.findall(r"LaTeX Warning: (?:Reference|Citation)[^\n]*undefined", log))
    pages = 0
    m = re.search(r"Output written on main\.pdf \((\d+) pages?", log)
    if m:
        pages = int(m.group(1))
    print("error=%d overfull_hbox=%d overfull_vbox=%d missing_char=%d undefined_ref=%d pages=%d"
          % (err, oh, ov, mc, ur, pages))

    if not os.path.exists(PDF):
        print("no pdf"); return 2
    os.makedirs(NGBOOK, exist_ok=True)
    dest = os.path.join(NGBOOK, NAME + ".pdf")
    shutil.copyfile(PDF, dest)
    size = os.path.getsize(dest)
    with open(dest, "rb") as f:
        h = hashlib.sha256(f.read()).hexdigest()
    print("copied", dest)
    print("pages=%d bytes=%d sha256=%s" % (pages, size, h))
    if err or oh or ov or mc or ur:
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
