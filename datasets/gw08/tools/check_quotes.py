#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""校验 gw08 卡片 sources[].quote 是否逐字出现在所声明印刷页的英文文本层中。

用法：
    python datasets/gw08/tools/check_quotes.py
    python datasets/gw08/tools/check_quotes.py --verbose

口径：
- 页文本取 `C:/Users/admin/Downloads/gw08_work/pages/pNNN.txt`，NNN = 印刷页（三位）。
- 归一化：合并行尾连字符断词、折叠所有空白、统一弯引号/连字符、去零宽字符。
- 只支持 ASCII 引文；引文里若含公式残片，先人工确认再改卡。
"""
import glob
import json
import os
import re
import sys
import unicodedata

PAGES = r"C:/Users/admin/Downloads/gw08_work/pages"
SET_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def norm(s):
    s = s.replace("\u00ad", "")
    s = re.sub(r"-\s*\n\s*", "", s)          # 行尾断词
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2013", "-").replace("\u2014", "-")
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


_cache = {}


def page_text(n):
    if n not in _cache:
        p = os.path.join(PAGES, "p%03d.txt" % n)
        _cache[n] = norm(open(p, encoding="utf-8", errors="replace").read()) if os.path.exists(p) else ""
    return _cache[n]


def main():
    verbose = "--verbose" in sys.argv
    bad = 0
    total = 0
    for sub in ("concepts", "derivations"):
        for fn in sorted(glob.glob(os.path.join(SET_DIR, "cards", sub, "*.json"))):
            card = json.load(open(fn, encoding="utf-8"))
            for i, src in enumerate(card.get("sources", [])):
                q = src.get("quote", "")
                pages = src.get("pages") or []
                if not q or not pages:
                    print("MISSING  %s sources[%d]" % (card["id"], i))
                    bad += 1
                    continue
                total += 1
                nq = norm(q)
                hit = [p for p in pages if nq and nq in page_text(p)]
                if not hit:
                    bad += 1
                    print("NO-HIT   %s sources[%d] pages=%s len=%d" % (card["id"], i, pages, len(q)))
                    if verbose:
                        print("         quote: " + q[:160].replace("\n", " "))
                elif verbose:
                    print("ok       %s p.%s" % (card["id"], hit[0]))
    print("\n检查 %d 条 quote，失败 %d 条" % (total, bad))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
