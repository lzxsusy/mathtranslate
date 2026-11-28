# -*- coding: utf-8 -*-
"""汇总 reports/errata-*.tsv 为 reports/errata-vol1.tsv。

用法： python tools/merge_errata.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / "reports"
HEADER = "vol\tsection\tpdf_page\tline_hint\ttype\toriginal\tproblem\tsuggestion"
OUT = REPORTS / "errata-vol1.tsv"


def main():
    rows = []
    seen = set()
    for f in sorted(REPORTS.glob("errata-*.tsv")):
        if f.name == OUT.name:
            continue
        for raw in f.read_text(encoding="utf-8").splitlines():
            raw = raw.strip()
            if not raw or raw.startswith("vol\t") or raw.startswith("#"):
                continue
            key = raw
            if key in seen:
                continue
            seen.add(key)
            rows.append(raw)
    OUT.write_text(HEADER + "\n" + "\n".join(rows) + ("\n" if rows else ""), encoding="utf-8")
    print(f"汇总 {len(rows)} 条 errata → {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
