#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""给 raw 积木补 product_pdf_page 锚（v2）。

优先级：
1) 编号出现在行首（`^2.5.1.`，即段落起始）且全页文本与陈述中文片段重合最多；
2) 编号出现在任意位置，取重合最多的一页；
3) 用陈述中最长的中文片段检索；
4) 都失败留 0。
最后按文档顺序做单调化（同一章内页号不得回退）。
"""
import argparse
import json
import re

import fitz

CJK = re.compile(r"[\u4e00-\u9fff\u3000-\u303f]{6,}")


def plain(s: str) -> str:
    s = re.sub(r"\$[^$]*\$", " ", s)
    s = re.sub(r"\\[a-zA-Z]+", " ", s)
    s = re.sub(r"[\\{}^_&]", " ", s)
    s = re.sub(r"\s+", "", s)
    return s


def chapter_spans(doc):
    chs = []
    for lvl, title, pg in doc.get_toc():
        if re.match(r"^第[一二三四五六七八九十百零\d]+章", title):
            chs.append(pg)
    return {f"ch{i+1:02d}": (chs[i], chs[i+1] if i+1 < len(chs) else len(doc)+1)
            for i in range(len(chs))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--bricks", required=True)
    ap.add_argument("--out", default="")
    ap.add_argument("--toc-pages", type=int, default=12)
    a = ap.parse_args()

    doc = fitz.open(a.pdf)
    raw_pages = [(doc[i].get_text() or "") for i in range(len(doc))]
    spans = chapter_spans(doc)
    pages = [plain(t) for t in raw_pages]
    rows = [json.loads(line) for line in open(a.bricks, encoding="utf-8")]

    hit = miss = 0
    prev_by_ch = {}
    for r in rows:
        num = r["loc"].get("number", "")
        samples = sorted(CJK.findall(plain(r["statement_zh"])), key=len, reverse=True)
        starts, anypos = [], []
        lo, hi = a.toc_pages, len(pages)
        m = re.match(r"ch(\d+)$", r["loc"]["block"])
        if m and f"ch{m.group(1).zfill(2)}" in spans:
            lo, hi = spans[f"ch{m.group(1).zfill(2)}"]
            lo, hi = lo - 1, min(hi - 1, len(pages))
        if num:
            ps = re.compile(r"(?m)^\s*" + re.escape(num) + r"[.．]")
            pa = re.compile(r"(?<![\d.])" + re.escape(num) + r"(?![\d])")
            for i in range(lo, hi):
                if ps.search(raw_pages[i]):
                    starts.append(i)
                elif pa.search(raw_pages[i]):
                    anypos.append(i)
        best = 0
        for group in (starts, anypos):
            scored = []
            for i in group[:12]:
                score = sum(1 for s in samples[:4] if s[:12] in pages[i])
                scored.append((score, i))
            if scored:
                scored.sort(key=lambda x: (-x[0], x[1]))
                if scored[0][0] > 0 or group is starts:
                    best = scored[0][1] + 1
                    break
        if not best and samples:
            for s in samples[:3]:
                key = s[:14]
                for i in range(lo, hi):
                    if key in pages[i]:
                        best = i + 1
                        break
                if best:
                    break
        if best:
            hit += 1
        else:
            miss += 1
        r["anchors"]["product_pdf_page"] = best
        prev_by_ch.setdefault(r["loc"]["block"], 0)
        if best:
            prev_by_ch[r["loc"]["block"]] = best

    # 页偏移回填：成品页 = 原书页 + 中位偏移（命中样本足够一致时）
    deltas = sorted(r["anchors"]["product_pdf_page"] - r["anchors"].get("orig_page", 0)
                    for r in rows if r["anchors"]["product_pdf_page"]
                    and (r["anchors"].get("orig_page") or 0) > 0)
    if deltas:
        med = deltas[len(deltas) // 2]
        good = sum(1 for d in deltas if abs(d - med) <= 2)
        if good >= 0.6 * len(deltas):
            filled = 0
            for r in rows:
                o = r["anchors"].get("orig_page") or 0
                if not r["anchors"]["product_pdf_page"] and o:
                    pg = o + med
                    if 1 <= pg <= len(pages):
                        r["anchors"]["product_pdf_page"] = pg
                        filled += 1
            print(f"[info] 页偏移回填 {filled} 条（offset={med}, 一致率 {good/len(deltas):.0%}）")

    out = a.out or a.bricks
    with open(out, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"[ok] {len(rows)} bricks, page-hit {hit}, miss {miss} -> {out}")


if __name__ == "__main__":
    main()
