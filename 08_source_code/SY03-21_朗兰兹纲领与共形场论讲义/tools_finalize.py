#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-95 成品流水线：三遍 xelatex → 统计 → 拷贝到 成品/ 并报告 sha256。

用法：python tools_finalize.py
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码")
OUT = os.path.join(ROOT, "成品")
MIXTEX = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"
NAME = "SY02-95_局部几何Langlands中的谱分解"
PDF = os.path.join(SRC, "main.pdf")
LOG = os.path.join(SRC, "main.log")


def compile_three():
    env = dict(os.environ)
    env["PATH"] = MIXTEX + os.pathsep + env.get("PATH", "")
    for i in range(1, 4):
        r = subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "main.tex"],
            cwd=SRC, env=env, capture_output=True, timeout=600,
        )
        print("[xelatex] pass %d rc=%d" % (i, r.returncode))
        if r.returncode != 0:
            tail = r.stdout.decode("utf-8", "replace")[-1500:]
            print(tail)
            sys.exit(1)


def summarize():
    log = open(LOG, encoding="utf-8", errors="replace").read()
    err = len(re.findall(r"(?m)^!", log))
    ovf = len(re.findall(r"Overfull \\hbox", log))
    miss = len(re.findall(r"Missing character", log))
    undef = len(re.findall(r"LaTeX Warning: (?:Reference|Citation).*undefined", log))
    m = re.search(r"Output written on main\.pdf \((\d+) pages?", log)
    pages = int(m.group(1)) if m else 0
    print("[log] error=%d overfull=%d missing_char=%d undefined_ref=%d pages=%d"
          % (err, ovf, miss, undef, pages))
    if err or ovf or miss or undef:
        sys.exit(2)
    return pages


def main():
    compile_three()
    pages = summarize()
    os.makedirs(OUT, exist_ok=True)
    dst = os.path.join(OUT, NAME + ".pdf")
    shutil.copyfile(PDF, dst)
    data = open(dst, "rb").read()
    print("[out] %s" % dst)
    print("[out] pages=%d bytes=%d sha256=%s"
          % (pages, len(data), hashlib.sha256(data).hexdigest()[:16]))


if __name__ == "__main__":
    main()
