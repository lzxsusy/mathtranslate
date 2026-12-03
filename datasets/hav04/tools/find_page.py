# -*- coding: utf-8 -*-
"""按中文 PDF 文本层查页 / 看页。

用法：
  python tools/find_page.py "引文串"          # 精确优先，失败则模糊；返回 PDF 页与印刷页
  python tools/find_page.py --page 21         # 打印 PDF 第 21 页（1-based）文本
  python tools/find_page.py --printed 8       # 按印刷页打印
  python tools/find_page.py --quote "引文"    # 只输出可复制的规范化引文与命中页
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, "工程文件", "page_index.json")


def norm(s: str) -> str:
    return re.sub(r"\s+", "", s)


def load():
    with open(IDX, encoding="utf-8") as f:
        return json.load(f)


def show_page(idx, pdf_page):
    for p in idx["pages"]:
        if p["pdf_page"] == pdf_page:
            print(f"=== PDF p.{pdf_page} / 印刷 p.{p['printed']} ===")
            print("\n".join(p["lines"]))
            return
    print("no such page", file=sys.stderr)


def search(idx, q, limit=5):
    qn = norm(q)
    hits = []
    for p in idx["pages"]:
        if qn and qn in p["text"]:
            hits.append((p, 1.0))
    if hits:
        return hits[:limit]
    # fuzzy: 6-char chunks
    chunks = [qn[i:i + 6] for i in range(0, max(1, len(qn) - 5), 6)]
    scored = []
    for p in idx["pages"]:
        c = sum(1 for ch in chunks if ch in p["text"])
        if c:
            r = difflib.SequenceMatcher(None, qn, p["text"]).quick_ratio() if len(p["text"]) < 20000 else 0
            scored.append((p, c / max(1, len(chunks)) + 0.001 * r))
    scored.sort(key=lambda x: -x[1])
    return scored[:limit]


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--page", type=int)
    ap.add_argument("--printed", type=int)
    ap.add_argument("--quote", action="store_true")
    ap.add_argument("--limit", type=int, default=5)
    a = ap.parse_args()
    idx = load()
    if a.page:
        show_page(idx, a.page)
        return
    if a.printed:
        show_page(idx, a.printed + 13)
        return
    if not a.query:
        ap.error("需要引文或 --page/--printed")
    hits = search(idx, a.query, a.limit)
    if not hits:
        print("未命中（文本层可能缺字或引文跨页）", file=sys.stderr)
        return 1
    for p, score in hits:
        print(f"PDF p.{p['pdf_page']}  印刷 p.{p['printed']}  score={score:.2f}")
        t = p["text"]
        qn = norm(a.query)
        i = t.find(qn[:12]) if qn else -1
        if i >= 0:
            print("  ..." + p["lines"][0][:60] if p["lines"] else "")
    if a.quote and hits:
        p = hits[0][0]
        print("\n--- 页面文本（逐字复制用）---")
        print("\n".join(p["lines"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
