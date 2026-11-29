#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_index.py —— 扫描 gaiotto16/cards/ 生成 index.jsonl。"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"


def track_key(track: str):
    m = re.search(r"(\d+)", track or "")
    return (int(m.group(1)) if m else 99, track or "")


def main():
    rows = []
    for kind in ("concepts", "examples", "derivations"):
        for p in sorted((CARDS / kind).glob("*.json")):
            c = json.loads(p.read_text(encoding="utf-8"))
            pages = []
            for s in c.get("sources", []):
                pages.extend(s.get("pages", []))
            rows.append({
                "id": c["id"],
                "type": c["type"],
                "track": c.get("track", ""),
                "title": c["title"],
                "summary": c["summary"],
                "question": c.get("question", ""),
                "pages": [min(pages), max(pages)] if pages else [],
                "n_key_points": len(c.get("key_points", [])),
                "n_theorems": len(c.get("theorems", [])),
                "status": c.get("status", "draft"),
                "path": f"cards/{kind}/{p.name}",
            })
    rows.sort(key=lambda r: (track_key(r["track"]), r["type"], r["id"]))
    out = ROOT / "index.jsonl"
    with out.open("w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"wrote {out} ({len(rows)} cards)")


if __name__ == "__main__":
    main()
