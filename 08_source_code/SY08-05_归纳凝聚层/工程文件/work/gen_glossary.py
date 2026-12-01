# -*- coding: utf-8 -*-
"""把 work/glossary.tsv 生成 LaTeX 术语附录 源码/sections/s90_glossary.tex。

用法（在工程根目录）：
    python 工程文件/work/gen_glossary.py
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))          # 工程根
TSV = os.path.join(HERE, "glossary.tsv")
OUT = os.path.join(ROOT, "源码", "sections", "s90_glossary.tex")

MAP = {
    "\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$",
    "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
    "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
}


def esc(s):
    return "".join(MAP.get(c, c) for c in s)


def main():
    with open(TSV, encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    rows = [r for r in rows if r.get("foreign", "").strip()]
    rows.sort(key=lambda r: (r["foreign"].strip().lower()))

    out = []
    out.append(r"% 由 工程文件/work/gen_glossary.py 从 glossary.tsv 生成，勿手改。")
    out.append(r"\section{术语对照表}")
    out.append(r"")
    out.append(r"本表是全书的词形基准：正文只使用「中译」一列的字样。表由")
    out.append(r"\texttt{工程文件/work/glossary.tsv} 自动生成，共 %d 条。" % len(rows))
    out.append(r"「依据」一列的 A / B / I 分级见工程简报 §五：A 为底本与领域经典文献，")
    out.append(r"B 为 nLab、Stacks Project、香蕉空间等百科与导览，I 为本库既有工程。")
    out.append(r"")
    out.append(r"{\small")
    out.append(r"\begin{longtable}{@{}p{0.30\textwidth}p{0.19\textwidth}p{0.43\textwidth}@{}}")
    out.append(r"\toprule")
    out.append(r"英文 & 中译 & 依据 \\")
    out.append(r"\midrule")
    out.append(r"\endfirsthead")
    out.append(r"\toprule")
    out.append(r"英文 & 中译 & 依据 \\")
    out.append(r"\midrule")
    out.append(r"\endhead")
    out.append(r"\bottomrule")
    out.append(r"\endfoot")
    for r in rows:
        out.append("%s & %s & %s \\\\" % (
            esc(r["foreign"].strip()),
            esc(r["zh"].strip()),
            esc(r["source"].strip()),
        ))
    out.append(r"\end{longtable}")
    out.append(r"}")
    out.append(r"")

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print("wrote", OUT, len(rows), "rows")


if __name__ == "__main__":
    main()
