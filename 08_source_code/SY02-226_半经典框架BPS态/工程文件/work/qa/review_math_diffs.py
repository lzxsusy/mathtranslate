#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""逐条列出 mech_check 报出的公式多重集差异，供 Lead 人工复核；不修改译文。"""
from __future__ import annotations
import re
import sys
from collections import Counter
from pathlib import Path

QA = Path(__file__).resolve().parent
WORK = QA.parent
ROOT = WORK.parents[1]
sys.path.insert(0, str(QA))
import mech_check as mc  # noqa: E402  (只读导入；会刷新 mech_report.md)


def short(s: str, n: int = 380) -> str:
    s = s.replace("\n", " ")
    return s if len(s) <= n else s[:n] + " …"


def main() -> None:
    out = []
    for c in mc.PLAN:
        cid = c["id"]
        src_path = WORK / "excerpts" / f"{cid}.tex"
        out_path = ROOT / "源码" / "chunks" / f"{cid}.tex"
        if not out_path.exists():
            continue
        src = mc.strip_comments(src_path.read_text(encoding="utf-8", errors="replace"))
        tgt = mc.strip_comments(out_path.read_text(encoding="utf-8", errors="replace"))
        ds1, in1, _ = mc.extract_math(src)
        ds2, in2, _ = mc.extract_math(tgt)
        ms, es = list((Counter(ds1) - Counter(ds2)).elements()), list((Counter(ds2) - Counter(ds1)).elements())
        mi, ei = list((Counter(in1) - Counter(in2)).elements()), list((Counter(in2) - Counter(in1)).elements())
        if not (ms or es or mi or ei):
            continue
        out.append(f"## {cid}")
        for label, arr in [("display源有译无", ms), ("display译有源无", es), ("inline源有译无", mi), ("inline译有源无", ei)]:
            for x in arr:
                out.append(f"- {label}: `{short(x)}`")
        out.append("")
    (QA / "math_diffs_review.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"diffs listed for {sum(1 for x in out if x.startswith('## '))} chunks -> math_diffs_review.md")


if __name__ == "__main__":
    main()
