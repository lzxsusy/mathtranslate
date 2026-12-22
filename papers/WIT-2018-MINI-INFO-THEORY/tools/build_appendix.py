#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""由 工程文件/术语表.tsv 生成 源码/chapters/20_appA.tex。

单一真值：术语表.tsv。不要在生成的 .tex 里单独手改词条。
用法：python -X utf8 tools/build_appendix.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "工程文件" / "术语表.tsv"
OUT = ROOT / "源码" / "chapters" / "20_appA.tex"


def main() -> None:
    rows = []
    with SRC.open(encoding="utf-8", newline="") as f:
        header = f.readline().rstrip("\n").split("\t")
        assert header == ["english", "chinese", "section", "evidence", "note"], header
        for lineno, raw in enumerate(f, 2):
            if not raw.strip():
                continue
            parts = raw.rstrip("\n").split("\t")
            if len(parts) != 5:
                raise SystemExit(f"{SRC.name}:{lineno}: expected 5 columns, got {len(parts)}")
            rows.append(parts)
    assert len(rows) >= 50
    lines = [
        "% 本文件由 tools/build_appendix.py 从 工程文件/术语表.tsv 自动生成，请勿手改。",
        r"\section{术语与译名对照}\label{app:glossary}",
        "",
        f"下表共 \\textbf{{{len(rows)}}} 条，由工程文件 \\texttt{{术语表.tsv}} 自动生成。"
        "英文人名一般保留拉丁字母写法（如 Shannon、von Neumann、Holevo、Kraus、"
        "Schur、Weyl、Young、Borel、Weil、Bott、Riemann、Roch），首次出现处括注通行"
        "中译名；“依据”栏的 A 表示可直接回溯到原书定义、式号或通行中文学术惯例，"
        "具体页码与说明见该 TSV 文件。",
        "",
        r"\begingroup",
        r"\small",
        r"\setlength{\tabcolsep}{5pt}",
        r"\begin{longtable}{@{}>{\raggedright\arraybackslash}p{4.65cm}"
        r">{\raggedright\arraybackslash}p{4.15cm}"
        r">{\raggedright\arraybackslash}p{6.15cm}@{}}",
        r"\toprule",
        r"英文 & 中文 & 依据与说明 \\",
        r"\midrule",
        r"\endfirsthead",
        r"\multicolumn{3}{r}{\small\itshape（续表）}\\[-0.2em]",
        r"\toprule",
        r"英文 & 中文 & 依据与说明 \\",
        r"\midrule",
        r"\endhead",
        r"\midrule",
        r"\multicolumn{3}{r}{\small（下页续）}\\",
        r"\endfoot",
        r"\bottomrule",
        r"\endlastfoot",
    ]
    for en, zh, sec, ev, note in rows:
        basis = ev.strip()
        if note.strip():
            basis += "；" + note.strip()
        lines.append(f"{en} & {zh} & {basis} \\\\")
    lines += [r"\end{longtable}", r"\endgroup", ""]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"[OK] wrote {OUT.relative_to(ROOT)} with {len(rows)} terms")


if __name__ == "__main__":
    main()
