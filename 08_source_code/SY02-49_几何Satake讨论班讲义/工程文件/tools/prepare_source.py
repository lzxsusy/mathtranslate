# -*- coding: utf-8 -*-
r"""prepare_source.py —— SY02-49 的底本预处理（文本层抽取 / 页面图渲染）。

底本 PDF 与从中抽出的原文文本**不入仓**（原文级别 L4）。本脚本只用于在本机复现
`工程文件/work/原文/` 与 `工程文件/work/pages/`；换机器时对着自己的底本重跑即可。
分节文本（`sNN_pAA-BB.txt`）是在抽出的整页文本上手切并加页标记的，切分表见
`工程文件/BRIEF.md` §2，本脚本不重复实现。

用法（在工程根 `08_source_code/SY02-49_几何Satake讨论班讲义/` 下）：

    python 工程文件/tools/prepare_source.py --pdf D:/path/to/seminar.pdf --extract
    python 工程文件/tools/prepare_source.py --pdf D:/path/to/seminar.pdf --render --dpi 150

`--extract` 写 `工程文件/work/原文/{原文全文.txt,raw_pages.json}`；
`--render` 写 150 dpi 灰度页面图 `工程文件/work/pages/pNNN.png`。
依赖 pymupdf（`pip install pymupdf`）。
"""
from __future__ import annotations

import argparse
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))          # 工程根
WORK = os.path.join(ROOT, "工程文件", "work")
SRC = os.path.join(WORK, "原文")
PAGES = os.path.join(WORK, "pages")


def extract(pdf: str) -> None:
    import pymupdf

    os.makedirs(SRC, exist_ok=True)
    doc = pymupdf.open(pdf)
    pages = [{"page": i + 1, "text": p.get_text()} for i, p in enumerate(doc)]
    with io.open(os.path.join(SRC, "raw_pages.json"), "w", encoding="utf-8") as f:
        json.dump(pages, f, ensure_ascii=False, indent=1)
    with io.open(os.path.join(SRC, "原文全文.txt"), "w", encoding="utf-8") as f:
        for p in pages:
            f.write("\n\n########## 原文第 %d 页 ##########\n\n" % p["page"])
            f.write(p["text"])
    print("extract: %d pages -> %s" % (len(pages), SRC))


def render(pdf: str, dpi: int) -> None:
    import pymupdf

    os.makedirs(PAGES, exist_ok=True)
    doc = pymupdf.open(pdf)
    for i, page in enumerate(doc):
        pix = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
        pix.save(os.path.join(PAGES, "p%03d.png" % (i + 1)))
    print("render: %d pages @ %d dpi -> %s" % (len(doc), dpi, PAGES))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", default="", help="底本 PDF 路径（不随仓分发）")
    ap.add_argument("--extract", action="store_true")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("--dpi", type=int, default=150)
    a = ap.parse_args()
    if a.extract:
        extract(a.pdf)
    if a.render:
        render(a.pdf, a.dpi)


if __name__ == "__main__":
    main()
