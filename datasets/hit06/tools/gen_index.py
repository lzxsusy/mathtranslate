#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 cards/ 重新生成 index.jsonl（hit06）。

用法：
  python datasets/hit06/tools/gen_index.py           # 写 index.jsonl
  python datasets/hit06/tools/gen_index.py --check    # 只比对，不一致退出码 1

排序口径：(track, type, id)。每行只放检索骨架字段，完整内容在 cards/ 下的 json 里。
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys

SETDIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.path.join(SETDIR, "cards")
INDEX = os.path.join(SETDIR, "index.jsonl")


def rows() -> list[dict]:
    out = []
    for p in sorted(glob.glob(os.path.join(CARDS, "**", "*.json"), recursive=True)):
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        pages = sorted({pg for s in d.get("sources", []) for pg in s.get("pages", [])})
        out.append(
            {
                "id": d["id"],
                "type": d["type"],
                "track": d.get("track", ""),
                "title": d["title"],
                "summary": d["summary"],
                "pages": pages,
                "aliases": d.get("aliases", []),
            }
        )
    out.sort(key=lambda r: (r["track"], r["type"], r["id"]))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    text = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows())
    if a.check:
        cur = open(INDEX, encoding="utf-8").read() if os.path.exists(INDEX) else ""
        if cur == text:
            print(f"index.jsonl OK ({len(rows())} lines)")
            return 0
        print("index.jsonl 与 cards/ 不一致，请重跑 gen_index.py", file=sys.stderr)
        return 1
    with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {INDEX} ({len(rows())} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
