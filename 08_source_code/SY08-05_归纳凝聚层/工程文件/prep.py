# -*- coding: utf-8 -*-
"""SY08-05 底本预处理：逐页文本、逐页图像、裁图。

用法：
  python prep.py extract            # 生成 pages/pNNN.txt 与 pages/pNNN.png
  python prep.py crop 12 0.10 0.55 out.png   # 第 12 页，y 从 10% 到 55%，整宽
  python prep.py cropx 12 0.05 0.5 0.1 0.6 out.png  # 第 12 页，(x0,y0,x1,y1) 均为比例

PAGE 编号 = PDF 页 = 印刷页（底本 p1 = 书名页/目录，p3 起为 Introduction）。
"""
import os
import sys
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PDF = os.path.join(ROOT, "底本_Gaitsgory_IndCoherentSheaves_arXiv1105.4857.pdf")
PAGES = os.path.join(HERE, "pages")

LIG = {"\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi",
       "\ufb04": "ffl", "\ufb05": "st", "\ufb06": "st"}


def norm(s):
    for k, v in LIG.items():
        s = s.replace(k, v)
    return s


def extract(dpi=160):
    os.makedirs(PAGES, exist_ok=True)
    doc = pymupdf.open(PDF)
    for i, page in enumerate(doc, 1):
        txt = norm(page.get_text())
        with open(os.path.join(PAGES, "p%03d.txt" % i), "w", encoding="utf-8") as f:
            f.write(txt)
        pix = page.get_pixmap(dpi=dpi)
        pix.save(os.path.join(PAGES, "p%03d.png" % i))
    print("pages:", doc.page_count, "->", PAGES)


def _page(n):
    doc = pymupdf.open(PDF)
    return doc, doc[n - 1]


def crop(n, y0, y1, out):
    doc, page = _page(n)
    r = page.rect
    clip = pymupdf.Rect(r.x0, r.y0 + r.height * y0, r.x1, r.y0 + r.height * y1)
    page.get_pixmap(dpi=200, clip=clip).save(out)
    print("wrote", out)


def cropx(n, x0, y0, x1, y1, out):
    doc, page = _page(n)
    r = page.rect
    clip = pymupdf.Rect(r.x0 + r.width * x0, r.y0 + r.height * y0,
                        r.x0 + r.width * x1, r.y0 + r.height * y1)
    page.get_pixmap(dpi=220, clip=clip).save(out)
    print("wrote", out)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "extract"
    if cmd == "extract":
        extract()
    elif cmd == "crop":
        crop(int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5])
    elif cmd == "cropx":
        cropx(int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]),
              float(sys.argv[5]), float(sys.argv[6]), sys.argv[7])
    else:
        raise SystemExit(__doc__)
