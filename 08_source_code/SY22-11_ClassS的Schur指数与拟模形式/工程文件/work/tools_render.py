# -*- coding: utf-8 -*-
"""SY22-11：把成品逐页渲染为 PNG 到工程内 gitignored 的 work/pages_png/，供目检。

本机 DSH bundled Python 未带 PyMuPDF；优先 Artifex `mutool draw`（实测中文、公式、脚注完整），
不用会误报缺字的 poppler pdftotext 读中文 PDF。
"""
import os
import shutil
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PDF = os.path.join(ROOT, "成品", "SY22-11_ClassS的Schur指数与拟模形式.pdf")
OUT = os.path.join(ROOT, "工程文件", "work", "pages_png")
os.makedirs(OUT, exist_ok=True)

exe = shutil.which("mutool")
if not exe:
    raise SystemExit("未找到 mutool；拒绝用会丢汉字的 pdftoppm 渲染。")
pattern = os.path.join(OUT, "p%02d.png")
for old in os.listdir(OUT):
    if len(old) == 7 and old.startswith("p") and old.endswith(".png"):
        os.remove(os.path.join(OUT, old))
p = subprocess.run([exe, "draw", "-q", "-r", "150", "-o", pattern, PDF],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
print("backend mutool draw; exit", p.returncode)
if p.stderr.strip():
    print(p.stderr[:1000])
print("rendered pages ->", OUT)
print("files:", sorted(f for f in os.listdir(OUT) if f.startswith("p") and f.endswith(".png")))
