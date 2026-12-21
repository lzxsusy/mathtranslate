# -*- coding: utf-8 -*-
r"""生成 源码/refs.tex：参考文献照录底本（不译）。

底本 e-print 已带 revtex4-1 生成的 Inflowarxiv.bbl：每条为
    \bibitem [{\citenamefont ...}(年)...}]{key}%
      \BibitemOpen ... \BibitemShut {NoStop}%
本脚本：
  * 把 bbl 的 revtex 参考文献辅助宏（\bibinfo/\bibfield/\Eprint 等）原样搬到 refs.tex；
  * 只把每条 \bibitem[...]{key} 的可选作者-年标签去掉，改为 \bibitem{key}，以便 article 类
    按 [1]...[12] 数字编号（与底本 PDF p6 的 [1]–[12] 一致）；
  * 条目正文（作者、题名、刊名、卷页年、arXiv 号）逐字保留，不译、不纠错、不删减。
"""
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "arxiv_src", "Inflowarxiv.bbl")
OUT = os.path.join(ROOT, "源码", "refs.tex")


def main():
    lines = io.open(SRC, encoding="utf-8").read().split("\n")
    i0 = next(i for i, l in enumerate(lines) if l.strip() == r"\makeatletter")
    i1 = next(i for i, l in enumerate(lines) if l.strip().startswith(r"\let\auto@bib@innerbib"))
    b0 = next(i for i, l in enumerate(lines) if l.strip().startswith(r"\begin{thebibliography}"))
    b1 = next(i for i, l in enumerate(lines) if l.strip().startswith(r"\end{thebibliography}"))
    helpers = "\n".join(lines[i0:i1 + 1])
    k0 = next(i for i in range(b0, b1) if lines[i].startswith(r"\bibitem"))
    body = "\n".join(lines[k0:b1 + 1])
    body = re.sub(r"\\end\{thebibliography\}%?\s*$", r"\\end{thebibliography}", body)

    pat = re.compile(r"\\bibitem\s*\[.*?\]\s*\{([^}]+)\}", re.S)
    n = len(pat.findall(body))
    body = pat.sub(lambda m: r"\bibitem{%s}" % m.group(1), body)
    keys = re.findall(r"\\bibitem\{([^}]+)\}", body)
    assert n == 12 and len(keys) == 12
    head = (
        "%% 参考文献：底本 Inflowarxiv.bbl 原样照录（不译）；编号 [1]–[12] 与底本 PDF p6 一致。\n"
        "%% 仅将 revtex 的 \\bibitem[作者-年标签]{key} 改为 article 数字编号的 \\bibitem{key}；\n"
        "%% 条目正文（作者/题名/刊名/卷页年/arXiv 号）逐字未改（tools_make_refs.py 生成）。\n"
    )
    out = (
        head
        + helpers + "\n\\renewcommand{\\href@noop}[2]{#2}\n"
        + "\\renewcommand{\\natexlab}[1]{}\n"
        + "\\renewcommand{\\bibitemNoStop}{\\unskip.\\EOS\\space}\n"
        + "\\renewcommand{\\bibitemStop}{\\unskip.\\EOS}\n"
        + "\\begin{thebibliography}{12}\n\\raggedright\n\n"
        + body + "\n\\makeatother\n"
    )
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", OUT, "bibitems:", n)
    print("keys:", ", ".join(keys))


if __name__ == "__main__":
    main()
