#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_verification.py —— 从卡片 JSON 汇总 verification.jsonl。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"
OUT = ROOT / "verification.jsonl"


def main():
    rows = []
    for p in sorted(CARDS.glob("*/*.json")):
        c = json.loads(p.read_text(encoding="utf-8"))
        v = c.get("verification") or {}
        rows.append({
            "id": c["id"],
            "status": v.get("status", "source-only"),
            "checked_on": v.get("checked_on", ""),
            "checks": v.get("checks", []),
            "note": v.get("note", ""),
        })
    with OUT.open("w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"wrote {OUT} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
