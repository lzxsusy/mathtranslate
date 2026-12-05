# -*- coding: utf-8 -*-
"""生成 datasets/dg02 卡片。数据表在 data_*.py 里，这里只负责装配与写盘。"""
import glob
import json
import os
import re
import sys

SET = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(SET))
CHUNKS = os.path.join(REPO, "08_source_code",
                      "SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）", "源码", "chunks")
BOOK = "Donagi–Gaitsgory, The Gerbe of Higgs Bundles (arXiv:math/0005132v3)"
PAGE_NOTE = "印刷页 = PDF 页（底本共 48 页）"


def page_segments():
    marks = []
    for f in sorted(glob.glob(os.path.join(CHUNKS, "*.tex"))):
        lines = open(f, encoding="utf-8").read().splitlines()
        for i, l in enumerate(lines):
            for m in re.finditer(r"\\ysrc\{(\d+)\}", l):
                marks.append((os.path.basename(f), i + 1, int(m.group(1))))
    segs = {}
    cache = {}

    def nlines(f):
        if f not in cache:
            cache[f] = len(open(os.path.join(CHUNKS, f), encoding="utf-8").read().splitlines())
        return cache[f]

    for k, (f, ln, p) in enumerate(marks):
        if k + 1 == len(marks):
            segs.setdefault(p, []).append((f, ln, nlines(f)))
            continue
        nf, nln, _ = marks[k + 1]
        if nf == f:
            segs.setdefault(p, []).append((f, ln, nln - 1))
        else:
            segs.setdefault(p, []).append((f, ln, nlines(f)))
            if nln - 1 >= 1:
                segs.setdefault(p, []).append((nf, 1, nln - 1))
    return segs


SEGS = page_segments()


def anchor(page, note=None):
    """取该页最长的一段译文作为锚。"""
    cand = SEGS.get(page) or []
    if not cand:
        raise SystemExit("没有印刷页 %s 的页界" % page)
    f, a, b = max(cand, key=lambda x: x[2] - x[1])
    b2 = min(b, a + 15)
    note = note or "该页译文起于此段"
    return ("08_source_code/SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）"
            "/源码/chunks/%s:L%d-L%d（%s）" % (f, a, b2, note))


def build(rec):
    d = {
        "id": "dg02/%s/%s" % (("deriv" if rec["type"] == "derivation" else "concept"), rec["slug"]),
        "type": rec["type"],
        "track": rec["track"],
        "title": rec["title"],
        "aliases": rec.get("aliases", []),
        "summary": rec["summary"],
        "question": rec["question"],
    }
    if rec["type"] == "concept":
        d["definition"] = rec["definition"]
        d["key_points"] = rec["key_points"]
        if rec.get("formulas"):
            d["formulas"] = rec["formulas"]
        if rec.get("theorems"):
            d["theorems"] = rec["theorems"]
        d["pitfalls"] = rec["pitfalls"]
    else:
        d["goal"] = rec["goal"]
        d["setup"] = rec["setup"]
        d["steps"] = rec["steps"]
        d["result"] = rec["result"]
        d["gaps"] = rec["gaps"]
        if rec.get("formulas"):
            d["formulas"] = rec["formulas"]
    d["related"] = rec.get("related", [])
    d["sources"] = [{
        "book": BOOK,
        "section": rec["section"],
        "pages": [rec["page"]],
        "pdf_pages": [rec["page"]],
        "page_note": PAGE_NOTE,
        "quote": rec["quote"],
        "anchor": anchor(rec["page"], rec.get("anchor_note")),
    }]
    d["rights"] = "rewritten"
    d["status"] = "dev"
    d["provenance_note"] = rec.get(
        "prov", "据底本该页逐句改写；术语按 工程文件/work/术语表.tsv 冻结。")
    return d


def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import data_concepts
    import data_concepts2
    import data_derivs
    recs = data_concepts.CARDS + data_concepts2.CARDS + data_derivs.CARDS
    seen = set()
    n = 0
    for r in recs:
        d = build(r)
        assert d["id"] not in seen, d["id"]
        seen.add(d["id"])
        sub = "concepts" if d["type"] == "concept" else "derivations"
        out = os.path.join(SET, "cards", sub, d["id"].rsplit("/", 1)[-1] + ".json")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write("\n")
        n += 1
    print("wrote %d cards" % n)


if __name__ == "__main__":
    main()
