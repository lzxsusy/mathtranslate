#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 datasets/glc 的概念卡导入成「概念积木」（kind=definition）。

卡片自带三锚：sources[0].pages（印刷页）、pdf_pages（成品页）、anchor（源码定位串），
比自动抽取的卡片锚更可靠，正好补 SY02-33 的概念层。
卡片 related 转成 `concept:<id>` 依赖边。
"""
import argparse
import glob
import json
import os
import re


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cards", required=True)
    ap.add_argument("--pkg", default="GLC")
    ap.add_argument("--title", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--exclude", default="", help="已有积木文件，其编号出现过的定理卡跳过")
    ap.add_argument("--date", default="2026-12-10")
    a = ap.parse_args()

    skip_nums = set()
    if a.exclude and os.path.exists(a.exclude):
        for line in open(a.exclude, encoding="utf-8"):
            r = json.loads(line)
            skip_nums.add(r["loc"]["number"])

    out, skipped = [], 0
    for fp in sorted(glob.glob(os.path.join(a.cards, "**", "*.json"), recursive=True)):
        d = json.load(open(fp, encoding="utf-8"))
        cid = d.get("id", "")
        slug = cid.split("/")[-1] or os.path.splitext(os.path.basename(fp))[0]
        aliases = d.get("aliases", [])
        m = None
        for al in aliases:
            m = re.search(r"定理\s*([0-9]+(?:\.[0-9]+)+)", al) or re.search(r"Theorem\s*([0-9]+(?:\.[0-9]+)+)", al)
            if m:
                break
        if m and m.group(1) in skip_nums:
            skipped += 1
            continue
        text = (d.get("definition") or {}).get("text") or d.get("summary") or ""
        if len(text) < 20:
            continue
        src = (d.get("sources") or [{}])[0]
        pages = src.get("pages") or [0]
        pdf_pages = src.get("pdf_pages") or [0]
        anchor = src.get("anchor", "")
        tex_file = anchor.split(":")[0] if anchor else ""
        out.append({
            "brick_id": f"{a.pkg}:concept:{slug}",
            "kind": "definition",
            "work": {"pkg": a.pkg, "title": a.title, "path": "datasets/glc"},
            "loc": {"block": "concept", "number": slug, "label": cid, "tex_file": tex_file,
                    "line": 0, "source_page_range": src.get("section", "")},
            "statement_zh": text,
            "title_zh": d.get("title", ""),
            "hypotheses_zh": "", "proof_skeleton_zh": "", "role_zh": "",
            "deps": [f"concept:{r}" for r in d.get("related", [])],
            "quote_original": "",
            "anchors": {"orig_page": int(pages[0] or 0), "product_pdf_page": int(pdf_pages[0] or 0),
                        "translation_anchor": anchor},
            "status": d.get("status") if d.get("status") in ("reviewed", "published") else "reviewed",
            "provenance": {"tool": "import_cards.py", "date": a.date,
                           "source": os.path.relpath(fp, os.path.dirname(a.cards)).replace("\\", "/")},
        })
    with open(a.out, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"[ok] {len(out)} concept bricks, skipped {skipped} theorem-cards -> {a.out}")


if __name__ == "__main__":
    main()
