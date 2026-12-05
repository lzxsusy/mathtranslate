# -*- coding: utf-8 -*-
"""SY02-111 施工脚本 D：编译 源码/main.tex 并统计验收数字。

用法：python 工程文件/tools_build.py [passes]
输出：页数、字节、error / Overfull hbox / Overfull vbox / Missing character / 未定义引用 计数。
三项以上为 0 才算过闸。
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "源码")
MIKTEX = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"
XELATEX = os.path.join(MIKTEX, "xelatex.exe")


def run(passes=3):
    env = dict(os.environ)
    env["PATH"] = MIKTEX + ";" + env.get("PATH", "")
    for i in range(1, passes + 1):
        r = subprocess.run(
            [XELATEX, "-interaction=nonstopmode", "-file-line-error", "main.tex"],
            cwd=SRC, env=env, capture_output=True, text=True,
            encoding="utf-8", errors="replace",
        )
        print("pass %d exit=%d" % (i, r.returncode))
        if r.returncode != 0:
            tail = [l for l in r.stdout.splitlines() if l.startswith("!") or ".tex:" in l][:15]
            for l in tail:
                print("  ", l)
    return audit()


def audit():
    log = os.path.join(SRC, "main.log")
    text = open(log, encoding="utf-8", errors="replace").read()
    errs = [l for l in text.splitlines() if re.match(r"^! ", l)]
    hbox = len(re.findall(r"^Overfull \\hbox", text, re.M))
    vbox = len(re.findall(r"^Overfull \\vbox", text, re.M))
    miss = len(re.findall(r"^Missing character:", text, re.M))
    undef = len(re.findall(r"Reference `[^']+' on page \d+ undefined", text))
    undef += len(re.findall(r"Citation `[^']+' on page \d+ undefined", text))
    pdf = os.path.join(SRC, "main.pdf")
    pages = size = 0
    if os.path.exists(pdf):
        size = os.path.getsize(pdf)
        try:
            import fitz
            pages = fitz.open(pdf).page_count
        except Exception:
            m = re.findall(r"Output written on main\.pdf \((\d+) pages", text)
            pages = int(m[-1]) if m else 0
    print("pages=%d bytes=%d error=%d overfull_hbox=%d overfull_vbox=%d missing=%d undef_ref=%d"
          % (pages, size, len(errs), hbox, vbox, miss, undef))
    if errs:
        for l in errs[:12]:
            print("  ERR:", l)
    for l in re.findall(r"^Overfull \\hbox[^\n]*", text, re.M)[:8]:
        print("  ", l[:110])
    return 0 if not errs else 1


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    sys.exit(run(n))
