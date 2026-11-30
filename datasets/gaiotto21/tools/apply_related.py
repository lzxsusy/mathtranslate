#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply_related.py —— 给 gaiotto21 卡片补真实交叉链接（对称、无自指）。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"
PREFIX = "gaiotto21/concept/"

EDGES = [
    ("s-duality-n4", "half-bps-boundary-condition"),
    ("s-duality-n4", "twisted-compactification"),
    ("s-duality-n4", "baa-brane"),
    ("s-duality-n4", "bbb-brane"),
    ("half-bps-boundary-condition", "neumann-boundary-condition"),
    ("half-bps-boundary-condition", "dirichlet-boundary-condition"),
    ("twisted-compactification", "baa-brane"),
    ("twisted-compactification", "bbb-brane"),
    ("hitchin-equations", "hitchin-moduli-space"),
    ("hitchin-moduli-space", "complex-lagrangian"),
    ("complex-lagrangian", "baa-brane"),
    ("complex-lagrangian", "canonical-coisotropic-brane"),
    ("hyperholomorphic-bundle", "bbb-brane"),
    ("canonical-coisotropic-brane", "baa-brane"),
    ("baa-brane", "bbb-brane"),
    ("wilson-line", "thooft-line"),
    ("wilson-line", "s-duality-wilson-thooft"),
    ("wilson-line", "neumann-boundary-condition"),
    ("thooft-line", "s-duality-wilson-thooft"),
    ("thooft-line", "hecke-eigensheaf"),
    ("neumann-boundary-condition", "dirichlet-boundary-condition"),
    ("nahm-pole", "neumann-boundary-condition"),
    ("interface-domain-wall", "tri-fundamental-interface"),
    ("tri-fundamental-interface", "su2-cubed-interface"),
    ("u1-particle-vortex", "su2-cubed-interface"),
    ("geometric-langlands-correspondence", "hecke-eigensheaf"),
    ("geometric-langlands-correspondence", "eigenbrane"),
    ("geometric-langlands-correspondence", "bbb-brane-category"),
    ("hecke-eigensheaf", "eigenbrane"),
    ("eigenbrane", "bbb-brane"),
    ("spectral-curve", "oper"),
    ("oper", "geometric-langlands-correspondence"),
    ("b-model-brane", "bbb-brane-category"),
    ("berry-connection", "supersymmetric-quantum-mechanics"),
    ("gauge-group-reduction", "u1-particle-vortex"),
    ("u1-particle-vortex", "gauge-group-reduction"),
]


def main():
    files = {}
    for p in sorted((CARDS / "concepts").glob("*.json")):
        c = json.loads(p.read_text(encoding="utf-8"))
        files[c["id"]] = (p, c)
    ids = {cid: cid.replace(PREFIX, "") for cid in files}
    by_slug = {v: k for k, v in ids.items()}

    graph = {cid: [] for cid in files}
    for a, b in EDGES:
        ia, ib = by_slug.get(a), by_slug.get(b)
        if not ia or not ib:
            continue
        if ib not in graph[ia]:
            graph[ia].append(ib)
        if ia not in graph[ib]:
            graph[ib].append(ia)

    changed = 0
    for cid, (p, c) in files.items():
        rel = graph[cid]
        if rel and c.get("related") != rel:
            c["related"] = rel
            p.write_text(json.dumps(c, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            changed += 1
    print(f"cards={len(files)} changed={changed}")
    empty = [ids[cid] for cid, rel in graph.items() if not rel]
    if empty:
        print("NO_RELATED:", ", ".join(sorted(empty)))


if __name__ == "__main__":
    main()
