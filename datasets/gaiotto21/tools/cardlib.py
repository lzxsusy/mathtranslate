#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gaiotto21 资料卡生成公共库：锚点自动定位与字段模板。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJ = ROOT.parent.parent / "08_source_code" / "SY02-63_亏格零解析几何Langlands的顶点代数构造（Gaiotto）"
PAGES = PROJ / "工程文件" / "work" / "pages"
BOOK = ("Gaiotto, Vertex Algebra constructions for (analytic) Geometric Langlands in genus zero "
        "(arXiv:2110.02255v2 [hep-th], 2024)")
_cache = {}
DEFAULT_PROVENANCE = ("依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；"
                      "引文按 pages/pNNN.txt 逐字核对。")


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
    out = []
    for ch in s:
        out.append(_LIG.get(ch, ch))
    return "".join(out)


def src(pdf, section, quote, pages=None, page_note=None):
    lines = page_lines(pdf)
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
    printed = pdf - 1 if pdf > 1 else 1
    note = page_note or (
        f"印刷页 {printed} = PDF 页 {pdf} = pages/p{pdf:03d}.txt"
        f"（p001 为无页码题名页，印刷页 1 起于 p002；印刷页 = PDF 页 − 1）。"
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
       provenance=DEFAULT_PROVENANCE):
    return {
        "id": f"gaiotto21/concept/{slug}",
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
            "checked_on": "2026-11-30",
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
