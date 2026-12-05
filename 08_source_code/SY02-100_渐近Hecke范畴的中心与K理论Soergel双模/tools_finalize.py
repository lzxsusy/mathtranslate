#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-100 成品流水线：两篇分别三遍 xelatex → 统计 → 合并 → 拷贝到 成品/ 并报告。

流程：
  1. 编译 源码/main.tex（第一篇，34 页原文；译文页数会变），取实际页数 N
  2. 把 源码/main2.tex 里的 \\setcounter{page}{...} 改成 N+1（页码连续）
  3. 编译 源码/main2.tex 三遍
  4. 两份日志都要求 error=0 / Overfull \\hbox=0 / Overfull \\vbox=0 /
     Missing character=0 / 未定义引用=0
  5. fitz 合并成 成品/SY02-100_渐近Hecke范畴的中心与K理论Soergel双模.pdf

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
NAME = "SY02-100_渐近Hecke范畴的中心与K理论Soergel双模"
PDF1 = os.path.join(SRC, "main.pdf")
PDF2 = os.path.join(SRC, "main2.pdf")
LOG1 = os.path.join(SRC, "main.log")
LOG2 = os.path.join(SRC, "main2.log")


def env():
    e = dict(os.environ)
    e["PATH"] = MIXTEX + os.pathsep + e.get("PATH", "")
    e["TEXINPUTS"] = os.path.join(SRC, "preamble") + os.pathsep + SRC + os.pathsep
    return e


def compile_three(tex):
    for i in range(1, 4):
        r = subprocess.run(
            ["xelatex", "-interaction=nonstopmode", tex],
            cwd=SRC, env=env(), capture_output=True, timeout=1800,
        )
        print("[xelatex] %s pass %d rc=%d" % (tex, i, r.returncode))
        if r.returncode != 0:
            tail = r.stdout.decode("utf-8", "replace")[-2000:]
            print(tail)
            sys.exit(1)


def summarize(logpath, pdfname):
    log = open(logpath, encoding="utf-8", errors="replace").read()
    err = len(re.findall(r"(?m)^!", log))
    ovh = len(re.findall(r"Overfull \\hbox", log))
    ovv = len(re.findall(r"Overfull \\vbox", log))
    miss = len(re.findall(r"Missing character", log))
    undef = len(re.findall(r"LaTeX Warning: (?:Reference|Citation).*undefined", log))
    m = re.search(r"Output written on " + re.escape(pdfname) + r" \((\d+) pages?", log)
    pages = int(m.group(1)) if m else 0
    print(
        "[log] %-9s error=%d overfull_hbox=%d overfull_vbox=%d missing_char=%d undefined=%d pages=%d"
        % (pdfname, err, ovh, ovv, miss, undef, pages)
    )
    return dict(err=err, ovh=ovh, ovv=ovv, miss=miss, undef=undef, pages=pages)


def set_page_offset(next_page):
    p = os.path.join(SRC, "main2.tex")
    s = open(p, encoding="utf-8").read()
    s2, n = re.subn(r"\\setcounter\{page\}\{\d+\}", r"\\setcounter{page}{%d}" % next_page, s)
    if n != 1:
        print("!! main2.tex 里没找到唯一的 \\setcounter{page}{...}（找到 %d 处）" % n)
        sys.exit(3)
    if s2 != s:
        open(p, "w", encoding="utf-8", newline="\n").write(s2)
        print("[page] main2.tex 起始页设为 %d" % next_page)


def merge():
    import fitz  # PyMuPDF

    doc = fitz.open()
    for p in (PDF1, PDF2):
        with fitz.open(p) as d:
            doc.insert_pdf(d)
    os.makedirs(OUT, exist_ok=True)
    dst = os.path.join(OUT, NAME + ".pdf")
    doc.set_metadata({"title": "渐近 Hecke 范畴的中心与 K-理论 Soergel 双模（数译 SY02-100）",
                      "author": "Liam Rogel, Ulrich Thiel; Jens Niklas Eberhardt"})
    doc.save(dst, garbage=3, deflate=True)
    pages = doc.page_count
    doc.close()
    data = open(dst, "rb").read()
    print("[out] %s" % dst)
    print("[out] pages=%d bytes=%d sha256=%s" % (pages, len(data), hashlib.sha256(data).hexdigest()[:16]))
    return dst


def main():
    compile_three("main.tex")
    s1 = summarize(LOG1, "main.pdf")
    if s1["pages"] == 0:
        sys.exit(2)
    set_page_offset(s1["pages"] + 1)
    compile_three("main2.tex")
    s2 = summarize(LOG2, "main2.pdf")
    bad = [k for k in ("err", "ovh", "ovv", "miss", "undef") if s1[k] or s2[k]]
    if bad:
        print("!! 仍有问题：", ", ".join(bad))
        sys.exit(2)
    merge()


if __name__ == "__main__":
    main()
