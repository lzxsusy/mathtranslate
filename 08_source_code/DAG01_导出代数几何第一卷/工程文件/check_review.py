# -*- coding: utf-8 -*-
"""校验校对组产出的 review-*.tsv 结构。"""
from __future__ import annotations

import csv
import glob
import sys
from collections import Counter
from pathlib import Path

HEADER = [
    "chapter", "file", "line", "pdf_page", "severity", "type",
    "original_en", "current_zh", "problem", "suggested_fix", "evidence",
]
ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    files = sorted(glob.glob(str(ROOT / "reports" / "review-*.tsv")))
    total = 0
    bad = 0
    for f in files:
        rows = list(csv.reader(open(f, encoding="utf-8-sig"), delimiter="\t"))
        if not rows:
            print(f"EMPTY {f}")
            bad += 1
            continue
        if rows[0] != HEADER:
            print(f"BAD HEADER {f}: {rows[0][:4]}...")
            bad += 1
        sev = Counter()
        for i, r in enumerate(rows[1:], 2):
            if len(r) != len(HEADER):
                print(f"BAD COLS {Path(f).name}:{i} = {len(r)}")
                bad += 1
                continue
            if r[4] not in {"A", "B", "C"}:
                print(f"BAD SEV {Path(f).name}:{i} = {r[4]}")
                bad += 1
            sev[r[4]] += 1
        n = len(rows) - 1
        total += n
        print(f"{Path(f).name}: {n} rows  A={sev['A']} B={sev['B']} C={sev['C']}")
    print(f"files={len(files)} rows={total} bad={bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
