# -*- coding: utf-8 -*-
"""重建 datasets/hav04/index.jsonl（按 track / type / id 排序）。"""
from __future__ import annotations

import glob
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.path.join(ROOT, "cards")

TRACK_NAME = {"1": "1 · 迹公式导论", "2": "2 · 志村簇导论", "8": "8 · 基本引理的陈述", "A": "A · 跨篇基础"}


def main():
    files = sorted(glob.glob(os.path.join(CARDS, "*", "*.json")))
    cards = []
    for p in files:
        with open(p, encoding="utf-8") as f:
            c = json.load(f); c["track"] = str(c.get("track")); cards.append(c)
    cards.sort(key=lambda c: (str(c.get("track", "Z")), str(c.get("type", "")), c.get("id", "")))
    with open(os.path.join(ROOT, "index.jsonl"), "w", encoding="utf-8", newline="\n") as f:
        for c in cards:
            src = (c.get("sources") or [{}])[0]
            f.write(json.dumps({
                "id": c.get("id"), "type": c.get("type"), "title": c.get("title"),
                "track": c.get("track"), "summary": c.get("summary"),
                "status": c.get("status"), "pages": src.get("pages"),
                "pdf_pages": src.get("pdf_pages"), "anchor": src.get("anchor"),
            }, ensure_ascii=False) + "\n")
    from collections import Counter
    cnt = Counter((c.get("track"), c.get("type")) for c in cards)
    print(f"index.jsonl: {len(cards)} cards")
    for k in sorted(cnt, key=str):
        print(f"  track {k[0]:>2} {k[1]:<10} {cnt[k]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
