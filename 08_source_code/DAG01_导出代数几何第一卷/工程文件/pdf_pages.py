#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""PDF 页抽取：文本 / 渲图。

用法（在 DAG-数译/ 下运行）：
    python tools/pdf_pages.py text vol1 44-52 -o build/txt/vol1-p44-52.txt
    python tools/pdf_pages.py text vol1 44,46,48
    python tools/pdf_pages.py png  vol1 232 --dpi 150 -o build/png/p232.png
    python tools/pdf_pages.py png  vol1 44-46 --dpi 120          # 自动命名

文本模式输出带 `===== PDF PAGE n =====` 分隔，UTF-8。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
ORIG = ROOT / "original"


def parse_pages(spec: str, n: int) -> list[int]:
    out: list[int] = []
    for part in spec.replace(" ", "").split(","):
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            a, b = int(a), int(b)
            if a > b:
                a, b = b, a
            out.extend(range(a, b + 1))
        else:
            out.append(int(part))
    out = [p for p in out if 1 <= p <= n]
    if not out:
        raise SystemExit(f"页范围 {spec!r} 不在 1..{n}")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["text", "png"])
    ap.add_argument("vol", choices=["vol1", "vol2"])
    ap.add_argument("pages", help="如 44-52 或 44,46,48")
    ap.add_argument("-o", "--out", default=None, help="输出文件（text）或 PNG 路径（png 单页）")
    ap.add_argument("--dpi", type=int, default=150)
    args = ap.parse_args()

    pdf = ORIG / f"{args.vol}.pdf"
    if not pdf.exists():
        raise SystemExit(f"找不到 {pdf}")
    doc = pymupdf.open(pdf)
    pages = parse_pages(args.pages, doc.page_count)

    if args.mode == "text":
        chunks = []
        for p in pages:
            chunks.append(f"\n===== PDF PAGE {p} =====\n")
            chunks.append(doc[p - 1].get_text("text"))
        text = "".join(chunks)
        if args.out:
            out = Path(args.out)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text, encoding="utf-8")
            print(f"写入 {out}（{len(pages)} 页，{len(text)} 字符）")
        else:
            sys.stdout.reconfigure(encoding="utf-8")
            sys.stdout.write(text)
        return

    # png
    if args.out and len(pages) == 1:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        pix = doc[pages[0] - 1].get_pixmap(dpi=args.dpi)
        pix.save(out)
        print(f"写入 {out}（page {pages[0]}, {pix.width}x{pix.height}）")
        return
    base = Path(args.out) if args.out else ROOT / "build" / "png" / args.vol
    if base.suffix.lower() == ".png":
        base = base.with_suffix("")
    base.parent.mkdir(parents=True, exist_ok=True)
    for p in pages:
        out = Path(f"{base}-p{p}.png")
        pix = doc[p - 1].get_pixmap(dpi=args.dpi)
        pix.save(out)
        print(f"写入 {out}（{pix.width}x{pix.height}）")


if __name__ == "__main__":
    main()
