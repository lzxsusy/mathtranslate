#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""S3-b 临时脚本：成对编译 ch12+ch13（块界共享 itemize），核对 error/overfull/missing。
只生成 main_verify_1213.tex 并在 源码/ 下以独立 jobname 编译，不触碰 main.*。
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "源码")

main = open(os.path.join(SRC, "main.tex"), encoding="utf-8").read()
lines = []
for line in main.split("\n"):
    m = re.match(r"\s*\\input\{chunks/(ch\d+)\.tex\}\s*$", line)
    if m:
        if m.group(1) in ("ch12", "ch13"):
            lines.append(line)
        continue
    if re.match(r"\s*\\input\{refs\.tex\}\s*$", line):
        continue
    lines.append(line)
text = re.sub(r"\\tableofcontents\s*", "", "\n".join(lines))
name = "main_verify_1213"
open(os.path.join(SRC, name + ".tex"), "w", encoding="utf-8", newline="\n").write(text)
for _ in range(2):
    subprocess.run(["xelatex", "-interaction=nonstopmode", name + ".tex"],
                   cwd=SRC, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
log = open(os.path.join(SRC, name + ".log"), encoding="utf-8", errors="replace").read()
err = len(re.findall(r"^! ", log, re.M))
ovf = len(re.findall(r"^Overfull \\hbox", log, re.M))
und = len(re.findall(r"^Underfull \\hbox", log, re.M))
mis = len(re.findall(r"Missing character", log))
print("ch12+ch13 成对: error=%d overfull=%d underfull=%d missing=%d -> %s"
      % (err, ovf, und, mis, "PASS" if err == 0 and ovf == 0 and mis == 0 else "FAIL"))
for m in re.findall(r"^! .*", log, re.M)[:6]:
    print("   ", m[:140])
if "--keep" not in sys.argv:
    for ext in (".tex", ".aux", ".log", ".out", ".toc", ".pdf"):
        p = os.path.join(SRC, name + ext)
        if os.path.exists(p):
            os.remove(p)
