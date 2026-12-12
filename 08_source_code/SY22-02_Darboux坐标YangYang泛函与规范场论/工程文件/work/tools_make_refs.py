# -*- coding: utf-8 -*-
"""生成 源码/refs.tex：底本参考文献原文照录（不译）。

唯一改动：源文件 http 传输中损坏的 13 个 U+FFFD 替换字符，按其上下文还原为
连字符（--）或 ASCII 引号；不改任何书目信息。见 work/疑点清单.tsv 的 y08。
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "arxiv_src", "DarbouxCargeseFin2013.tex")
lines = open(SRC, encoding="utf-8").read().split("\n")
i0 = next(i for i, l in enumerate(lines) if l.startswith(r"\begin{thebibliography}"))
i1 = next(i for i, l in enumerate(lines) if l.startswith(r"\end{thebibliography}"))

REPL = {
    1860: [("Teichm\ufffdller", "Teichm\u00fcller")],
    1941: None,   # 整行重建，见下
    1948: [("\ufffdA formula", '"A formula')],
    1949: [("tetrahedron,\ufffd Russ.", 'tetrahedron," Russ.')],
    1973: [("Yaroslavl\ufffd", "Yaroslavl'"), ("67\ufffd84", "67--84")],
    2022: [("606\ufffd642", "606--642")],
    2087: [("\ufffdGaudin", '"Gaudin')],
    2088: [("Singularities,\ufffd Adv.", 'Singularities," Adv.')],
}
REBUILD_1941 = r"""V.G.~Turaev, "Skein quantization of Poisson algebras of loops on surfaces", Ann. Sci. \'Ecole Norm. Sup. (4) 24 (1991), no. 6, 635--704"""

out_lines = []
for n in range(i0 + 2, i1 + 1):
    ln = lines[n - 1]
    if n == 1941:
        ln = REBUILD_1941
    for a, b in REPL.get(n) or []:
        ln = ln.replace(a, b)
    out_lines.append(ln)

body = "\n".join(out_lines)
assert "\ufffd" not in body, "参考文献里仍有损坏字符"
out = ("% 参考文献：底本原文照录（不译）。源文件损坏的 U+FFFD 已按上下文还原，见 疑点清单 y08。\n"
       "\\enlargethispage{\\baselineskip}\n\n"
       "\\begin{thebibliography}{999}\n" + body + "\n\\end{thebibliography}\n")
open(os.path.join(ROOT, "源码", "refs.tex"), "w", encoding="utf-8", newline="\n").write(out)
print("wrote refs.tex", len(out), "chars;", body.count(r"\bibitem"), "bibitems")
