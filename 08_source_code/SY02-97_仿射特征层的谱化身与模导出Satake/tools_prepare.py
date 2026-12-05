# -*- coding: utf-8 -*-
"""SY02-97 施工第一步：从 source/ 的原始 LaTeX 源切出 源码/源文/*.tex，
并把副本放进 源码/chunks/*.tex（待译），同时写出 工程文件/work/chunks.json。

修源（两篇共 3 类，皆不涉数学内容）：
  A1 xelatex 不认 xy-pic 的 px 单位：`@/^20px/` -> `@/^20pt/`（pdftex 1px≈0.9963pt）
  A2 a09 末尾 `\\bibliography{coh-steinberg-bib}` 无 .bib 可跑 -> 注释掉，改由 main.tex 收尾 \\input{refsA}
  B1 前导区 `\\def\\sb{{\\mathbf s}}` 破坏 hyperref 的 \\url 展开 -> 该条文献改用 \\href+\\texttt
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "source")
OUT = os.path.join(ROOT, "源码")
WORK = os.path.join(ROOT, "工程文件", "work")

CHUNKS = [
    ("a00", "A", 70, 114, 1, 1, "标题·作者·摘要"),
    ("a01", "A", 115, 573, 1, 6, "§1.1 奇异支撑·§1.2 卷积范畴·§1.3 带支撑的基变换与下降（引言）"),
    ("a02", "A", 574, 883, 6, 10, "§1.4 仿射 Hecke 范畴·§1.5 标准假设·§1.6 致谢"),
    ("a03", "A", 884, 1229, 10, 14, "§2.1 预备·§2.2 映射对"),
    ("a04", "A", 1230, 1556, 14, 17, "§2.3 带支撑的基变换"),
    ("a05", "A", 1557, 1772, 17, 19, "§2.4 带支撑的下降·§3.1–3.2 卷积范畴的中心与迹"),
    ("a06", "A", 1773, 2057, 19, 22, "§3.3 诸定理的证明"),
    ("a07", "A", 2058, 2425, 22, 26, "§3.3.2 迹·§3.4 附录"),
    ("a08", "A", 2426, 2569, 26, 27, "§4.1 整体仿射 Hecke 范畴·§4.2 局部系统·§4.3 中心"),
    ("a09", "A", 2570, 2861, 27, 28, "§4.4 迹·结果表"),
    ("b00", "B", 368, 385, 29, 29, "标题·作者·摘要"),
    ("b01", "B", 386, 593, 29, 34, "§1 导言（Kostant 截面·主结果·导出 Satake 应用·记号）"),
    ("b02", "B", 594, 700, 34, 35, "§2.1 正则元·§2.2 预备"),
    ("b03", "B", 701, 990, 35, 38, "§3.1 伴随商·§3.2 Kostant 定理"),
    ("b04", "B", 991, 1345, 38, 43, "§3.3 万有中心化子·§3.4 Lie 代数"),
    ("b05", "B", 1346, 1794, 43, 48, "§3.5 Grothendieck 消解的变体"),
    ("b06", "B", 1795, 2097, 48, 52, "§4.1 化归到域·§4.2 Kostant 截面（整系数）"),
    ("b07", "B", 2098, 2336, 52, 55, "§4.3–4.5 整系数下的中心化子与 Lie 代数"),
    ("b08", "B", 2337, 2633, 55, 59, "§5.1 混合模导出范畴·§5.2 主定理"),
    ("b09", "B", 2634, 3102, 59, 65, "§5.3–5.6 Satake 等价的构造与定理之证明"),
]

PREAMBLE_END_A = 68      # L69 是 \begin{document}
PREAMBLE_END_B = 366     # L367 是 \begin{document}


def read(p):
    raw = open(p, "rb").read()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin1")


def fix_A(t):
    n_px = len(re.findall(r"(\d)px\b", t))
    t = re.sub(r"(\d)px\b", r"\1pt", t)
    t = t.replace(r"\bibliography{coh-steinberg-bib}",
                  r"% \bibliography{coh-steinberg-bib}  % 改为 main.tex 收尾的 \input{refsA}")
    return t, n_px


def fix_B(t):
    old = r"\url{http://stacks.math.columbia.edu}"
    new = r"\href{http://stacks.math.columbia.edu}{\texttt{http://stacks.math.columbia.edu}}"
    n = t.count(old)
    t = t.replace(old, new)
    return t, n


def main():
    txtA, n_px = fix_A(read(os.path.join(SRC, "texA", "140726.hecke.tex")))
    txtB, n_url = fix_B(read(os.path.join(SRC, "texB", "b.tex")))
    print("修源：A 篇 px->pt %d 处；B 篇 \\url->\\href %d 处" % (n_px, n_url))
    A = txtA.split("\n")
    B = txtB.split("\n")
    A = [x.rstrip("\r") for x in A]
    B = [x.rstrip("\r") for x in B]
    assert "\\begin{document}" in A[PREAMBLE_END_A], A[PREAMBLE_END_A]
    assert "\\begin{document}" in B[PREAMBLE_END_B], B[PREAMBLE_END_B]

    os.makedirs(os.path.join(OUT, "源文"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "chunks"), exist_ok=True)
    plan, total_han = [], 0
    for (cid, part, a, b, p1, p2, sec) in CHUNKS:
        src = A if part == "A" else B
        body = "\n".join(src[a - 1:b]) + "\n"
        assert body.count("\\begin{document}") == 0, cid
        p = os.path.join(OUT, "源文", cid + ".tex")
        open(p, "w", encoding="utf-8", newline="\n").write(body)
        q = os.path.join(OUT, "chunks", cid + ".tex")
        open(q, "w", encoding="utf-8", newline="\n").write(body)
        han = len(re.findall(r"[\u4e00-\u9fff]", body))
        total_han += han
        plan.append({"id": cid, "part": part, "from": p1, "to": p2,
                     "src_lines": "%d-%d" % (a, b), "sec": sec,
                     "lines": body.count("\n"), "han_src": han})
        print("%s  %s  L%d-%d  %d 行  p%d-%d  %s" % (cid, part, a, b, body.count("\n"), p1, p2, sec))
    json.dump(plan, open(os.path.join(WORK, "chunks.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("\n共 %d 块，源文总行数 %d，源文汉字 %d" % (len(plan), sum(p["lines"] for p in plan), total_han))
    # 连续性自检
    for part in ("A", "B"):
        segs = [(int(p["src_lines"].split("-")[0]), int(p["src_lines"].split("-")[1]))
                for p in plan if p["part"] == part]
        for (a1, b1), (a2, b2) in zip(segs, segs[1:]):
            assert b1 + 1 == a2, (part, b1, a2)
        print("%s 篇区间连续：%d-%d" % (part, segs[0][0], segs[-1][1]))


if __name__ == "__main__":
    main()
