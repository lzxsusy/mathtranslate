# -*- coding: utf-8 -*-
"""生成 index.jsonl（按 id 排序）。用法: python tools/build_index.py"""
import json, os, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = []
for f in sorted(glob.glob(os.path.join(ROOT, "cards", "**", "*.json"), recursive=True)):
    c = json.load(open(f, encoding="utf-8"))
    rows.append({"id": c["id"], "type": c["type"], "track": c["track"],
                 "title": c["title"], "summary": c["summary"],
                 "path": os.path.relpath(f, ROOT).replace("\\", "/")})
rows.sort(key=lambda r: r["id"])
with open(os.path.join(ROOT, "index.jsonl"), "w", encoding="utf-8") as fh:
    for r in rows:
        fh.write(json.dumps(r, ensure_ascii=False) + "\n")
print(f"{len(rows)} cards -> index.jsonl")
