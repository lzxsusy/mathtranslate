# -*- coding: utf-8 -*-
"""SY02-87 成品构建：分别三遍编译 NY / FR，续页码，合并为单册成品 PDF。

用法: python tools_finalize.py
"""
import hashlib
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码")
OUT = os.path.join(ROOT, "成品")
NAME = "SY02-87_裤子上的SL2-PGL2几何Langlands与定型性猜想.pdf"
BIN = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"


def run(tex):
    env = dict(os.environ)
    env["PATH"] = BIN + ";" + env.get("PATH", "")
    for _ in range(3):
        subprocess.run(["xelatex", "-interaction=nonstopmode", tex],
                       cwd=SRC, env=env, capture_output=True)
    log = open(os.path.join(SRC, tex.replace(".tex", ".log")), encoding="utf-8", errors="replace").read()
    return log


def stats(log):
    return {
        "error": len(re.findall(r"(?m)^!", log)),
        "overfull": len(re.findall(r"Overfull \\hbox", log)),
        "missing": len(re.findall(r"Missing character", log)),
        "pages": int((re.search(r"Output written on .*?\((\d+) pages?", log) or [0, 0])[1]),
    }


def patch_page_start(tex, start):
    path = os.path.join(SRC, tex)
    txt = open(path, encoding="utf-8").read()
    txt = re.sub(r"\\setcounter\{page\}\{\d+\}\n", "", txt)
    txt = txt.replace("\\begin{document}", "\\begin{document}\n\\setcounter{page}{%d}" % start, 1)
    open(path, "w", encoding="utf-8").write(txt)


def main():
    import fitz

    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    ny = stats(run("main_ny.tex"))
    print("NY ", ny)
    patch_page_start("main_fr.tex", ny["pages"] + 1)
    fr = stats(run("main_fr.tex"))
    print("FR ", fr)

    a = fitz.open(os.path.join(SRC, "main_ny.pdf"))
    b = fitz.open(os.path.join(SRC, "main_fr.pdf"))
    out = fitz.open()
    out.insert_pdf(a)
    out.insert_pdf(b)
    out.set_metadata({
        "title": "裤子上 SL(2)、PGL(2) 的几何 Langlands 对应；Arinkin–Gaitsgory 定型性猜想（中译注本）",
        "author": "David Nadler, Zhiwei Yun; Dennis Færgeman, Sam Raskin（原文）；数译（中译）",
        "subject": "arXiv:1610.08398v2 + arXiv:2108.02719v1 中文译注本",
        "keywords": "geometric Langlands, pair of pants, tempered, Arinkin-Gaitsgory, 数译",
    })
    dst = os.path.join(OUT, NAME)
    out.save(dst, garbage=4, deflate=True)
    print("merged ->", dst, out.page_count, "pages")
    print("sha256[:16] =", hashlib.sha256(open(dst, "rb").read()).hexdigest()[:16])
    bad = ny["error"] + fr["error"]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
