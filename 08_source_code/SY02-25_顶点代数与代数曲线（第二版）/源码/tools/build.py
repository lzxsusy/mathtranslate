#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""整书三遍编译 + 三项指标报告。

用法（在 源码/ 目录下）：
    python tools/build.py            # 编译三遍并报告
    python tools/build.py --copy     # 编译三遍、报告，并把成品拷到 工程文件/deliverable/
"""
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

MIKTEX = r"（MiKTeX bin 目录）"
if os.path.isdir(MIKTEX) and MIKTEX not in os.environ.get("PATH", ""):
    os.environ["PATH"] = MIKTEX + os.pathsep + os.environ.get("PATH", "")


def main():
    log = os.path.join(ROOT, "main.log")
    for i in range(3):
        with open(log, "w", encoding="utf-8", errors="replace") as lf:
            r = subprocess.run(["xelatex", "-interaction=nonstopmode", "main.tex"],
                               cwd=ROOT, stdout=lf, stderr=subprocess.STDOUT, timeout=1800)
        txt = open(log, encoding="utf-8", errors="replace").read()
        errs = [l for l in txt.splitlines() if l.startswith("!")]
        if errs:
            print("第 %d 遍出现 error，停止：" % (i + 1))
            for e in errs[:20]:
                print("  ", e)
            sys.exit(1)
    txt = open(log, encoding="utf-8", errors="replace").read()
    errors = [l for l in txt.splitlines() if l.startswith("!")]
    undefined = re.findall(r"(?:Reference|Citation) .* undefined", txt)
    missing = re.findall(r"Missing character: There is no (.*?) in font", txt)
    overfull = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", txt)
    pages = re.findall(r"Output written on .*?\((\d+) pages?", txt)
    print("=" * 62)
    print("整书编译：%s 页" % (pages[-1] if pages else "?"))
    print("error              : %d" % len(errors))
    print("undefined ref/cite : %d" % len(undefined))
    print("missing character  : %d %s" % (len(missing), sorted(set(missing))[:8]))
    print("Overfull hbox      : %d（最宽 %s pt）"
          % (len(overfull), max((float(x) for x in overfull), default=0)))
    if len(overfull) > 12:
        print("  Overfull 偏多，需逐条检查。")
    if "--copy" in sys.argv and not errors:
        dst = os.path.join(ROOT, "..", "工程文件", "deliverable")
        os.makedirs(dst, exist_ok=True)
        name = "顶点代数与代数曲线（第二版）_中译注本_v1.0.pdf"
        shutil.copyfile(os.path.join(ROOT, "main.pdf"), os.path.join(dst, name))
        print("成品已拷到 工程文件/deliverable/%s" % name)


if __name__ == "__main__":
    main()
