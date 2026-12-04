#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply_related.py —— 给 fw07 卡片补真实交叉链接（对称、无自指、不存在跳过）。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"
PREFIX = "fw07/concept/"

EDGES = [
    ("geometric-langlands-mirror-symmetry", "geometric-endoscopy"),
    ("geometric-langlands-mirror-symmetry", "hitchin-fibration"),
    ("geometric-langlands-mirror-symmetry", "baa-to-d-module"),
    ("geometric-endoscopy", "fractional-brane"),
    ("geometric-endoscopy", "endoscopic-splitting"),
    ("fractional-brane", "gerbe-twisting"),
    ("fractional-brane", "eigenbrane"),
    ("endoscopic-splitting", "fractional-hecke-eigensheaf"),
    ("endoscopic-splitting", "hecke-eigensheaf"),
    ("hitchin-fibration", "spectral-cover"),
    ("spectral-cover", "t-hooft-hecke-duality"),
    ("baa-to-d-module", "hecke-eigensheaf"),
    ("hecke-eigensheaf", "fractional-hecke-eigensheaf"),
    ("fractional-hecke-eigensheaf", "sl2-l-packets"),
    ("classical-endoscopy", "stabilization"),
    ("classical-endoscopy", "ngos-support-theorem"),
    ("ngos-support-theorem", "stabilization"),
    ("sl2-l-packets", "classical-endoscopy"),
    ("t-hooft-hecke-duality", "spectral-cover"),
    ("eigenbrane", "fractional-brane"),
]


def main():
    edges = {}
    for a, b in EDGES:
        if a == b:
            continue
        edges.setdefault(a, set()).add(b)
        edges.setdefault(b, set()).add(a)

    changed = 0
    for p in sorted((CARDS / "concepts").glob("*.json")):
        slug = p.stem
        c = json.loads(p.read_text(encoding="utf-8"))
        rel = [PREFIX + s for s in sorted(edges.get(slug, set()))]
        if c.get("related") != rel:
            c["related"] = rel
            p.write_text(json.dumps(c, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            changed += 1
        print(f"{slug}: {len(rel)}")
    print(f"updated {changed} cards")


if __name__ == "__main__":
    main()
