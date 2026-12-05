#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 / 校验 datasets/dg02/index.jsonl。

用法：
    python datasets/dg02/tools/gen_index.py          # 写 index.jsonl
    python datasets/dg02/tools/gen_index.py --check  # 只校验，不写
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
CARDS = os.path.join(SET_DIR, "cards")
OUT = os.path.join(SET_DIR, "index.jsonl")

TYPE_DIRS = {"concept": "concepts", "derivation": "derivations"}

# 按底本小节顺序显式排序（字典序在 §2.3 < §3.1 处会错位，故不用字符串排序）
TRACK_ORDER = ["§0", "§1", "§2", "§3", "§4", "§5", "§6", "§7", "§8", "§9",
               "§10", "§11", "§12", "§13", "§14", "§15", "§16", "§17", "§18"]


def collect():
    rows = []
    for typ, sub in TYPE_DIRS.items():
        d = os.path.join(CARDS, sub)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith(".json"):
                continue
            with open(os.path.join(d, fn), encoding="utf-8") as f:
                card = json.load(f)
            pages = sorted({p for s in card.get("sources", []) for p in s.get("pages", [])
                            if isinstance(p, int)})
            rows.append({
                "id": card["id"],
                "type": card["type"],
                "track": card["track"],
                "title": card["title"],
                "summary": card.get("summary", ""),
                "pages": pages,
                "aliases": card.get("aliases", []),
            })
    rows.sort(key=lambda r: (TRACK_ORDER.index(r["track"]) if r["track"] in TRACK_ORDER else 99,
                             r["type"], r["id"]))
    return rows


def main():
    rows = collect()
    lines = [json.dumps(r, ensure_ascii=False) for r in rows]
    check = "--check" in sys.argv
    if check:
        old = []
        if os.path.exists(OUT):
            with open(OUT, encoding="utf-8") as f:
                old = [ln.rstrip("\n") for ln in f if ln.strip()]
        if old != lines:
            print("index.jsonl 与卡片不一致：%d 行 vs %d 行" % (len(old), len(lines)))
            sys.exit(1)
        print("index.jsonl OK：%d 张卡" % len(lines))
        return
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print("wrote", OUT, len(lines), "cards")


if __name__ == "__main__":
    main()
