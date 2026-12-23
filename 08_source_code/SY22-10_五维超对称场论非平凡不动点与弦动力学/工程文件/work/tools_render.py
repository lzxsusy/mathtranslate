# -*- coding: utf-8 -*-
"""SY22-10：把成品逐页渲染为 PNG 到工程内 gitignored 的 work/pages_png/，供目检。

实测：本机 DSH bundled Python 未带 PyMuPDF；MiKTeX 的 poppler（pdftoppm/pdftotext）
读取 ctex/Fandol 中文 PDF 时缺 Adobe-GB1 CMap，图中汉字会丢失，**不能**用于目检。
故优先 PyMuPDF；缺失时回退到已安装的 Artifex `mutool draw`（实测汉字、公式、脚注完整）。
"""
import os
import shutil
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PDF = os.path.join(ROOT, "成品", "SY22-10_五维超对称场论非平凡不动点与弦动力学.pdf")
OUT = os.path.join(ROOT, "工程文件", "work", "pages_png")
os.makedirs(OUT, exist_ok=True)

try:
    import pymupdf
    d = pymupdf.open(PDF)
    print("backend pymupdf; pages", d.page_count)
    for i, p in enumerate(d):
        txt = p.get_text("text").replace("\n", " ")
        print("=== page", i + 1, "chars", len(txt), "===")
        print(txt[:220])
        p.get_pixmap(dpi=120).save(os.path.join(OUT, "p%02d.png" % (i + 1)))
except ImportError:
    exe = shutil.which("mutool")
    if not exe:
        raise SystemExit("未找到 mutool，且无 pymupdf；拒绝用会丢汉字的 pdftoppm 渲染。")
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
