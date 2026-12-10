#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把底本手写讲义 PDF 渲染成逐页 PNG（只落到 _local/，不进仓库）。

底本不在仓库里（L4：扫描件禁入）。请先把 PDF 放到本机任意位置，再用环境变量指路：

    set LEC_PDF=C:\\path\\to\\LectureIII_ToPost.pdf
    python tools/render_pages.py            # 默认 150 dpi
    python tools/render_pages.py 200

输出：_local/pages/pNN.png 与 source/pageinfo.json（页数、尺寸、sha256）。
"""
import hashlib
import io
import json
import os
import sys

import fitz  # PyMuPDF

META = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "工程文件", "work", "meta.json")
META_DATA = json.load(io.open(META, encoding="utf-8"))


PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTDIR = os.path.join(PKG, "_local", "pages")
INFO = os.path.join(PKG, "source", "pageinfo.json")


def main():
    dpi = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    pdf = os.environ.get("LEC_PDF")
    if not pdf:
        sys.exit("请设置环境变量 LEC_PDF，指向 LectureIII_ToPost.pdf")
    if not os.path.exists(pdf):
        sys.exit("找不到 %s" % pdf)

    raw = open(pdf, "rb").read()
    doc = fitz.open(stream=raw, filetype="pdf")
    os.makedirs(OUTDIR, exist_ok=True)
    pages = []
    for i, pg in enumerate(doc, 1):
        pix = pg.get_pixmap(dpi=dpi)
        name = "p%02d.png" % i
        pix.save(os.path.join(OUTDIR, name))
        pages.append({"page": i, "file": name, "w": pix.width, "h": pix.height,
                      "text_chars": len(pg.get_text().strip())})
    os.makedirs(os.path.dirname(INFO), exist_ok=True)
    with io.open(INFO, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"source": META_DATA.get("src_note", ""),
                   "pages": len(doc), "dpi": dpi,
                   "sha256": hashlib.sha256(raw).hexdigest(),
                   "page_list": pages}, f, ensure_ascii=False, indent=1)
    print("渲染 %d 页 → %s（%d dpi）" % (len(doc), OUTDIR, dpi))


if __name__ == "__main__":
    main()
