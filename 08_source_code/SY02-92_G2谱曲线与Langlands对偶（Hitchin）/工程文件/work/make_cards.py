# -*- coding: utf-8 -*-
"""把 carddata_{a,b,c,d}.py 生成为 datasets/hit06 下的卡片 JSON，并写 index.jsonl。

校验：每条 src.quote 必须逐字出现在对应印刷页正文里；src.l1-l2 必须落在该页的行区间内。
用法：python 工程文件/work/make_cards.py
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HERE))          # 工程根
REPO = os.path.abspath(os.path.join(PROJ, "..", ".."))  # 仓库根
SETDIR = os.path.join(REPO, "datasets", "hit06")
SRC = os.path.join(PROJ, "源码")
CHUNKS = os.path.join(SRC, "chunks")
REL_DIR = "08_source_code/SY02-92_G2谱曲线与Langlands对偶（Hitchin）"

YSRC_RE = re.compile(r"\\ysrc\{(\d+)\}")


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def chunk_order() -> list[str]:
    main = open(os.path.join(SRC, "main.tex"), encoding="utf-8").read()
    return re.findall(r"\\input\{chunks/([^}]+)\}", main)


def book_pages() -> dict[int, str]:
    """底本按页标记切分：page -> 归一化英文正文。"""
    path = os.path.join(PROJ, "工程文件", "work", "底本_full.txt")
    out, cur = {}, None
    for line in open(path, encoding="utf-8"):
        m = re.match(r"={2,}\s*PDF PAGE (\d+)\s*={2,}", line.strip())
        if m:
            cur = int(m.group(1))
            out[cur] = []
            continue
        if cur is not None:
            out[cur].append(line)
    return {k: norm(" ".join(v)) for k, v in out.items()}


def build_pagemap():
    """返回 page -> list[(lineno, text)]，以及 (file, line) -> page。"""
    order = chunk_order()
    lines = {}
    for c in order:
        with open(os.path.join(CHUNKS, c + ".tex"), encoding="utf-8") as f:
            lines[c] = f.read().split("\n")

    seq = []  # (page, chunk, lineno) 每个 \ysrc 的全局顺序
    for c in order:
        for i, t in enumerate(lines[c], start=1):
            m = YSRC_RE.search(t)
            if m:
                seq.append((int(m.group(1)), c, i))

    page_of = {}   # (chunk, lineno) -> page
    cur = None
    prev_page = 0
    for c in order:
        for i in range(1, len(lines[c]) + 1):
            for (p, cc, ll) in seq:
                if cc == c and ll == i:
                    cur = p
                    break
            if cur is None:
                cur = 0
            page_of[(c, i)] = cur

    pages = {}
    for c in order:
        for i, t in enumerate(lines[c], start=1):
            pages.setdefault(page_of[(c, i)], []).append((c, i, t))
    return pages, page_of, prev_page


def page_text(pages, p) -> str:
    return norm(" ".join(t for (_c, _i, t) in pages.get(p, [])))


def load_cards():
    out = []
    for tag in ("a", "b", "c", "d"):
        path = os.path.join(HERE, f"carddata_{tag}.py")
        spec = importlib.util.spec_from_file_location(f"carddata_{tag}", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out.extend(mod.CARDS)
    return out


def main():
    pages, page_of, _ = build_pagemap()
    book = book_pages()
    cards = load_cards()
    errs = []
    ids = set()
    for c in cards:
        cid = f"hit06/{'deriv' if c['type'] == 'derivation' else 'concept'}/{c['slug']}"
        if cid in ids:
            errs.append(f"重复 id {cid}")
        ids.add(cid)
    for c in cards:
        for r in c.get("related", []):
            if r not in ids:
                errs.append(f"{c['slug']}: related 断链 {r}")

    # 写卡
    n_written = 0
    index = []
    for c in cards:
        is_d = c["type"] == "derivation"
        cid = f"hit06/{'deriv' if is_d else 'concept'}/{c['slug']}"
        s = c["src"]
        p = s["page"]
        chunk = s["chunk"][:-4] if s["chunk"].endswith(".tex") else s["chunk"]
        txt = book.get(p, "")
        q = norm(s["quote"])
        if q not in txt:
            errs.append(f"{c['slug']}: 引文不是第 {p} 页逐字文本：{q[:60]}…")
        for ln in (s["l1"], s["l2"]):
            if page_of.get((chunk, ln)) != p:
                errs.append(
                    f"{c['slug']}: anchor 行 {chunk}:L{ln} 落在第 "
                    f"{page_of.get((chunk, ln))} 页而非第 {p} 页"
                )
        anchor = f"{REL_DIR}/源码/chunks/{chunk}.tex:L{s['l1']}-L{s['l2']}"
        d = {
            "id": cid,
            "type": c["type"],
            "track": c["track"],
            "title": c["title"],
            "aliases": c.get("aliases", []),
            "summary": c["summary"],
            "question": c["question"],
        }
        if is_d:
            d["goal"] = c["goal"]
            d["setup"] = c["setup"]
            d["steps"] = c["steps"]
            d["result"] = c["result"]
            d["gaps"] = c["gaps"]
        else:
            d["definition"] = c["definition"]
            d["key_points"] = c["key_points"]
            d["pitfalls"] = c.get("pitfalls", [])
        if c.get("formulas"):
            d["formulas"] = c["formulas"]
        d["sources"] = [
            {
                "section": c["track"],
                "pages": [p],
                "quote": s["quote"],
                "anchor": anchor,
                "page_note": f"页脚印刷页 {p}（= PDF 第 {p} 页，偏移 0）",
                "quote_note": s.get("note", ""),
            }
        ]
        d["related"] = c.get("related", [])
        d["rights"] = "rewritten"
        d["status"] = "dev"
        d["provenance_note"] = (
            "底本 arXiv:math/0611524v1（Hitchin, Langlands duality and G2 spectral curves, "
            "33 pp.）。原文为英文，本卡中文表述为重写，公式与定理编号沿用原文；"
            "引文为底本逐字英文，页码为底本页脚号。"
        )
        sub = "derivations" if is_d else "concepts"
        outdir = os.path.join(SETDIR, "cards", sub)
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, c["slug"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        n_written += 1
        index.append(
            {
                "id": cid,
                "type": c["type"],
                "track": c["track"],
                "title": c["title"],
                "summary": c["summary"],
                "pages": [p],
                "aliases": c.get("aliases", []),
            }
        )

    index.sort(key=lambda r: (r["track"], r["type"], r["id"]))
    with open(os.path.join(SETDIR, "index.jsonl"), "w", encoding="utf-8") as f:
        for r in index:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    n_c = sum(1 for c in cards if c["type"] == "concept")
    n_d = len(cards) - n_c
    print(f"written {n_written} cards (concept {n_c}, derivation {n_d}); index {len(index)} lines")
    if errs:
        print("\nERRORS:")
        for e in errs:
            print(" -", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
