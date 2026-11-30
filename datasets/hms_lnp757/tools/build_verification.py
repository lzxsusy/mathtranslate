# -*- coding: utf-8 -*-
"""从卡片生成 verification.jsonl。用法: python tools/build_verification.py"""
import json, os, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = []
for f in sorted(glob.glob(os.path.join(ROOT, "cards", "**", "*.json"), recursive=True)):
    c = json.load(open(f, encoding="utf-8"))
    v = c.get("verification", {})
    rows.append({"id": c["id"], "status": v.get("status", "source-only"),
                 "checked_on": v.get("checked_on", ""),
                 "note": "逐条对齐 LNP 757 对应页；未做 nLab / Stacks / 原论文外部核验。",
                 "checks": v.get("checks", [])})
rows.sort(key=lambda r: r["id"])
with open(os.path.join(ROOT, "verification.jsonl"), "w", encoding="utf-8") as fh:
    for r in rows:
        fh.write(json.dumps(r, ensure_ascii=False) + "\n")
print(f"{len(rows)} rows -> verification.jsonl")
