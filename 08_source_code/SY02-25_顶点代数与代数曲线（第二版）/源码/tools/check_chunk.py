#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""单块编译自检。

用法（在 源码/ 目录下）：
    python tools/check_chunk.py ch05a
    python tools/check_chunk.py intro ch01 ch02a

做的事：为每个块生成一个只含 preamble + 该块的临时主文件，用 xelatex 编译两遍，
报告 error / undefined / missing character / Overfull 四项指标。
不改动任何正式文件；临时文件放在 _build/ 下（已被 .gitignore 忽略）。
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BUILD = os.path.join(ROOT, "_build")

MIKTEX = r"（MiKTeX bin 目录）"
if os.path.isdir(MIKTEX) and MIKTEX not in os.environ.get("PATH", ""):
    os.environ["PATH"] = MIKTEX + os.pathsep + os.environ.get("PATH", "")

# 块 -> 章号（用于 \setcounter{chapter}）
CHAPTER_OF = {
    "intro": 0, "ch01": 1, "ch02a": 2, "ch02b": 2, "ch03": 3, "ch04": 4,
    "ch05a": 5, "ch05b": 5, "ch06a": 6, "ch06b": 6, "ch07": 7, "ch08a": 8,
    "ch08b": 8, "ch09": 9, "ch10a": 10, "ch10b": 10, "ch11": 11, "ch12": 12,
    "ch13": 13, "ch14": 14, "ch15a": 15, "ch15b": 15, "ch16a": 16, "ch16b": 16,
    "ch17a": 17, "ch17b": 17, "ch18a": 18, "ch18b": 18, "ch19a": 19, "ch19b": 19,
    "ch20a": 20, "ch20b": 20, "appendix": 0,
}


# 块 -> 首节号（b 块从章中间起，须把 section 计数器对齐）
SECTION_OF = {
    "ch01": 1, "ch02a": 1, "ch02b": 4, "ch03": 1, "ch04": 1,
    "ch05a": 1, "ch05b": 4, "ch06a": 1, "ch06b": 5, "ch07": 1,
    "ch08a": 1, "ch08b": 4, "ch09": 1, "ch10a": 1, "ch10b": 4,
    "ch11": 1, "ch12": 1, "ch13": 1, "ch14": 1, "ch15a": 1, "ch15b": 4,
    "ch16a": 1, "ch16b": 5, "ch17a": 1, "ch17b": 3, "ch18a": 1, "ch18b": 4,
    "ch19a": 1, "ch19b": 4, "ch20a": 1, "ch20b": 4,
}


def run_one(block):
    chapter = CHAPTER_OF.get(block, 0)
    outdir = os.path.join(BUILD, block)
    os.makedirs(outdir, exist_ok=True)
    tex = os.path.join(BUILD, "check_%s.tex" % block)
    with open(tex, "w", encoding="utf-8") as f:
        f.write("\\input{preamble}\n\\begin{document}\n")
        if block == "appendix":
            f.write("\\appendix\n")
        else:
            f.write("\\mainmatter\n\\setcounter{chapter}{%d}\n" % max(chapter - 1, 0))
            sec = SECTION_OF.get(block)
            if sec:
                f.write("\\setcounter{section}{%d}\n" % (sec - 1))
        f.write("\\input{chunks/%s}\n\\end{document}\n" % block)
    log = os.path.join(outdir, "check.log")
    for _ in range(2):
        with open(log, "w", encoding="utf-8", errors="replace") as lf:
            subprocess.run(
                ["xelatex", "-interaction=nonstopmode", "-halt-on-error",
                 "-output-directory=" + outdir, tex],
                cwd=ROOT, stdout=lf, stderr=subprocess.STDOUT, timeout=600,
            )
    txt = open(log, encoding="utf-8", errors="replace").read()
    errors = [l for l in txt.splitlines() if l.startswith("!")]
    missing = len(re.findall(r"Missing character", txt))
    overfull = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)[^\n]*", txt)
    undefined = len(re.findall(r"Reference .* undefined", txt))
    pages = re.findall(r"Output written on .*?\((\d+) pages?", txt)
    ok = not errors
    print("=" * 62)
    print("块 %-8s  %s" % (block, "通过" if ok else "失败"))
    print("  页数 %s | error %d | undefined %d | missing char %d | Overfull %d"
          % (pages[-1] if pages else "?", len(errors), undefined, missing, len(overfull)))
    if errors:
        for e in errors[:12]:
            print("  ", e)
    if overfull:
        print("  Overfull 最宽：%s pt" % max(float(x) for x in overfull))
    return ok


def main():
    blocks = sys.argv[1:]
    if not blocks:
        print(__doc__)
        sys.exit(2)
    allok = True
    for b in blocks:
        if not os.path.exists(os.path.join(ROOT, "chunks", b + ".tex")):
            print("缺块：chunks/%s.tex" % b)
            allok = False
            continue
        allok &= run_one(b)
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
