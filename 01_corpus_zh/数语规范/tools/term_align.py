# -*- coding: utf-8 -*-
"""术语对齐检查器（全库通用）。

用法：
    python term_align.py <工程目录> [--glossary 工程文件/work/glossary.tsv] [--out 报告.tsv]

规则（见 01_corpus_zh/数语规范/术语对齐声明.md v2.0）：
1. 项目 glossary 的每条英文，若在 v2 总表（几何Langlands术语表_v2.tsv）有条目，
   则中文必须与该条目一致；不一致即「冲突」。
2. 香蕉空间 v2 对照表用于补充依据，不作为硬约束。
3. 结构性词（注/定理/证明/小节等）不参与对齐。
4. 退出码：0=无冲突；1=有冲突（供 CI / pre-commit 使用）。
"""
import argparse
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NORM = os.path.dirname(HERE)  # 数语规范/
V2 = os.path.join(NORM, "几何Langlands术语表_v2.tsv")
BANANA = os.path.join(NORM, "术语对照_香蕉空间_v2.tsv")

STRUCTURAL = {
    "remark", "theorem", "proposition", "lemma", "corollary", "definition",
    "proof", "example", "notation", "conjecture", "claim", "section",
}


def norm(s):
    s = (s or "").strip().lower()
    s = re.sub(r"\s+", " ", s)
    return s.replace("–", "-").replace("—", "-")


def load_tsv(path, key="英文", val="中文"):
    out = {}
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            k = norm(row.get(key))
            v = (row.get(val) or "").strip()
            if k and v:
                out.setdefault(k, []).append((v, row))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--glossary", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    proj = os.path.abspath(args.project)
    gloss = args.glossary or os.path.join(proj, "工程文件", "work", "glossary.tsv")
    if not os.path.exists(gloss):
        sys.exit(f"找不到 glossary：{gloss}")

    v2 = load_tsv(V2)
    banana = load_tsv(BANANA, val="新定译名")

    rows = []
    with open(gloss, encoding="utf-8", newline="") as f:
        for row in csv.reader(f, delimiter="\t"):
            if row and not row[0].startswith("#"):
                rows.append(row)

    conflicts = []
    for row in rows:
        en = row[0].strip()
        zh = row[1].strip() if len(row) > 1 else ""
        k = norm(en)
        if not zh or k in STRUCTURAL:
            continue
        if k not in v2:
            continue
        allowed = {v for v, _ in v2[k]}
        if zh not in allowed:
            conflicts.append((en, zh, " / ".join(sorted(allowed)), "v2 总表"))

    out = args.out or os.path.join(proj, "工程文件", "reports", "term_alignment.tsv")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["英文", "项目用词", "应改为", "依据"])
        w.writerows(conflicts)

    print(f"检查 {len(rows)} 条；v2 冲突 {len(conflicts)} 条 -> {out}")
    for c in conflicts:
        print("  冲突:", c[0], "|", c[1], "->", c[2])
    sys.exit(1 if conflicts else 0)


if __name__ == "__main__":
    main()
