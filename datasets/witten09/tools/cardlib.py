#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""witten09 资料卡生成公共库：锚点自动定位与字段模板。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJ = ROOT.parent.parent / "08_source_code" / "SY02-62_从六维看几何朗兰兹（Witten）"
PAGES = PROJ / "工程文件" / "work" / "pages"
BOOK = "Witten, Geometric Langlands From Six Dimensions (arXiv:0905.2720v1 [hep-th], 2009)"
_cache = {}


def page_lines(pdf):
    if pdf not in _cache:
        _cache[pdf] = (PAGES / f"p{pdf:03d}.txt").read_text(encoding="utf-8").splitlines()
    return _cache[pdf]


_LIG = {
    "\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi",
    "\ufb04": "ffl", "\ufb05": "st", "\ufb06": "st",
    "\u00b4": "'", "\u2019": "'", "\u2010": "-", "\u2011": "-",
    "\u2212": "-", "\u00ad": "",
}


def _norm(s):
    """把 PDF 文本层里的连字/重音/减号折叠成 ASCII，便于逐字定位。"""
    out = []
    for ch in s:
        out.append(_LIG.get(ch, ch))
    return "".join(out)


def src(pdf, section, quote, pages=None, page_note=None):
    lines = page_lines(pdf)
    # 归一化后的全文 + 每个字符所属行号（1-based）
    flat_parts, line_of, prev_space = [], [], False
    for i, ln in enumerate(lines, 1):
        if i > 1:
            flat_parts.append(" ")
            line_of.append(i - 1)
            prev_space = True
        for ch in _norm(ln):
            if ch == " ":
                if prev_space:
                    continue
                prev_space = True
            else:
                prev_space = False
            flat_parts.append(ch)
            line_of.append(i)
    flat = "".join(flat_parts)
    q = " ".join(_norm(quote).split())
    pos = flat.find(q)
    if pos < 0:
        raise SystemExit(f"quote not found on p{pdf:03d}: {quote[:70]}")
    l1 = line_of[pos]
    l2 = line_of[min(pos + len(q) - 1, len(line_of) - 1)]
    printed = pdf
    note = page_note or (
        f"印刷页 {printed} = BOOK PAGE {pdf} = PDF {pdf} = pages/p{pdf:03d}.txt"
        f"（本文印刷页码与 PDF 页码一致）。"
    )
    return {
        "book": BOOK,
        "section": section,
        "pages": pages or [printed],
        "pdf_pages": [pdf],
        "quote": quote,
        "anchor": f"工程文件/work/pages/p{pdf:03d}.txt:L{l1}-L{l2}",
        "page_note": note,
    }


def mk(slug, track, title, aliases, summary, question, definition, notation,
       key_points, formulas, pitfalls, related, sources, theorems=None,
       provenance=""):
    return {
        "id": f"witten09/concept/{slug}",
        "type": "concept",
        "track": track,
        "title": title,
        "aliases": aliases,
        "summary": summary,
        "question": question,
        "definition": {"text": definition, "notation": notation},
        "key_points": key_points,
        "formulas": formulas,
        "theorems": theorems or [],
        "pitfalls": pitfalls,
        "related": related,
        "sources": sources,
        "rights": "rewritten",
        "status": "dev",
        "verification": {
            "status": "source-only",
            "checked_on": "2026-11-29",
            "checks": [],
            "note": "仅据 arXiv 原文与工程译注核对，未做外部复核",
        },
        "provenance_note": provenance,
    }


def dump(cards):
    outdir = ROOT / "cards" / "concepts"
    for c in cards:
        p = outdir / (c["id"].rsplit("/", 1)[-1] + ".json")
        p.write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("wrote", p.name, len(p.read_bytes()), "bytes")
    print("cards:", len(cards))
