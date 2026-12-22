#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""由 工程文件/术语表.tsv 生成 源码/chapters/20_glossary.tex。"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
rows = []
for lineno, raw in enumerate((ROOT / "工程文件" / "术语表.tsv").read_text(encoding="utf-8").splitlines(), 1):
    if lineno == 1:
        assert raw.split("\t") == ["english", "chinese", "section", "evidence"]
        continue
    cols = raw.split("\t")
    assert len(cols) == 4, (lineno, len(cols), raw[:80])
    rows.append(cols)

lines = [
    "% 由 tools/build_appendix.py 从 工程文件/术语表.tsv 自动生成，请勿手改。",
    r"\section{术语与译名对照}\label{app:hoso-glossary}",
    "",
    f"下表共 \\textbf{{{len(rows)}}} 条。术语依据均回原书；人名保留拉丁字母，"
    "规范群、超对称与超引力记号照原文。完整字段见工程文件 \\texttt{术语表.tsv}。",
    "",
    r"\begingroup\small",
    r"\setlength{\tabcolsep}{5pt}",
    r"\begin{longtable}{@{}>{\raggedright\arraybackslash}p{5.2cm}>{\raggedright\arraybackslash}p{4.5cm}>{\raggedright\arraybackslash}p{5.9cm}@{}}",
    r"\toprule",
    r"英文 & 中文 & 依据 \\",
    r"\midrule",
    r"\endfirsthead",
    r"\multicolumn{3}{r}{\small\itshape（续表）}\\[-0.2em]",
    r"\toprule",
    r"英文 & 中文 & 依据 \\",
    r"\midrule",
    r"\endhead",
    r"\bottomrule",
    r"\endlastfoot",
]
for en, zh, sec, ev in rows:
    lines.append(f"{en} & {zh} & {ev} \\\\")
lines += [r"\end{longtable}", r"\endgroup", ""]
(ROOT / "源码" / "chapters" / "20_glossary.tex").write_text("\n".join(lines), encoding="utf-8")
print(f"[OK] wrote glossary with {len(rows)} terms")
