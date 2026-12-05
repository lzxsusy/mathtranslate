#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""wit09 卡片生成公共件：统一键序、缩进与落盘路径。

所有 `_gen_*.py` 都调用 `emit(cards)`；`emit` 负责
- 校验 id 与文件名三段式一致；
- 按固定键序序列化（便于 diff，也便于 `card_spec_check.py` 比对）；
- 统一 2 空格缩进、UTF-8 无 BOM、行尾 LF。
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
CARDS = os.path.join(SET_DIR, "cards")

CONCEPT_ORDER = [
    "id", "type", "track", "title", "aliases", "summary", "question",
    "definition", "key_points", "formulas", "pitfalls",
    "related", "sources", "rights", "status", "provenance_note",
]
DERIV_ORDER = [
    "id", "type", "track", "title", "aliases", "summary", "question",
    "goal", "setup", "steps", "result", "gaps",
    "related", "sources", "rights", "status", "provenance_note",
]

BOOK = ("E. Witten, Geometric Langlands And The Equations Of Nahm And Bogomolny, "
        "arXiv:0905.4795v2 [hep-th], 2009, 37 pp.")
PAGE_NOTE = "印刷页 = PDF 页（底本无封面偏移，共 37 页）"
REPO_TAIL = "08_source_code/SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）/源码/chunks"


def source(section, page, quote, chunk, l1, l2, note):
    return {
        "book": BOOK,
        "section": section,
        "pages": [page],
        "pdf_pages": [page],
        "page_note": PAGE_NOTE,
        "quote": quote,
        "anchor": "%s/%s:L%d-L%d（%s）" % (REPO_TAIL, chunk, l1, l2, note),
    }


def emit(cards):
    for card in cards:
        typ = card["type"]
        order = CONCEPT_ORDER if typ == "concept" else DERIV_ORDER
        sub = "concepts" if typ == "concept" else "derivations"
        slug = card["id"].split("/")[-1]
        extra = [k for k in card if k not in order]
        if extra:
            raise SystemExit("卡片 %s 有多余键：%s" % (card["id"], extra))
        missing = [k for k in order if k not in card]
        if missing:
            raise SystemExit("卡片 %s 缺键：%s" % (card["id"], missing))
        ordered = {k: card[k] for k in order}
        d = os.path.join(CARDS, sub)
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, slug + ".json")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(ordered, f, ensure_ascii=False, indent=2)
            f.write("\n")
    print("wrote %d cards" % len(cards))
