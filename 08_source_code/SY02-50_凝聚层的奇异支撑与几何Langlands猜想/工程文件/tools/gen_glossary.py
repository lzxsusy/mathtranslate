"""gen_glossary.py -- 从 工程文件/work/glossary.tsv 生成 源码/sections/s99-glossary.tex。

用法（在工程根目录）：python 工程文件/tools/gen_glossary.py
TSV 列：foreign / zh / level / source；level ∈ A|B。
"""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TSV = os.path.join(ROOT, "工程文件", "work", "glossary.tsv")
OUT = os.path.join(ROOT, "源码", "sections", "s99-glossary.tex")

HEAD = r"""\chapter*{术语对照表}
\addcontentsline{toc}{chapter}{术语对照表}
\markboth{术语对照表}{术语对照表}

本表收录本译注本定译的术语。A 级为已冻结译名（本库 \texttt{termbase.jsonl} 可直接引用）；
B 级为暂定或存疑，读书时若发现更通行的译法，请按 B 级处理，不要据此改 A 级。
术语首次在正文出现时括注英文，此后不再注。

"""

TABLE = r"""\section*{%(title)s}

{\hyphenpenalty=10000 \exhyphenpenalty=10000
\begin{longtable}{>{\raggedright\arraybackslash}p{0.30\textwidth}>{\raggedright\arraybackslash}p{0.25\textwidth}>{\raggedright\arraybackslash}p{0.33\textwidth}}
\toprule 英文 & 中文 & 依据 \\ \midrule \endfirsthead
\toprule 英文 & 中文 & 依据 \\ \midrule \endhead
\bottomrule \endfoot
%(rows)s
\end{longtable}}

"""


def esc(s):
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"),
                 ("#", r"\#"), ("_", r"\_"), ("$", r"\$"), ("{", r"\{"), ("}", r"\}")):
        s = s.replace(a, b)
    # Unicode 下标在 lmroman 字体里缺字，换成数学模式（必须在上面转义 $ 之后做）
    s = s.replace("\u2082", r"$_2$")
    return s


def main():
    rows = []
    with io.open(TSV, encoding="utf-8") as f:
        header = f.readline()
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            parts = line.split("\t")
            if len(parts) < 4:
                continue
            rows.append(parts)

    A = [r for r in rows if r[2].strip().upper() == "A"]
    B = [r for r in rows if r[2].strip().upper() != "A"]

    def table(title, rs):
        body = " \\\\\n".join("%s & %s & %s" % (esc(r[0]), esc(r[1]), esc(r[3])) for r in rs)
        return TABLE % {"title": title, "rows": body}

    out = HEAD + table("A 级（定译，%d 条）" % len(A), A) + table("B 级（暂定，%d 条）" % len(B), B)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print("wrote", OUT, "A=%d B=%d" % (len(A), len(B)))


if __name__ == "__main__":
    main()
