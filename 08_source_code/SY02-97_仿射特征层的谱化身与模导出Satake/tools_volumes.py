# -*- coding: utf-8 -*-
"""SY02-97：把两篇分别编译成独立成品（各自从第 1 页编号），另出一份合订本。

用法：
    python tools_volumes.py            # 两份独立 + 合订本
    python tools_volumes.py A / B      # 只出某一篇
"""
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码")
OUT = os.path.join(ROOT, "成品")
MIK = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"

A_NAME = "SY02-97A_仿射特征层的谱化身（Ben-Zvi–Nadler–Preygel）.pdf"
B_NAME = "SY02-97B_Kostant截面与模导出Satake等价（Riche）.pdf"


def env():
    e = dict(os.environ)
    e["PATH"] = e.get("PATH", "") + ";" + MIK
    e["PYTHONIOENCODING"] = "utf-8"
    return e


def xelatex(tex, passes=2):
    for _ in range(passes):
        subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", tex],
                       cwd=SRC, env=env(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def log_stats(tex):
    base = os.path.splitext(tex)[0]
    p = os.path.join(SRC, base + ".log")
    if not os.path.exists(p):
        return None
    s = open(p, encoding="utf-8", errors="ignore").read()
    pages = re.search(r"Output written on .*?\((\d+) pages?", s)
    return {
        "pages": int(pages.group(1)) if pages else None,
        "err": s.count("\n! "),
        "ovh": s.count("Overfull \\hbox"),
        "ovv": s.count("Overfull \\vbox"),
        "miss": len(re.findall(r"Missing character: There is no", s)),
        "undef": len(re.findall(r"Reference .*? undefined", s)),
    }


def write_offset(n):
    open(os.path.join(SRC, "pageoffset.tex"), "w", encoding="utf-8", newline="\n").write(
        "\\setcounter{page}{%d}\n" % n)


def main():
    want = [a.upper() for a in sys.argv[1:]] or ["A", "B", "V"]
    os.makedirs(OUT, exist_ok=True)

    if "A" in want:
        write_offset(1)
        xelatex("main.tex")
        st = log_stats("main.tex")
        shutil.copyfile(os.path.join(SRC, "main.pdf"), os.path.join(OUT, A_NAME))
        print("[A] %s  ->  %s" % (st, A_NAME))

    if "B" in want:
        write_offset(1)
        xelatex("mainB.tex")
        st = log_stats("mainB.tex")
        shutil.copyfile(os.path.join(SRC, "mainB.pdf"), os.path.join(OUT, B_NAME))
        print("[B] %s  ->  %s" % (st, B_NAME))

    if "V" in want:
        # 合订本：B 接在 A 之后（页码 = A 页数 + 1）
        import fitz
        n = fitz.open(os.path.join(OUT, A_NAME)).page_count
        write_offset(n + 1)
        xelatex("mainB.tex")
        st = log_stats("mainB.tex")
        print("[V] B 起始页 %d  %s" % (n + 1, st))
        final = os.path.join(OUT, "SY02-97_仿射特征层的谱化身与模导出Satake.pdf")
        doc = fitz.open()
        doc.insert_pdf(fitz.open(os.path.join(SRC, "main.pdf")))
        doc.insert_pdf(fitz.open(os.path.join(SRC, "mainB.pdf")))
        doc.save(final, garbage=3, deflate=True)
        print("[V] %s  %d 页  %d 字节" % (os.path.basename(final), doc.page_count,
                                          os.path.getsize(final)))
    write_offset(1)


if __name__ == "__main__":
    main()
