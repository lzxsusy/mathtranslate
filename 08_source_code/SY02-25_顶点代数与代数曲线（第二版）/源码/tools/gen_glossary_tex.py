# -*- coding: utf-8 -*-
"""由 工程文件/work/glossary.tsv 生成 PDF 用的「汉英术语对照表」（back/glossary_zh.tex）。

两列：English | 中文。按英文词条排序（忽略大小写与起首冠词）。
"""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GLOSS = os.path.join(os.path.dirname(ROOT), "工程文件", "work", "glossary.tsv")
OUT = os.path.join(ROOT, "back", "glossary_zh.tex")

HEAD = r"""% 汉英术语对照表（由 工程文件/work/glossary.tsv 自动生成，勿手改）
\chapter*{汉英术语对照表}
\addcontentsline{toc}{chapter}{汉英术语对照表}
\markboth{汉英术语对照表}{汉英术语对照表}

本表给出正文中出现的术语的中英对照，按英文排序。同一英文词有多个义项时分行列出；
人名与专名按原书拼写保留。正文首次出现处另有中文定名与简短说明。

\begin{longtable}{@{}p{0.42\textwidth}p{0.50\textwidth}@{}}
\toprule
\textbf{English} & \textbf{中文} \\
\midrule
\endhead
\bottomrule
\endfoot
"""


def key(s):
    s = s.lower()
    for a in ("the ", "a ", "an "):
        if s.startswith(a):
            return s[len(a):]
    return s


def esc(s):
    # 已经写成 $...$ 的整段数学原样保留，其余按文本转义
    if "$" in s:
        return s
    for a, b in (("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_")):
        s = s.replace(a, b)
    return s


def main():
    rows = []
    for line in io.open(GLOSS, encoding="utf-8"):
        if not line.strip():
            continue
        c = line.rstrip("\n").split("\t")
        if len(c) < 2 or c[0] == "english":
            continue
        en, zh = c[0].strip(), c[1].strip()
        if not en or not zh:
            continue
        rows.append((en, zh))
    seen = set()
    uniq = []
    for en, zh in rows:
        k = (en.lower(), zh)
        if k in seen:
            continue
        seen.add(k)
        uniq.append((en, zh))
    uniq.sort(key=lambda r: key(r[0]))

    body = []
    for en, zh in uniq:
        body.append("%s & %s \\\\" % (esc(en), esc(zh)))

    io.open(OUT, "w", encoding="utf-8").write(HEAD + "\n".join(body) + "\n\\end{longtable}\n")
    print("写出 %s：%d 条" % (OUT, len(uniq)))


if __name__ == "__main__":
    main()
