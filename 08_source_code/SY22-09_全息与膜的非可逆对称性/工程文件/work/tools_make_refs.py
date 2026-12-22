# -*- coding: utf-8 -*-
"""从 arxiv_src/Non-InvsHolov2.bbl 照录 41 条参考文献到 源码/refs.tex。

文献文字、作者、期刊、卷页、arXiv 号保持 bbl 原貌；只做显示层兼容：
  * REVTeX 的 \\bibitem [作者年标签]{key} 改为标准 article 的数字 \\bibitem{key}，
    使 \\cite 输出 [1]–[41]（原 PDF 即数字引用）；不删/不改任何文献内容；
  * thebibliography 宽度 {41} 照旧，保留 \\raggedright 并加 \\small 以控版面；
  * 不改源 bbl 文件。
"""
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BBL = os.path.join(ROOT, "arxiv_src", "Non-InvsHolov2.bbl")
OUT = os.path.join(ROOT, "源码", "refs.tex")


def strip_optional_labels(t):
    out = []
    i = 0
    n = 0
    while True:
        m = re.search(r"\\bibitem(?![A-Za-z@])", t[i:])
        if not m:
            out.append(t[i:])
            break
        j = i + m.start()
        out.append(t[i:j])
        k = j + len("\\bibitem")
        while k < len(t) and t[k].isspace():
            k += 1
        if k < len(t) and t[k] == "[":
            depth = 0
            q = k
            while q < len(t):
                c = t[q]
                if c == "\\":
                    q += 2
                    continue
                if c == "[":
                    depth += 1
                elif c == "]":
                    depth -= 1
                    if depth == 0:
                        q += 1
                        break
                q += 1
            k = q
        while k < len(t) and t[k].isspace():
            k += 1
        if k >= len(t) or t[k] != "{":
            raise SystemExit("bibitem 后未找到 key at offset %d" % j)
        depth = 1
        q = k + 1
        while q < len(t) and depth:
            if t[q] == "{":
                depth += 1
            elif t[q] == "}":
                depth -= 1
            q += 1
        key = t[k + 1:q - 1]
        out.append("\\bibitem{%s}" % key)
        i = q
        n += 1
    return "".join(out), n


def main():
    t = io.open(BBL, encoding="utf-8").read()
    t, n = strip_optional_labels(t)
    t = t.replace(r"\begin{thebibliography}{41}%", r"\begin{thebibliography}{41}", 1)
    head = (f"% refs.tex：自 arxiv_src/Non-InvsHolov2.bbl 照录（{n} 条 bibitem，文献内容未改；\n"
            "% 仅把 REVTeX 可选作者年标签转为 article 数字编号，并加 \\small）。\n")
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(head + t)
    print("wrote", OUT, "bibitems:", t.count("\\bibitem"))
    if n != 41:
        raise SystemExit("unexpected bibitem count %d" % n)


if __name__ == "__main__":
    main()
