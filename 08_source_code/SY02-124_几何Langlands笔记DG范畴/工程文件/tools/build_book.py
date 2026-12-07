# -*- coding: utf-8 -*-
"""编译整书并汇总体检数字。

用法：
    python 工程文件/tools/build_book.py                    # 只体检
    python 工程文件/tools/build_book.py --out 工程文件/deliverable/xxx.pdf
    python 工程文件/tools/build_book.py --keep             # 保留临时目录便于查错

流程：把 源码/ 与 chunks 拷到临时目录 → xelatex 跑 3 遍 → 统计
! 错误、页数、Overfull/Underfull、缺字；有 --out 时把 PDF 复制过去。
退出码 0 = 0 error 且 0 Overfull。
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(PROJ, "源码")
MAIN = os.path.join(SRC, "main.tex")
XELATEX = r"C:\Users\admin\AppData\Local\Programs\MiKTeX\miktex\bin\x64\xelatex.exe"


def build(keep=False, out=None, passes=3, timeout=600):
    if not os.path.exists(XELATEX):
        print("找不到 xelatex：%s" % XELATEX)
        return 2, "no-xelatex"
    tmp = tempfile.mkdtemp(prefix="sy02124_")
    work = os.path.join(tmp, "book")
    shutil.copytree(SRC, work)
    print("临时目录：%s" % work)
    log_text = ""
    for i in range(passes):
        p = subprocess.run(
            [XELATEX, "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "main.tex"],
            cwd=work, capture_output=True, text=True, errors="replace", timeout=timeout)
        log_text = p.stdout + p.stderr
        print("第 %d 遍：rc=%d" % (i + 1, p.returncode))
        if p.returncode != 0:
            break
    logpath = os.path.join(work, "main.log")
    if os.path.exists(logpath):
        log_text += "\n" + open(logpath, encoding="utf-8", errors="replace").read()
    pdf = os.path.join(work, "main.pdf")
    code = 0
    if not os.path.exists(pdf):
        print("没有生成 PDF")
        code = 2
    else:
        errors = re.findall(r"^.*?:\d+: .*$", log_text, re.M)
        bang = [l for l in log_text.split("\n") if l.startswith("!")]
        overfull = [l for l in log_text.split("\n") if "Overfull \\hbox" in l]
        underfull = [l for l in log_text.split("\n") if "Underfull \\hbox" in l]
        missing = [l for l in log_text.split("\n") if "Missing character" in l]
        try:
            import fitz
            pages = fitz.open(pdf).page_count
        except Exception:
            pages = -1
        print("页数 %d，大小 %d 字节" % (pages, os.path.getsize(pdf)))
        print("错误 %d 个（! 行 %d），Overfull %d，Underfull %d，缺字 %d" % (
            len(errors), len(bang), len(overfull), len(underfull), len(missing)))
        for l in (bang + overfull)[:20]:
            print("   " + l[:200])
        if bang or errors or overfull:
            code = 1
        if out:
            os.makedirs(os.path.dirname(out), exist_ok=True)
            shutil.copyfile(pdf, out)
            print("已复制到 %s" % out)
    if keep:
        print("保留临时目录：%s" % tmp)
    else:
        shutil.rmtree(tmp, ignore_errors=True)
    return code, log_text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--passes", type=int, default=3)
    a = ap.parse_args()
    code, _ = build(keep=a.keep, out=a.out, passes=a.passes)
    sys.exit(code)


if __name__ == "__main__":
    main()
