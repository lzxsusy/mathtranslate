# -*- coding: utf-8 -*-
"""build_glossary_tex.py —— 由 工程文件/work/glossary.tsv 生成 源码/sections/s99-glossary.tex。

用法（工程根目录）：python 工程文件/tools/build_glossary_tex.py
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HERE))
GLOSS = os.path.join(PROJ, "工程文件", "work", "glossary.tsv")
OUT = os.path.join(PROJ, "源码", "sections", "s99-glossary.tex")

SPECIAL = {
    "\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$",
    "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}


def esc(s):
    return "".join(SPECIAL.get(ch, ch) for ch in s)


def main():
    rows = []
    for ln in io.open(GLOSS, encoding="utf-8"):
        ln = ln.rstrip("\n")
        if not ln.strip() or ln.startswith("#"):
            continue
        p = ln.split("\t")
        if len(p) < 3 or p[0] == "foreign":
            continue
        rows.append({"en": p[0].strip(), "zh": p[1].strip(), "level": p[2].strip(),
                     "src": p[3].strip() if len(p) > 3 else ""})

    a = [r for r in rows if r["level"] == "A"]
    b = [r for r in rows if r["level"] != "A"]

    def table(items):
        out = [r"{\hyphenpenalty=10000 \exhyphenpenalty=10000",
               r"\begin{longtable}{>{\raggedright\arraybackslash}p{0.30\textwidth}"
               r">{\raggedright\arraybackslash}p{0.25\textwidth}"
               r">{\raggedright\arraybackslash}p{0.33\textwidth}}",
               r"\toprule 英文 & 中文 & 依据 \\ \midrule \endfirsthead",
               r"\toprule 英文 & 中文 & 依据 \\ \midrule \endhead",
               r"\bottomrule \endfoot"]
        for r in items:
            src = esc(r["src"])
            out.append("%s & %s & %s \\\\" % (esc(r["en"]), esc(r["zh"]), src))
        out.append(r"\end{longtable}}")
        out.append("")
        return out

    head = [
        r"\chapter*{附录：术语对照表}",
        r"\addcontentsline{toc}{chapter}{附录：术语对照表}",
        r"\markboth{附录：术语对照表}{附录：术语对照表}",
        "",
        r"本表收录本译注本定译的术语。A 级为已冻结译名（本库 \texttt{termbase.jsonl} 可直接引用）；",
        r"B 级为暂定或存疑，读书时若发现更通行的译法，请按 B 级处理，不要据此改 A 级。",
        r"术语首次在正文出现时括注英文，此后不再注。",
        "",
        r"\section*{A 级（定译）}",
        "",
    ]
    body = table(a)
    mid = ["", r"\section*{B 级（暂定）}", ""]
    tail = table(b) if b else [r"（无。）"]
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(head + body + mid + tail) + "\n")
    print("A=%d B=%d -> %s" % (len(a), len(b), OUT))


if __name__ == "__main__":
    main()
