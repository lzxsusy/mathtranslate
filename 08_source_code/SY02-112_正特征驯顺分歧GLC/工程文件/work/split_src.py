# -*- coding: utf-8 -*-
"""把 arXiv 原生 LaTeX 源按语义切成 10 块，供子代理逐块翻译。

输入: source/main_orig.tex
输出: 工程文件/work/src_chunks/chNN.tex, refs.tex, sections_pages.tsv
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "source", "main_orig.tex")
WORK = os.path.join(ROOT, "工程文件", "work")
OUT = os.path.join(WORK, "src_chunks")
PAGES = os.path.join(WORK, "pages")

RANGES = [
    ("ch01", 71, 122, "摘要 + §1.1 正特征几何朗兰兹 + §1.2 驯顺分歧对应"),
    ("ch02", 123, 178, "§1.3 证明概要"),
    ("ch03", 179, 252, "§1.4 文章结构 + §1.5 记号与定义 + §1.6 致谢"),
    ("ch04", 253, 452, "§2.1 基本构造 + §2.2 抛物 Hitchin 底空间 B_P"),
    ("ch05", 453, 542, "§2.3 抛物 Higgs 丛的谱数据"),
    ("ch06", 543, 670, "§3 正特征微分算子的 Azumaya 性质"),
    ("ch07", 671, 807, "§4.1–4.3 正则奇点平坦联络的谱数据、定理陈述、满射性证明"),
    ("ch08", 808, 1007, "§4.4 谱覆盖上的 D_X-模 + §4.5 非阿贝尔 Hodge 对应证明"),
    ("ch09", 1008, 1241, "§5.1–5.4 代数 D_{Bun}、张量结构、挠子结构、Fourier–Mukai"),
    ("ch10", 1242, 1364, "§5.5 主定理证明 + §5.6 Hecke 函子"),
]


def main():
    lines = open(SRC, encoding="utf-8").read().splitlines(keepends=True)
    os.makedirs(OUT, exist_ok=True)
    for cid, a, b, title in RANGES:
        body = "".join(lines[a - 1:b]).rstrip() + "\n"
        head = f"% {cid}: 原文 main_orig.tex 第 {a}–{b} 行；{title}\n"
        head += "% 翻译时数学、环境、label/ref/eqref/cite 原样；只译人话英文。\n\n"
        open(os.path.join(OUT, cid + ".tex"), "w", encoding="utf-8").write(head + body)
        print(f"{cid}: {a}-{b}  {len(body)} chars")
    # 参考文献整块
    biblio = "".join(lines[1364:1397]).rstrip() + "\n"
    open(os.path.join(OUT, "refs.tex"), "w", encoding="utf-8").write(biblio)
    print("refs.tex", len(biblio), "chars")

    # 节标题 → PDF 页
    secs = [(i + 1, ln.strip()) for i, ln in enumerate(lines) if ln.startswith("\\section")]
    rows = []
    for pno in range(1, 38):
        p = os.path.join(PAGES, "p%03d.txt" % pno)
        if not os.path.exists(p):
            continue
        txt = open(p, encoding="utf-8").read()
        for ln, s in secs:
            m = re.match(r"\\section\{(.+?)\}", s)
            if not m:
                continue
            title = m.group(1)
            title = re.sub(r"\$.*?\$", "", title).strip()
            # 论文页上的节标题形如 "2. Spectral data"
            for k in range(1, 7):
                pat = r"%d\.\s+%s" % (k, re.escape(title[:18]))
                if re.search(pat, txt):
                    rows.append((ln, k, title[:50], pno))
    seen = set()
    for r in rows:
        if r[0] in seen:
            continue
        seen.add(r[0])
        print("sec line %d: §%d %s -> PDF p%d" % r)
    with open(os.path.join(WORK, "sections_pages.tsv"), "w", encoding="utf-8") as fh:
        fh.write("line\tsection\ttitle\tpdf_page\n")
        for r in sorted(rows):
            fh.write("%d\t%d\t%s\t%d\n" % r)


if __name__ == "__main__":
    main()
