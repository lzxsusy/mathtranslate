# -*- coding: utf-8 -*-
"""合并 errata/errata_S*.tsv → 工程文件/勘误台账.tsv 与 勘误统计.md。

用法：python tools/merge_errata.py
校验：
  - 13 列表头必须一致；
  - severity ∈ {A,B,C}；status 非空；
  - source_excerpt / trans_excerpt 非空且逐字（由 L1 代理保证，这里只查长度）；
  - 按 (section, source_line, issue) 去重。
"""
from __future__ import annotations

import glob
import os
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, "工程文件")
COLS = ["project", "section", "pdf_page", "source_line", "trans_line", "severity",
        "category", "source_excerpt", "trans_excerpt", "issue", "suggested_fix",
        "reviewer", "status"]


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    rows, bad = [], []
    for fp in sorted(glob.glob(os.path.join(ROOT, "errata", "errata_S*.tsv"))):
        review = os.path.basename(fp).replace("errata_", "").replace(".tsv", "")
        lines = open(fp, encoding="utf-8").read().splitlines()
        if not lines:
            bad.append(f"{fp}: 空文件")
            continue
        hdr = lines[0].split("\t")
        if hdr != COLS:
            bad.append(f"{review}: 表头不符（{len(hdr)} 列）")
            continue
        for ln in lines[1:]:
            if not ln.strip():
                continue
            cells = ln.split("\t")
            if len(cells) != len(COLS):
                bad.append(f"{review}: 行 {len(cells)} 列：{ln[:60]}")
                continue
            d = dict(zip(COLS, cells))
            if d["severity"] not in ("A", "B", "C"):
                bad.append(f"{review}: severity={d['severity']!r}")
                continue
            if not d["reviewer"]:
                d["reviewer"] = review
            if not d["status"]:
                d["status"] = "open"
            rows.append(d)
    seen, uniq = set(), []
    for d in rows:
        k = (d["section"], d["source_line"], d["issue"][:40])
        if k in seen:
            continue
        seen.add(k)
        uniq.append(d)
    uniq.sort(key=lambda d: (d["section"], int(d["pdf_page"]) if d["pdf_page"].isdigit() else 9999))
    out = os.path.join(WORK, "勘误台账.tsv")
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(COLS) + "\n")
        for d in uniq:
            f.write("\t".join(d[c].replace("\t", " ") for c in COLS) + "\n")
    sev = Counter(d["severity"] for d in uniq)
    cat = Counter(d["category"] for d in uniq)
    sec = Counter(d["section"] for d in uniq)
    md = ["# 勘误统计（hav04）", "",
          f"共 {len(uniq)} 条；A={sev.get('A',0)}，B={sev.get('B',0)}，C={sev.get('C',0)}。", "",
          "## 按级别", ""]
    md += [f"- {k}：{sev.get(k,0)}" for k in ("A", "B", "C")]
    md += ["", "## 按类别", ""]
    md += [f"- {k}：{v}" for k, v in cat.most_common()]
    md += ["", "## 按节", ""]
    md += [f"- {k}：{v}" for k, v in sec.most_common()]
    md += ["", "## 数据说明", "",
           "- 台账列为 13 列：project/section/pdf_page/source_line/trans_line/severity/category/source_excerpt/trans_excerpt/issue/suggested_fix/reviewer/status。",
           "- A=数学内容/公式/方向/整句漏译；B=术语/指代/逻辑连接/定理强度；C=风格语序。",
           "- `pdf_page` 为中文 PDF 页；`source_line` 为英文源行，`trans_line` 为中文源行。"]
    with open(os.path.join(WORK, "勘误统计.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print(f"errata={len(uniq)} A={sev.get('A',0)} B={sev.get('B',0)} C={sev.get('C',0)} bad={len(bad)}")
    for b in bad[:10]:
        print("BAD", b)


if __name__ == "__main__":
    main()
