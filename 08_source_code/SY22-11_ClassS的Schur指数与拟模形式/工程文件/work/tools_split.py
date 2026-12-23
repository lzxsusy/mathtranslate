# -*- coding: utf-8 -*-
r"""SY22-11：按 chunks.json 的 src_lines 把 revtex4-2 底本 arXiv:2112.10715v1 的
arxiv_src/Quasimodular.tex（1157 行）切成标准 article 可用的源块（L4 派生，不入库）。

只做显示/排版层的等价规范化，数学符号逐字不动：
  * 去除行尾注释与纯注释行（含 arxiv 源中被 % 注释掉的旧公式）；
  * 去掉 revtex 的 \begin{widetext}/\end{widetext} 跨栏包装（article 单栏无此环境）；
  * \begin{acknowledgments}...\end{acknowledgments} -> \section*{Acknowledgments}；
  * 剥掉标题里的 \texorpdfstring{展示}{书签} 包装，只留展示式；
  * 旧式 \cal S -> \mathcal S（同义排写，仅显示层）；
  * \appendix 之后重置 equation 计数器并令编号为 \Alph{section}\arabic{equation}，
    复现底本正文 (1)–(57)、附录 (A1)–(A18) 的编号；
  * 参考文献 thebibliography 原样抽出到 源码/refs.tex，不译不改。
输出：work/src_chunks/chNN_src.tex（给译手）、work/normalized_full.tex（Lead 通读与定位）。
原始 arxiv_src/Quasimodular.tex 从不改写。
"""
import io
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
SRC = os.path.join(ROOT, "arxiv_src", "Quasimodular.tex")
OUT = os.path.join(WORK, "src_chunks")
TEXDIR = os.path.join(ROOT, "源码")


def eat_group(s, i):
    assert s[i] == "{", (i, s[i:i + 30])
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError("unbalanced braces from %d" % i)


def strip_comments(text):
    out = []
    for line in text.split("\n"):
        buf = []
        i = 0
        while i < len(line):
            if line[i] == "%" and (i == 0 or line[i - 1] != "\\"):
                break
            buf.append(line[i])
            i += 1
        out.append("".join(buf).rstrip())
    return "\n".join(out)


def strip_texorpdfstring(s):
    while True:
        k = s.find("\\texorpdfstring{")
        if k < 0:
            return s
        a, j = eat_group(s, k + len("\\texorpdfstring"))
        b, j2 = eat_group(s, j)
        s = s[:k] + a + s[j2:]


def normalize(text):
    text = strip_comments(text)
    # drop revtex widetext wrappers (environment only; content kept)
    text = re.sub(r"(?m)^[ \t]*\\begin\{widetext\}[ \t]*$", "", text)
    text = re.sub(r"(?m)^[ \t]*\\end\{widetext\}[ \t]*$", "", text)
    # acknowledgments -> unnumbered section heading
    text = re.sub(r"\\begin\{acknowledgments\}", r"\\section*{Acknowledgments}", text)
    text = re.sub(r"\\end\{acknowledgments\}", "", text)
    text = strip_texorpdfstring(text)
    text = re.sub(r"\\cal(?![A-Za-z])", r"\\mathcal", text)
    # appendix equation numbering: (A1)..(A18), reset counter
    text = text.replace(
        "\\appendix",
        "\\appendix\n\\setcounter{equation}{0}\n\\renewcommand{\\theequation}{\\Alph{section}\\arabic{equation}}",
    )
    # collapse decorative blank lines (keep paragraphs)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip("\n")


def extract_refs(raw):
    a = raw.index("\\begin{thebibliography}")
    b = raw.index("\\end{thebibliography}") + len("\\end{thebibliography}")
    return raw[a:b]


def main():
    raw = io.open(SRC, encoding="utf-8").read()
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    rawlines = raw.split("\n")
    os.makedirs(OUT, exist_ok=True)
    full = []
    for c in plan:
        a, b = c["src_lines"]
        text = "\n".join(rawlines[a - 1:b])
        text = normalize(text)
        p = os.path.join(OUT, "%s_src.tex" % c["id"])
        body = "%% %s  %s  orig lines %d-%d\n%s\n" % (c["id"], c["title"], a, b, text)
        io.open(p, "w", encoding="utf-8", newline="\n").write(body)
        full.append(body)
        n_eq = len(re.findall(r"\\begin\{equation\}", text))
        print("%s orig %d-%d chars %d equations %d" % (c["id"], a, b, len(text), n_eq))
    io.open(os.path.join(WORK, "normalized_full.tex"), "w", encoding="utf-8", newline="\n").write("\n\n".join(full))
    # refs.tex: source bibliography verbatim (English, untranslated)
    bib = extract_refs(raw)
    lines = ["% refs.tex：自 arxiv_src/Quasimodular.tex 的 thebibliography 照录 48 条（文献文字未译、未改）。", bib]
    dst = os.path.join(TEXDIR, "refs.tex")
    io.open(dst, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print("wrote", dst, "bibitems", len(re.findall(r"\\bibitem", bib)))


if __name__ == "__main__":
    main()
