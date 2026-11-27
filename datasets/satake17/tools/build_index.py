#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_index.py —— 扫描 cards/ 生成 index.jsonl（satake17 资料卡）。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"
TRACK_NAMES = {"O": "总览与主定理", "A": "经典 Satake 与 Bruhat–Tits 树", "B": "仿射 Grassmann 簇", "C": "反常层、导出范畴与分解定理", "D": "Tannakian 重构", "E": "卷积与对称幺半", "F": "证明与 Mirković–Vilonen", "G": "物理、Hecke 算子与导出 Satake"}
ORDER = {"O": 0, "A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6, "G": 7}


def main():
    rows = []
    for kind in ("concepts", "derivations", "corrections"):
        for p in sorted((CARDS / kind).glob("*.json")):
            c = json.loads(p.read_text(encoding="utf-8"))
            pages = []
            for s in c.get("sources", []):
                pages.extend(s.get("pages", []))
            rows.append({
                "id": c["id"],
                "type": c["type"],
                "title": c["title"],
                "track": c["track"],
                "track_name": TRACK_NAMES.get(c["track"], ""),
                "summary": c["summary"],
                "question": c.get("question", ""),
                "related": c.get("related", []),
                "pages": [min(pages), max(pages)] if pages else [],
                "n_steps": len(c.get("steps", [])),
                "status": c.get("status", "draft"),
                "path": f"cards/{kind}/{p.name}",
            })
    rows.sort(key=lambda r: (ORDER.get(r["track"], 9), r["type"], r["id"]))
    out = ROOT / "index.jsonl"
    with out.open("w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    n_c = sum(1 for r in rows if r["type"] == "concept")
    n_d = len(rows) - n_c
    print(f"wrote {out} ({len(rows)} cards: concept={n_c} derivation={n_d})")


if __name__ == "__main__":
    main()
