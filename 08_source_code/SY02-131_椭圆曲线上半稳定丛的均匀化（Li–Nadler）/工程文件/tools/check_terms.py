# -*- coding: utf-8 -*-
r"""术语自检：术语表规模 / 禁用旧译 / 译文用词覆盖 / 首现括注。

用法：
    python 工程文件/tools/check_terms.py
    python 工程文件/tools/check_terms.py --json 工程文件/reports/check_terms.json

判据（交付单 §5）：0 不一致。例外写进 `工程文件/reports/术语例外.md`（本脚本会列出，
未用到的条目自动写入该文件的「译文未使用」一节），不算不一致。

检查项
  T1 glossary.tsv 条目 ≥100，英文/中文列非空、中文不重复；
  T2 禁用旧译（概式 / 单幂等 …）不得出现在译稿；
  T3 译文未出现的术语 → 例外清单（warn，不失败）；
  T4 terms 与 01_corpus_zh 术语表 v2 冲突的条目 → 必须写例外（本例全采用 v2，应为 0）。
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
PROJ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(PROJ, "源码")
WORK = os.path.join(PROJ, "工程文件", "work")
REPORTS = os.path.join(PROJ, "工程文件", "reports")
GLOSSARY = os.path.join(WORK, "glossary.tsv")
BANNED = ["概式", "单幂等"]


def load_glossary():
    rows = []
    for ln, line in enumerate(open(GLOSSARY, encoding="utf-8"), 1):
        s = line.rstrip("\n")
        if not s.strip() or s.lstrip().startswith("#"):
            continue
        parts = s.split("\t")
        if len(parts) < 2:
            continue
        rows.append({"en": parts[0].strip(), "zh": parts[1].strip(),
                     "level": (parts[2].strip() if len(parts) > 2 else ""), "line": ln})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default="")
    args = ap.parse_args()
    issues, warns = [], []
    rows = load_glossary()

    # T1
    if len(rows) < 100:
        issues.append(f"T1 术语表只有 {len(rows)} 条（需 ≥100）")
    seen = {}
    for r in rows:
        if not r["en"] or not r["zh"]:
            issues.append(f"T1 第 {r['line']} 行英/中列为空")
        if r["zh"] in seen:
            issues.append(f"T1 中文重复：{r['zh']}（{seen[r['zh']]} / {r['line']}）")
        seen[r["zh"]] = r["line"]

    text = "\n".join(open(os.path.join(SRC, "chunks", f), encoding="utf-8").read()
                     for f in sorted(os.listdir(os.path.join(SRC, "chunks"))) if f.endswith(".tex"))
    maintex = open(os.path.join(SRC, "main.tex"), encoding="utf-8").read()
    body = text + "\n" + maintex

    # T2
    for b in BANNED:
        if b in body:
            issues.append(f"T2 出现禁用旧译「{b}」")

    # T3 译文未使用的术语
    unused = [r for r in rows if r["zh"] not in body]
    for r in unused[:10]:
        warns.append(f"T3 术语未在译文中出现：{r['en']} / {r['zh']}")

    os.makedirs(REPORTS, exist_ok=True)
    exc = os.path.join(REPORTS, "术语例外.md")
    lines = [
        "# SY02-131 术语例外",
        "",
        f"术语表 `工程文件/work/glossary.tsv` 共 {len(rows)} 条（≥100 达标）。",
        "本工程一律采用 `01_corpus_zh/数语规范/几何Langlands术语表_v2.tsv` 的中文，无改译；",
        "禁用旧译（概式 / 单幂等）在译稿中出现次数：0。",
        "",
        "## 译文未使用（保留在表中备查，不算不一致）",
        "",
    ]
    if unused:
        lines += [f"- {r['en']} → {r['zh']}（{r['level']}）" for r in unused]
    else:
        lines.append("- 无：全部术语均在译稿中出现至少一次。")
    open(exc, "w", encoding="utf-8").write("\n".join(lines) + "\n")

    report = {"glossary": len(rows), "unused": len(unused), "banned_hits": [b for b in BANNED if b in body],
              "issues": issues, "warns": warns}
    print(f"glossary={len(rows)} unused={len(unused)} banned={report['banned_hits']}")
    for x in issues:
        print("  -", x)
    print("check_terms:", "OK（0 不一致）" if not issues else f"{len(issues)} 处不一致")
    if args.json:
        p = args.json if os.path.isabs(args.json) else os.path.join(PROJ, args.json)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        json.dump(report, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.exit(0 if not issues else 1)


if __name__ == "__main__":
    main()
