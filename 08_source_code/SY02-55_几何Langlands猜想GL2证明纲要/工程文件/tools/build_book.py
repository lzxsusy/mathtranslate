#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""整本编译：把 源码/ 拷进临时目录，xelatex 三遍，报告错误/页数/Overfull，可选复制成品。

用法：
  python 工程文件/tools/build_book.py                # 编译到临时目录，报告结果
  python 工程文件/tools/build_book.py --out 路径.pdf # 额外把 PDF 复制到指定位置
  python 工程文件/tools/build_book.py --keep         # 保留临时目录
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

XELATEX = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe"
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "源码"

ERR_RE = re.compile(r"^! (.*)$", re.M)
LRE = re.compile(r"^l\.(\d+)", re.M)
OVER_RE = re.compile(r"^Overfull \\\\[hv]box .*?at lines? (\d+)(?:--(\d+))?", re.M)
UNDER_RE = re.compile(r"^Underfull \\\\[hv]box", re.M)


def run_xelatex(cwd, passes=3):
    log = []
    for i in range(passes):
        p = subprocess.run([XELATEX, "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=str(cwd), capture_output=True, text=True, encoding="utf-8", errors="replace")
        log.append(p.stdout or "")
        if p.returncode != 0:
            return i + 1, p.returncode, "\n".join(log), False
    return passes, 0, "\n".join(log), True


def page_count(pdf):
    try:
        import fitz
        d = fitz.open(pdf)
        n = d.page_count
        d.close()
        return n
    except Exception:
        return -1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--passes", type=int, default=3)
    args = ap.parse_args()

    tmp = Path(tempfile.mkdtemp(prefix="sy0255book_"))
    work = tmp / "book"
    work.mkdir()
    for f in SRC.iterdir():
        if f.is_file():
            shutil.copy2(f, work / f.name)
    shutil.copytree(SRC / "chunks", work / "chunks")

    np_, rc, log, ok = run_xelatex(work, args.passes)
    errors = ERR_RE.findall(log)
    pages = page_count(work / "main.pdf") if (work / "main.pdf").exists() else -1
    over = OVER_RE.findall(log)
    under = len(UNDER_RE.findall(log))
    print("== xelatex %d 遍，返回码 %d，%s" % (np_, rc, "OK" if ok else "FAILED"))
    print("== 页数：%d" % pages)
    if errors:
        print("== 错误 %d 条：" % len(errors))
        for e in errors[:10]:
            print("   !", e)
        tail = log[-3000:]
        print("== 日志尾部 ==")
        print(tail)
    if over:
        print("== Overfull %d 处：" % len(over))
        for a, b in over[:15]:
            print("   line", a, "-", b if b else "")
    print("== Underfull：%d" % under)
    if ok and args.out and (work / "main.pdf").exists():
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(work / "main.pdf", out)
        print("== 成品已复制到", out)
    if args.keep:
        print("== 临时目录：", tmp)
    else:
        shutil.rmtree(tmp, ignore_errors=True)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
