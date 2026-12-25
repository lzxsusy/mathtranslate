#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Scan cards/C*.md YAML front matter and rebuild index.json + 索引.csv.

Usage: python build_index.py
Dependencies: PyYAML (yaml). No network, no source edits.
"""
from __future__ import annotations
import csv
import json
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
CARD_DIR = HERE / "cards"
PAGE_RE = re.compile(r"(?<![A-Za-z])pp?\.\s*(\d+)(?:\s*[–\-]\s*(\d+))?")
REQUIRED = ("id", "title", "type", "sources", "related", "status")
HEADINGS = ("## 一句话", "## 精确内容", "## 为何重要", "## 前置", "## 常见混淆", "## 讨论题")
ALLOWED_TYPES = {"概念", "结果", "论证桥", "易错点", "猜想"}


def parse_card(path: Path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        raise ValueError(f"{path.name}: missing YAML front matter")
    meta = yaml.safe_load(m.group(1))
    for k in REQUIRED:
        if k not in meta:
            raise ValueError(f"{path.name}: missing front matter field {k}")
    if meta["type"] not in ALLOWED_TYPES:
        raise ValueError(f"{path.name}: unknown type {meta['type']!r}")
    if meta["id"] != path.name.split("-", 1)[0]:
        raise ValueError(f"{path.name}: id/filename mismatch")
    for h in HEADINGS:
        if h not in text:
            raise ValueError(f"{path.name}: missing section {h}")
    pages = set()
    for s in meta["sources"]:
        for a, b in PAGE_RE.findall(str(s)):
            lo = int(a)
            hi = int(b) if b else lo
            if hi < lo:
                raise ValueError(f"{path.name}: reversed page range {a}-{b}")
            pages.update(range(lo, hi + 1))
    if not pages:
        raise ValueError(f"{path.name}: no PDF pages found in sources")
    return meta, text, sorted(pages)


def main():
    cards = sorted(CARD_DIR.glob("C*.md"))
    entries = []
    ids = set()
    for path in cards:
        meta, text, pages = parse_card(path)
        cid = meta["id"]
        if cid in ids:
            raise ValueError(f"duplicate id {cid}")
        ids.add(cid)
        entries.append({
            "id": cid,
            "title": meta["title"],
            "type": meta["type"],
            "pages": pages,
            "related": list(meta["related"]),
            "status": meta["status"],
            "path": "cards/" + path.name,
            "sources": list(meta["sources"]),
        })
    # Validate cross references and self-references.
    for e in entries:
        for r in e["related"]:
            if r not in ids:
                raise ValueError(f"{e['id']}: unknown related card {r}")
            if r == e["id"]:
                raise ValueError(f"{e['id']}: self-reference in related")
    (HERE / "index.json").write_text(
        json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    # utf-8-sig makes Excel open Chinese headers correctly; content remains UTF-8.
    with (HERE / "索引.csv").open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.writer(h)
        w.writerow(["id", "title", "type", "pages", "related", "status", "path"])
        for e in entries:
            w.writerow([
                e["id"], e["title"], e["type"],
                ";".join(map(str, e["pages"])),
                ";".join(e["related"]), e["status"], e["path"],
            ])
    from collections import Counter
    counts = Counter(e["type"] for e in entries)
    print(f"OK {len(entries)} cards -> {HERE / 'index.json'}, 索引.csv")
    print("types:", dict(counts))
    print("pages:", sum(len(e["pages"]) for e in entries), "card-page incidences")
    return 0


if __name__ == "__main__":
    sys.exit(main())
