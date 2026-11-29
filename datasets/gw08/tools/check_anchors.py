#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""检查 gw08 卡片 sources[].anchor 的行号是否落在所声明印刷页的 \\ysrc 页界内。

用法：python datasets/gw08/tools/check_anchors.py [--set gw08]
退出码 1 表示有失败项。
"""
import argparse
import glob
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SRC = os.path.join(ROOT, "08_source_code",
                   "SY02-54_超对称边界条件（Gaiotto–Witten）", "源码")

ANCHOR_RE = re.compile(r"(chunks/[^:：\s]+\.tex)\s*[:：]\s*L(\d+)(?:\s*[-–]\s*L?(\d+))?")
YSRC_RE = re.compile(r"\\ysrc\{(\d+)\}")


def chunk_order(main_tex):
    order = []
    with open(main_tex, encoding="utf-8") as fh:
        for line in fh:
            m = re.search(r"\\input\{(chunks/[^}]+)\}", line)
            if m:
                order.append(m.group(1) + ".tex")
    return order


def page_map(order):
    """返回 {(文件, 行号): 印刷页}；文件开头未标页者沿用上一文件末页。"""
    pages = {}
    cur = None
    for rel in order:
        path = os.path.join(SRC, rel.replace("/", os.sep))
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            for no, line in enumerate(fh, 1):
                m = YSRC_RE.search(line)
                if m:
                    cur = int(m.group(1))
                pages[(rel, no)] = cur
    return pages


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", default="gw08")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    main_tex = os.path.join(SRC, "main.tex")
    pages = page_map(chunk_order(main_tex))

    files = sorted(glob.glob(os.path.join(ROOT, "datasets", args.set, "cards", "*", "*.json")))
    total = fail = 0
    for path in files:
        with open(path, encoding="utf-8") as fh:
            card = json.load(fh)
        cid = card.get("id", os.path.basename(path))
        for i, src in enumerate(card.get("sources") or []):
            anchor = src.get("anchor") or ""
            pages_decl = src.get("pages") or []
            if not anchor:
                print("NOANCHOR %s sources[%d]" % (cid, i))
                fail += 1
                continue
            m = ANCHOR_RE.search(anchor)
            if not m:
                print("BADFMT %s sources[%d] %r" % (cid, i, anchor[:60]))
                fail += 1
                continue
            rel, a, b = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
            total += 1
            got = set()
            missing = False
            for no in range(a, b + 1):
                p = pages.get((rel, no), "MISSING")
                if p == "MISSING":
                    missing = True
                    break
                got.add(p)
            if missing:
                print("MISSLINE %s sources[%d] %s:L%d-L%d" % (cid, i, rel, a, b))
                fail += 1
                continue
            if not pages_decl:
                print("NOPAGES %s sources[%d]" % (cid, i))
                fail += 1
                continue
            if not got <= set(pages_decl):
                print("PAGEMISMATCH %s sources[%d] anchor=%s:L%d-L%d 实得=%s 声明=%s"
                      % (cid, i, rel, a, b, sorted(got), pages_decl))
                fail += 1
            elif args.verbose:
                print("OK %s sources[%d] p%s" % (cid, i, sorted(got)))

    print("检查 %d 条 anchor（%d 张卡），失败 %d 条" % (total, len(files), fail))
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
