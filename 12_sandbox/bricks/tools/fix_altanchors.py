#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-27 专用：按「讲」估计成品页偏移并回填 product_pdf_page。

底本 PDF 页（命题表 PDF页 列）→ 成品 PDF 页之间有一个每讲可能不同的偏移（译本把每讲标题页压掉）。
做法：对每一讲（block=lecNN）试 6..20 的偏移，统计该讲各条的编号在对应成品页上出现的比例，
取比例最高且最接近整体中位数的偏移。
"""
import argparse
import collections
import json
import re

import fitz


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bricks", required=True)
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    rows = [json.loads(line) for line in open(a.bricks, encoding="utf-8")]
    doc = fitz.open(a.pdf)
    pages = [doc[i].get_text() or "" for i in range(doc.page_count)]

    def has_num(p, num):
        return bool(re.search(r"(?<![\d.])" + re.escape(num) + r"(?![\d])", pages[p - 1]))

    by_block = collections.defaultdict(list)
    for i, r in enumerate(rows):
        by_block[r["loc"]["block"]].append(i)

    offsets = {}
    for blk, idxs in by_block.items():
        best, best_score = 12, -1
        for off in range(6, 21):
            score = 0
            for i in idxs:
                r = rows[i]
                base = r["anchors"].get("product_pdf_page") or 0
                num = r["loc"].get("number") or ""
                p = base + off
                if base and num and 1 <= p <= len(pages) and has_num(p, num):
                    score += 1
            if score > best_score or (score == best_score and abs(off - 12) < abs(best - 12)):
                best, best_score = off, score
        offsets[blk] = (best, best_score, len(idxs))

    fixed = 0
    for blk, idxs in by_block.items():
        off = offsets[blk][0]
        for i in idxs:
            r = rows[i]
            base = r["anchors"].get("product_pdf_page") or 0
            if base:
                r["anchors"]["product_pdf_page"] = base + off
                fixed += 1

    with open(a.out or a.bricks, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    for blk in sorted(offsets):
        off, sc, n = offsets[blk]
        print(f"  {blk}: offset {off}, 编号命中 {sc}/{n}")
    print(f"[ok] fixed {fixed} anchors")


if __name__ == "__main__":
    main()
