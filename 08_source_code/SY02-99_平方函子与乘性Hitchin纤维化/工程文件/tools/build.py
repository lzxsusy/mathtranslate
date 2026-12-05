#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""编译 SY02-99 合卷本：xelatex 三遍 → 统计 error/Overfull/Missing character/未定义引用 → 复制成品。"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "源码")
OUT = os.path.join(ROOT, "成品")
PDF = os.path.join(OUT, "SY02-99_平方函子与乘性Hitchin纤维化.pdf")
MIKTEX = r"C:\Users\admin\AppData\Local\Programs\MiKTeX\miktex\bin\x64"
PASSES = 3


def run():
    env = dict(os.environ)
    env["PATH"] = MIKTEX + os.pathsep + env.get("PATH", "")
    env["max_print_line"] = "10000"
    for i in range(1, PASSES + 1):
        print("=== xelatex pass %d/%d ===" % (i, PASSES))
        p = subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "main.tex"],
            cwd=SRC, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        log = p.stdout.decode("utf-8", "replace")
        with open(os.path.join(SRC, "main.log"), "w", encoding="utf-8", errors="replace") as f:
            f.write(log)
        if p.returncode != 0:
            print("pass %d returncode=%d" % (i, p.returncode))
    return log


def count(log, pat):
    return len(re.findall(pat, log))


def main():
    log = run()
    errors = count(log, r"(?m)^! ")
    over_h = count(log, r"Overfull \\hbox")
    over_v = count(log, r"Overfull \\vbox")
    missing = count(log, r"Missing character")
    undef = count(log, r"(?:Reference|Citation) .* undefined")
    unref = count(log, r"undefined references")
    pdf = os.path.join(SRC, "main.pdf")
    pages = 0
    if os.path.exists(pdf):
        try:
            import fitz
            pages = len(fitz.open(pdf))
        except Exception as e:  # noqa
            print("pymupdf failed:", e)
    os.makedirs(OUT, exist_ok=True)
    if os.path.exists(pdf):
        shutil.copyfile(pdf, PDF)
    size = os.path.getsize(PDF) if os.path.exists(PDF) else 0
    sha = ""
    if size:
        with open(PDF, "rb") as f:
            sha = hashlib.sha256(f.read()).hexdigest()[:16]
    report = (
        "页数: %d\n字节: %d\nsha256前16: %s\nerror: %d\nOverfull hbox: %d\n"
        "Overfull vbox: %d\nMissing character: %d\n未定义引用/文献: %d (undefined references 提示 %d 次)\n"
        % (pages, size, sha, errors, over_h, over_v, missing, undef, unref)
    )
    print("\n===== 编译报告 =====")
    print(report)
    with open(os.path.join(ROOT, "工程文件", "work", "build_report.txt"), "w", encoding="utf-8") as f:
        f.write(report)
    if errors:
        print("---- 前 10 条错误 ----")
        for m in re.finditer(r"(?m)^! .*$", log):
            print(m.group(0))
        for m in re.finditer(r"(?m)^l\.\d+ .*$", log):
            print(m.group(0))
        print("(详见 源码/main.log)")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
