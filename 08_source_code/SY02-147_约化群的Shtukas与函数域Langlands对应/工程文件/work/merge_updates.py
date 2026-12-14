#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""merge_updates.py — 合并九块的分块表（defs/di）到主表

把 `工程文件/work/updates/chNN.defs.tsv` 并入 `definitions.tsv`（按 term 去重），
把 `工程文件/work/updates/chNN.di.tsv` 并入 `疑点清单.tsv`（id 重排为 Q01…，保留原 id 到「依据」列前的 note）。

用法（工程根）：python 工程文件/work/merge_updates.py
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DEF = os.path.join(HERE, "definitions.tsv")
DEFBASE = os.path.join(HERE, "definitions.G0.tsv")
DI = os.path.join(HERE, "疑点清单.tsv")
DIBASE = os.path.join(HERE, "疑点清单.G0.tsv")


def read(p):
    if not os.path.exists(p):
        return []
    rows = [l.rstrip("\n").split("\t") for l in open(p, encoding="utf-8") if l.strip()]
    return rows


def main():
    # definitions
    base = read(DEFBASE)
    seen = {r[0].strip().lower() for r in base[1:]}
    added = 0
    for p in sorted(glob.glob(os.path.join(HERE, "updates", "ch*.defs.tsv"))):
        for r in read(p)[1:]:
            if not r or not r[0].strip():
                continue
            key = r[0].strip().lower()
            if key in seen:
                continue
            seen.add(key)
            base.append(r + [""] * (5 - len(r)))
            added += 1
    with open(DEF, "w", encoding="utf-8", newline="\n") as f:
        for r in base:
            f.write("\t".join(r[:5]) + "\n")
    print(f"definitions.tsv: +{added} → {len(base)-1} 条")

    # doubts
    dbase = read(DIBASE)
    allexist = dbase[1:]
    added = 0
    for p in sorted(glob.glob(os.path.join(HERE, "updates", "ch*.di.tsv"))):
        for r in read(p)[1:]:
            if not r or not r[0].strip():
                continue
            allexist.append(r + [""] * (11 - len(r)))
            added += 1
    import re as _re
    _seen = set(); _keep = []
    for r in allexist:
        k = _re.sub(r"\s+", "", (r[2] if len(r) > 2 else "")[:50])
        if k and k in _seen:
            continue
        if k:
            _seen.add(k)
        _keep.append(r)
    allexist = _keep
    with open(DI, "w", encoding="utf-8", newline="\n") as f:
        f.write("id\tloc\t原文\t类型\t猜测\t归因\t查证\t结论\t下一步\t依据\t状态\n")
        for i, r in enumerate(allexist, 1):
            r = r[:11]
            r[0] = f"Q{i:02d}"
            f.write("\t".join(r) + "\n")
    print(f"疑点清单.tsv: +{added} → {len(allexist)} 条（重排 Q01–Q{len(allexist):02d}）")


if __name__ == "__main__":
    main()
