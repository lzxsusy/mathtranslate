#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二轮 Lead 回改：g4 的 G 项与一个明确的跨块术语统一。先全量校验再写。"""
from pathlib import Path

QA = Path(__file__).resolve().parent
ROOT = QA.parents[2]
CH = ROOT / "源码" / "chunks"
EDITS = [
    ("ch25", "G-01 inside the chamber 指基本 Weyl 室内部，不是 BPS 房间", "只要我们位于房间内部", "只要我们位于该基本 Weyl 室内部", 1),
    ("ch27", "G-02 simple W-boson 不坐实为单根对应者", "可取 halo 粒子为一个单根 $W$ 玻色子。", "可取 halo 粒子为一个普通的 $W$ 玻色子。", 1),
    ("ch26", "A 统一既有译名 消失定理", "一个消没定理", "一个消失定理", 1),
]

out = {}
for cid, why, old, new, expected in EDITS:
    t = out.get(cid, (CH / f"{cid}.tex").read_text(encoding="utf-8"))
    n = t.count(old)
    print(cid, n, expected, why)
    if n != expected:
        raise SystemExit("MISMATCH; nothing written")
    out[cid] = t.replace(old, new)
for cid, t in out.items():
    (CH / f"{cid}.tex").write_text(t, encoding="utf-8", newline="")
print("APPLIED", len(out), "files")
