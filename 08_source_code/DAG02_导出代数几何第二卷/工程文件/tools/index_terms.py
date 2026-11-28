# -*- coding: utf-8 -*-
"""从两卷的 Index / Index of Notations 抽条目，输出术语候选清单。

    python tools\\index_terms.py
产出：_index_terms.txt（每行一个索引主词，带出现卷号）
"""
import os
import re
import io
import sys
import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

# (卷, Index 起止页(1-based), 标签)
BLOCKS = [(1, 566, 568, "vol1"), (2, 466, 467, "vol2")]
ENTRY = re.compile(r"^(.*?),\s*(\d+)\s*$")


def main():
    terms = {}
    for vol, a, b, tag in BLOCKS:
        d = pymupdf.open(os.path.join(ROOT, "original", "vol%d.pdf" % vol))
        for pg in range(a - 1, min(b, d.page_count)):
            txt = d[pg].get_text()
            for ln in txt.split("\n"):
                ln = ln.strip()
                if not ln or ln.lower() in ("index", "index of notations"):
                    continue
                m = ENTRY.match(ln)
                head = m.group(1).strip() if m else ln
                if len(head) < 3:
                    continue
                terms.setdefault(head, set()).add(tag)

    rows = sorted(terms)
    out = os.path.join(ROOT, "_index_terms.txt")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write("%s\t%s\n" % (r, ",".join(sorted(terms[r]))))
    print("索引主词 %d 条 → %s" % (len(rows), out))
    print("前 30 条：" + " | ".join(rows[:30]))


if __name__ == "__main__":
    main()
