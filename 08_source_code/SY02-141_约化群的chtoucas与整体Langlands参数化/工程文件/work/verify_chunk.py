#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""verify_chunk.py — 单块编译自检（SY02-147）

用法（在工程根或任意目录）：
    python 工程文件/work/verify_chunk.py ch04
    python 工程文件/work/verify_chunk.py ch04 --keep   # 保留中间文件

做法：生成 源码/main_verify_<chunk>.tex（只 \input 目标块，文件名带块号，
      多个翻译手并行跑互不覆盖），xelatex 两遍，统计 log 的
      error / Overfull / Underfull / Missing character，
      PDF 复制到 工程文件/work/_verify/<chunk>.pdf。
退出码：0 = error=0 且 Overfull=0 且 Missing=0；1 = 有问题。
"""
import argparse
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))  # 工程根
SRC = os.path.join(ROOT, "源码")
OUT = os.path.join(HERE, "_verify")


def build_verify_tex(chunk: str) -> str:
    main = open(os.path.join(SRC, "main.tex"), encoding="utf-8").read()
    lines = []
    for line in main.split("\n"):
        m = re.match(r"\s*\\input\{chunks/(ch\d+)\.tex\}\s*$", line)
        if m:
            if m.group(1) == chunk:
                lines.append(line)
            continue
        if re.match(r"\s*\\input\{refs\.tex\}\s*$", line):
            continue
        lines.append(line)
    text = re.sub(r"\\tableofcontents\s*", "", "\n".join(lines))
    out = os.path.join(SRC, "main_verify_%s.tex" % chunk)
    open(out, "w", encoding="utf-8", newline="\n").write(text)
    return out


def run_xelatex(name: str) -> str:
    for _ in range(2):
        subprocess.run(
            ["xelatex", "-interaction=nonstopmode", name],
            cwd=SRC, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    return name.replace(".tex", ".log")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("chunk")
    ap.add_argument("--keep", action="store_true")
    args = ap.parse_args()
    chunk = args.chunk
    if not re.fullmatch(r"ch\d+", chunk):
        print("块名形如 ch01")
        return 2
    cpath = os.path.join(SRC, "chunks", chunk + ".tex")
    if not os.path.exists(cpath) or os.path.getsize(cpath) < 50:
        print("✗ %s.tex 不存在或过短（<50 字节）" % chunk)
        return 2
    build_verify_tex(chunk)
    logname = run_xelatex("main_verify_%s.tex" % chunk)
    logpath = os.path.join(SRC, logname)
    txt = open(logpath, encoding="utf-8", errors="replace").read() if os.path.exists(logpath) else ""
    errors = len(re.findall(r"^! ", txt, re.M))
    overfull = len(re.findall(r"^Overfull \\hbox", txt, re.M))
    underfull = len(re.findall(r"^Underfull \\hbox", txt, re.M))
    missing = len(re.findall(r"Missing character", txt))
    pdf = os.path.join(SRC, "main_verify_%s.pdf" % chunk)
    os.makedirs(OUT, exist_ok=True)
    if os.path.exists(pdf):
        shutil.copy(pdf, os.path.join(OUT, chunk + ".pdf"))
    ok = (errors == 0 and overfull == 0 and missing == 0)
    print("%s: error=%d overfull=%d underfull=%d missing=%d -> %s  (pdf: 工程文件/work/_verify/%s.pdf)"
          % (chunk, errors, overfull, underfull, missing, "PASS" if ok else "FAIL", chunk))
    if not ok:
        for pat in (r"^! .*", r"^Overfull \\hbox.*", r"Missing character.*"):
            for m in re.findall(pat, txt, re.M)[:5]:
                print("   ", m[:160])
    if not args.keep:
        for f in ("main_verify_%s.tex" % chunk, "main_verify_%s.aux" % chunk,
                  "main_verify_%s.out" % chunk, "main_verify_%s.toc" % chunk):
            p = os.path.join(SRC, f)
            if os.path.exists(p):
                os.remove(p)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
