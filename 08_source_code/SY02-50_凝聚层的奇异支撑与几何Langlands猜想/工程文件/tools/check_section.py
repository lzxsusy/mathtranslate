# -*- coding: utf-8 -*-
"""check_section.py —— 单节 LaTeX 语法自检（不污染主文档）

用法（在工程根目录）：
    python 工程文件/tools/check_section.py s02
    python 工程文件/tools/check_section.py s02 s03

做法：建临时目录 engineering/work/_check/<节名>/，复制 源码/preamble.tex，
写一个最小 wrapper（book 类 + preamble + 只 input 该节），跑 xelatex，
把 error 行（以 ! 开头的行）与 stdout 里的 undefined control sequence 打印出来。
退出码 0 = 无 error。
"""
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "源码")
OUTROOT = os.path.join(ROOT, "工程文件", "work", "_check")

WRAPPER = r"""\documentclass[11pt,openany,oneside]{book}
\input{preamble}
\begin{document}
\mainmatter
\input{sec}
\end{document}
"""


def check(name):
    secs = [f for f in os.listdir(os.path.join(SRC, "sections"))
            if f.startswith(name + "-") and f.endswith(".tex")]
    sec = os.path.join(SRC, "sections", secs[0]) if secs else os.path.join(SRC, "sections", name + ".tex")
    if not os.path.exists(sec):
        print(f"[{name}] MISSING {sec}")
        return 1
    out = os.path.join(OUTROOT, name)
    os.makedirs(out, exist_ok=True)
    shutil.copy(os.path.join(SRC, "preamble.tex"), os.path.join(out, "preamble.tex"))
    shutil.copy(sec, os.path.join(out, "sec.tex"))
    open(os.path.join(out, "test.tex"), "w", encoding="utf-8").write(WRAPPER)
    log = os.path.join(out, "test.log")
    subprocess.run(["xelatex", "-interaction=nonstopmode", "test.tex"],
                   cwd=out, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    txt = open(log, encoding="utf-8", errors="replace").read() if os.path.exists(log) else ""
    errors = [ln for ln in txt.splitlines() if ln.startswith("!")]
    warns = [ln for ln in txt.splitlines() if "Undefined control sequence" in ln]
    if errors:
        print(f"[{name}] {len(errors)} error(s):")
        for e in errors[:12]:
            print("   ", e)
        for m in re.finditer(r"^! (.*)$\n.*?\nl\.(\d+)", txt, re.M | re.S):
            print(f"    -> l.{m.group(2)}: {m.group(1)}")
        return 1
    print(f"[{name}] OK (no ! errors)")
    return 0


if __name__ == "__main__":
    names = sys.argv[1:]
    if not names:
        print("usage: python 工程文件/tools/check_section.py s02 [s03 ...]")
        sys.exit(2)
    sys.exit(max(check(n) for n in names))
