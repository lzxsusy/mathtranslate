#!/usr/bin/env python3
"""把底本某一页渲染成 PNG，便于公式核对（文字层只作索引）。

用法：
    python 工程文件/tools/show_page.py 9 8            # 底本 PDF 第 9 页 -> work/_pages/09_8.png
    python 工程文件/tools/show_page.py 9 8 200        # 200 dpi
退出码 0 = 成功；1 = 找不到 PDF / 页越界。
"""
import os
import sys

import fitz  # pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "工程文件", "work", "_pages")


def find_pdf():
    """底本 PDF：环境变量 LAFF13_PDF > 工程根/底本/*.pdf > 报错。PDF 不入库，只在本机。"""
    env = os.environ.get("LAFF13_PDF")
    if env and os.path.exists(env):
        return env
    d = os.path.join(ROOT, "底本")
    if os.path.isdir(d):
        cands = sorted(f for f in os.listdir(d) if f.lower().endswith(".pdf"))
        if cands:
            return os.path.join(d, cands[0])
    return None


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: show_page.py <pdf页码> [dpi=150]")
        return 1
    page = int(sys.argv[1])
    dpi = int(sys.argv[2]) if len(sys.argv) > 2 else 150
    pdf = find_pdf()
    if pdf is None:
        print("[ERR] 未找到底本 PDF：设 LAFF13_PDF 或放到 工程根/底本/ 下")
        return 1
    os.makedirs(OUT, exist_ok=True)
    doc = fitz.open(pdf)
    if not 1 <= page <= len(doc):
        print(f"[ERR] 页越界：{page} / {len(doc)}")
        return 1
    p = doc[page - 1]
    pix = p.get_pixmap(dpi=dpi)
    out = os.path.join(OUT, f"{page:03d}.png")
    pix.save(out)
    print(f"[OK] {out}  ({pix.width}x{pix.height}, {dpi} dpi)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
