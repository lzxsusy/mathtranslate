#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply_related.py —— 给 ngo08 卡片补真实交叉链接（对称、无自指、不存在跳过）。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"
PREFIX = "ngo08/concept/"

EDGES = [
    # A 批：基本引理/内窥基础
    ("langlands-shelstad-conjecture", "nonstandard-fundamental-lemma"),
    ("langlands-shelstad-conjecture", "kappa-orbital-integral"),
    ("stable-conjugacy", "kappa-orbital-integral"),
    ("stable-conjugacy", "regular-semisimple"),
    ("endoscopic-data", "endoscopic-group"),
    ("endoscopic-data", "transfer-factor"),
    ("endoscopic-group", "transfer-factor"),
    ("transfer-factor", "discriminant"),
    ("kostant-section", "chevalley-morphism"),
    ("kostant-section", "regular-centralizer"),
    # B 批：几何对象
    ("affine-grassmannian", "affine-springer-fiber"),
    ("affine-springer-fiber", "regular-centralizer"),
    ("affine-springer-fiber", "geometric-stabilization"),
    ("hitchin-fibration", "cameral-cover"),
    ("hitchin-fibration", "neron-model"),
    ("cameral-cover", "delta-invariant"),
    ("neron-model", "delta-invariant"),
    ("product-formula", "point-counting"),
    ("support-theorem", "geometric-stabilization"),
    ("geometric-stabilization", "anisotropic-open"),
    # C 批：计数与收口
    ("point-counting", "kappa-weighted-count"),
    ("kappa-weighted-count", "stable-orbital-integral"),
    ("stable-orbital-integral", "anisotropic-open"),
    ("anisotropic-open", "anisotropic-counting"),
    ("anisotropic-open", "component-group"),
    ("anisotropic-counting", "sl2-counting"),
    ("sl2-counting", "point-counting"),
    ("pairing-group", "waldspurger-conjecture"),
    ("waldspurger-conjecture", "endoscopic-group"),
    ("component-group", "affine-springer-fiber"),
    ("regular-semisimple", "stable-conjugacy"),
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
