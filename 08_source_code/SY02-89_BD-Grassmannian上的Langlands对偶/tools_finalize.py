# -*- coding: utf-8 -*-
"""SY02-89 成品构建：三遍 xelatex、统计、写元数据、复制到 成品/。

用法: python tools_finalize.py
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
NAME = "SY02-89_BD-Grassmannian上的Langlands对偶.pdf"
BIN = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"
TEX = "main.tex"


def run():
    env = dict(os.environ)
    env["PATH"] = BIN + ";" + env.get("PATH", "")
    logs = []
    for i in range(1, 4):
        p = subprocess.run(["xelatex", "-interaction=nonstopmode", TEX],
                           cwd=SRC, env=env, capture_output=True)
        print(f"  pass {i}: exit={p.returncode}")
        logs.append(open(os.path.join(SRC, "main.log"), encoding="utf-8", errors="replace").read())
    return logs[-1]


def stats(log):
    return {
        "error": len(re.findall(r"(?m)^!", log)),
        "overfull": len(re.findall(r"Overfull \\hbox", log)),
        "underfull": len(re.findall(r"Underfull \\hbox", log)),
        "missing": len(re.findall(r"Missing character", log)),
        "undefined": len(re.findall(r"Reference .* undefined", log)) + len(re.findall(r"Citation .* undefined", log)),
        "pages": int((re.search(r"Output written on .*?\((\d+) pages?", log) or [0, 0])[1]),
    }


def details(log):
    out = []
    for m in re.finditer(r"Overfull \\hbox \(([\d.]+)pt too wide\) (?:in paragraph at lines (\d+--\d+)|detected at line (\d+))", log):
        out.append((m.group(1), m.group(2) or m.group(3)))
    return out


def main():
    import fitz

    os.makedirs(OUT, exist_ok=True)
    log = run()
    st = stats(log)
    print("统计:", st)
    for pt, ln in details(log):
        print(f"  Overfull {pt}pt @ line {ln}")
    src_pdf = os.path.join(SRC, "main.pdf")
    dst = os.path.join(OUT, NAME)
    if not os.path.exists(src_pdf):
        print("没有生成 main.pdf")
        return 1
    doc = fitz.open(src_pdf)
    doc.set_metadata({
        "title": "Beilinson–Drinfeld Grassmann 簇上的 Langlands 对偶（中译注本）",
        "author": "Justin Campbell, Sam Raskin（原文）；数译（中译）",
        "subject": "arXiv:2310.19734v2 中文译注本",
        "keywords": "Langlands duality, Beilinson-Drinfeld Grassmannian, factorization, geometric Satake, 数译",
    })
    doc.save(dst, garbage=4, deflate=True)
    doc.close()
    data = open(dst, "rb").read()
    print("成品:", dst)
    print("页数:", st["pages"], "字节:", len(data), "sha256[:16]:", hashlib.sha256(data).hexdigest()[:16])
    return 0 if st["error"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
