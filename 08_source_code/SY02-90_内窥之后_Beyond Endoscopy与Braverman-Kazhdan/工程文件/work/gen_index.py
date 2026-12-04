#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""为 datasets/be19 生成 index.jsonl 与 taxonomy.md。"""
import json, os, glob

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
DS = os.path.join(ROOT, "datasets", "be19")
ORDER = ["concept", "derivation", "example", "correction"]

cards = []
for p in glob.glob(os.path.join(DS, "cards", "*", "*.json")):
    with open(p, encoding="utf-8") as f:
        cards.append(json.load(f))
cards.sort(key=lambda c: (ORDER.index(c["type"]), c["id"]))

with open(os.path.join(DS, "index.jsonl"), "w", encoding="utf-8") as f:
    for c in cards:
        s = c["sources"][0]
        row = {"id": c["id"], "type": c["type"], "title": c["title"], "track": c.get("track", "main"),
               "summary": c["summary"], "status": c["status"],
               "pages": s["pages"], "pdf_pages": s.get("pdf_pages"), "anchor": s["anchor"]}
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

lines = ["# be19 卡片分类（taxonomy）", "",
         f"共 {len(cards)} 张卡，按类型分组；id 末段即文件名。", ""]
NAMES = {"concept": "概念", "derivation": "推导", "example": "例子", "correction": "校订"}
for t in ORDER:
    sub = [c for c in cards if c["type"] == t]
    lines.append(f"## {NAMES[t]}（{len(sub)}）")
    lines.append("")
    lines.append("| id | 标题 | 原书位置 | 印刷页 |")
    lines.append("|---|---|---|---|")
    for c in sub:
        s = c["sources"][0]
        lines.append(f"| `{c['id']}` | {c['title']} | §{s['section']} | {s['pages'][0]} |")
    lines.append("")
with open(os.path.join(DS, "taxonomy.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print(f"index.jsonl + taxonomy.md: {len(cards)} cards")
