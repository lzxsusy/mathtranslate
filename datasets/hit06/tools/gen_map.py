#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 index.jsonl 生成 MAP.md（页→卡对照）。hit06。

用法：
  python datasets/hit06/tools/gen_map.py          # 写 MAP.md
  python datasets/hit06/tools/gen_map.py --check   # 只比对

MAP.md 分两张表：按印刷页（页→卡）与按节（节→卡），都从 index.jsonl 生成，不手改。
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from collections import OrderedDict

SETDIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(SETDIR, "index.jsonl")
MAP = os.path.join(SETDIR, "MAP.md")


def load() -> list[dict]:
    rows = []
    with open(INDEX, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def short(cid: str) -> str:
    return cid.split("/", 1)[1]


def trackkey(s: str):
    parts = s.replace("§", "").replace("–", "-").replace(".", " ").split()
    out = []
    for p in parts:
        out.append(int(p) if p.isdigit() else 0)
    return out


def build(rows: list[dict]) -> str:
    L = []
    L.append("# hit06 页→卡对照（MAP）")
    L.append("")
    L.append("本表由 `python datasets/hit06/tools/gen_map.py` 从 `index.jsonl` 生成，**不要手改**。")
    L.append("印刷页 = 底本页脚号 = PDF 页号（偏移 0），与正文 `\\ysrc{}` 一致。")
    L.append("")
    L.append("## 按印刷页")
    L.append("")
    L.append("| 印刷页 | 卡片 | 类型 | 标题 |")
    L.append("| --- | --- | --- | --- |")
    bypage = OrderedDict()
    for r in rows:
        for p in r["pages"]:
            bypage.setdefault(p, []).append(r)
    for p in sorted(bypage):
        for r in sorted(bypage[p], key=lambda x: (x["type"], x["id"])):
            L.append(f"| {p} | `{short(r['id'])}` | {r['type']} | {r['title']} |")
    L.append("")
    L.append("## 按节")
    L.append("")
    bytrack = OrderedDict()
    for r in rows:
        bytrack.setdefault(r["track"], []).append(r)
    for tr in sorted(bytrack, key=trackkey):
        L.append(f"### {tr}")
        L.append("")
        for r in sorted(bytrack[tr], key=lambda x: (x["type"], x["id"])):
            pages = "、".join(str(p) for p in r["pages"])
            L.append(f"- `{short(r['id'])}`（{r['type']}，页 {pages}）—— {r['title']}")
        L.append("")
    return "\n".join(L).rstrip() + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    text = build(load())
    if a.check:
        cur = open(MAP, encoding="utf-8").read() if os.path.exists(MAP) else ""
        if cur == text:
            print("MAP.md OK")
            return 0
        print("MAP.md 与 index.jsonl 不一致，请重跑 gen_map.py", file=sys.stderr)
        return 1
    with open(MAP, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {MAP}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
