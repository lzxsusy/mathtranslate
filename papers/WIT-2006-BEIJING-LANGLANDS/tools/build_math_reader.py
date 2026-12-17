#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""W06 数学精读本 v1.1 生成器。

读：数学精读本/math_core.tsv（48 页数学提要，编者按）+ data/w06_blocks.jsonl
    + data/w06_annotations.jsonl（只取 数学/物理 注记）。
写：数学精读本/源码/{main.tex,generated_colors.tex,slides/m01..m48.tex,back/appendix.tex}。
手写的封面/导读在 数学精读本/源码/front/，不覆盖。

用法: python -X utf8 tools/build_math_reader.py
"""
from __future__ import annotations
import csv, json, re, sys
from pathlib import Path
from collections import defaultdict, OrderedDict

ROOT = Path(__file__).resolve().parents[1]
READER = ROOT / "数学精读本"
SRC = READER / "源码"
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "tools"))
import build_tex as bt   # 复用已核验的 LaTeX 转义 / Unicode 数学符号处理

KEEP_NOTE_KINDS = ("数学", "物理")
NOTE_COLOR = {"数学": "nmath", "物理": "nphysics"}
ACT_ORDER = ["序章", "总纲", "第一幕·扭化", "第二幕·紧化与镜像", "第三幕·线算子与特征膜", "第四幕·电特征膜与 Hecke", "第五幕·D-模", "尾声"]


def load_core():
    rows = list(csv.reader(open(READER / "math_core.tsv", encoding="utf-8-sig"), delimiter="\t"))
    assert rows[0] == ["slide", "act", "theme", "formula", "core"], rows[0]
    out = {}
    for r in rows[1:]:
        assert len(r) == 5, (r[0], len(r))
        s = int(r[0])
        out[s] = {"slide": s, "act": r[1], "theme": r[2].strip(), "formula": r[3].strip(), "core": r[4].strip()}
    assert sorted(out) == list(range(1, 49))
    return out


def render_formula(f):
    return "\\[" + f + "\\]"


def render_block(b, colors):
    c = colors[b["style"]["color"]]
    en, zh, kind = bt.esc_plain(b["en"].strip()), bt.esc_plain(b["zh"].strip()), b["kind"]
    out = []
    if kind == "title":
        out.append("\\begin{center}")
        out.append("{\\fontsize{20}{25}\\selectfont\\bfseries\\color{%s}%s}\\par" % (c, en))
        if zh != en:
            out.append("\\vspace{0.6mm}{\\small\\color{w06muted}%s}\\par" % zh)
        out.append("\\end{center}")
    elif kind == "byline":
        out.append("\\begin{center}")
        out.append("{\\large\\color{%s}%s}\\par" % (c, en))
        if zh != en:
            out.append("{\\footnotesize\\color{w06muted}%s}\\par" % zh)
        out.append("\\end{center}")
    elif kind == "display_math":
        out.append("\\begin{center}{\\large\\color{%s}%s}\\end{center}" % (c, bt.render_formula(en) if hasattr(bt, "render_formula") else "$" + en.strip("$\\[\\] ") + "$"))
    elif kind == "diagram":
        out.append("\\begin{w06diagram}")
        out.append("{\\footnotesize\\itshape\\color{w06muted}%s}\\par" % en)
        out.append("{\\footnotesize\\color{w06ink}%s}" % zh)
        out.append("\\end{w06diagram}")
    else:
        out.append("\\begin{w06src}{%s}" % c)
        out.append("{\\color{%s}%s}\\par" % (c, en))
        out.append("\\vspace{0.15mm}")
        out.append("{\\fontsize{8.8}{11.4}\\selectfont\\color{w06muted}{\\sffamily\\bfseries 译}\\quad %s}\\par" % zh)
        out.append("\\end{w06src}")
    return "\n".join(out)


def make_appendix(core, blocks, notes):
    out = []
    out.append("% 自动生成，勿手改：tools/build_math_reader.py ← math_core.tsv + data/")
    out.append("\\clearpage\\setcounter{sourcepage}{0}")
    # A 全册数学主题索引
    out.append("\\section*{附录 A\\quad 48 页数学主题索引}")
    out.append("\\addcontentsline{toc}{section}{附录 A 48 页数学主题索引}")
    out.append("{\\small\\color{w06muted} 按底本页排列的数学要点索引；页码为底本 PDF 页码，对应本册正文页。}")
    out.append("\\par\\vspace{1mm}")
    out.append("\\footnotesize\\setlength{\\tabcolsep}{4pt}")
    out.append("\\begin{longtable}{@{}p{7mm}>{\\RaggedRight}p{16mm}>{\\RaggedRight}p{58mm}>{\\RaggedRight}p{78mm}@{}}")
    out.append("\\toprule 页 & 幕 & 数学主题 & 一句话要点 \\\\ \\midrule\\endhead")
    out.append("\\bottomrule\\endfoot")
    for s in range(1, 49):
        c = core[s]
        # 极简摘要：取 core 第一句（去 LaTeX 行内公式壳，只作索引）
        plain = re.sub(r"\$[^$]*\$", "", c["core"])
        plain = bt.esc_plain(plain.split("。")[0] + "。")
        out.append("%d & %s & %s & %s \\\\" % (s, bt.esc_plain(c["act"]), bt.esc_plain(c["theme"]), plain))
    out.append("\\end{longtable}")
    out.append("\\normalsize")
    # B 重点公式速查
    out.append("\\clearpage\\section*{附录 B\\quad 关键公式与断言速查}")
    out.append("\\addcontentsline{toc}{section}{附录 B 关键公式与断言速查}")
    out.append("{\\small\\color{w06muted} 只列正文有独立显示的公式（编者按中给出的展开式用 $\\dagger$ 标出，来自 SY02-37 译注，不是 Witten 幻灯片上的原式）。}")
    out.append("\\par\\vspace{1.5mm}")
    formula_rows = [
        (17, r"Q^2=0,\quad T=\{Q,\cdot\}\Rightarrow[T]=0\in H_Q", "拓扑场论条件"),
        (19, r"Q=uQ_1+vQ_2", "两个标量超荷的复组合"),
        (20, r"(u:v)\in\mathbb{CP}^1,\quad t=v/u", "一族拓扑场论的参数"),
        (21, r"\tau=\theta/2\pi+4\pi i/e^2,\quad t=v/u", "复耦合与扭化参数"),
        (21, r"\Psi=\operatorname{Re}\tau+i\,\operatorname{Im}\tau\,\frac{t-t^{-1}}{t+t^{-1}}\ (\dagger)", r"典范参数；$t=\pm i$ 时 $\Psi=\infty$"),
        (29, r"F=\star d\!\left(\frac{1}{|\vec{x}|}\right)", "'t Hooft 算子的 Dirac 单极奇点"),
        (35, r"LB\simeq B\otimes V", "特征膜定义：$V$ 是向量空间"),
        (45, r"\beta\text{-}\beta\text{ strings}=\mathcal D_{M_H}", "微分算子代数（非交换）"),
        (46, r"\beta\text{-}\alpha\text{ strings}=D\text{-模}", "$\\beta$-$\\alpha$ 弦是 $\\beta$-$\\beta$ 弦代数上的模"),
    ]
    out.append("{\\small\\renewcommand{\\arraystretch}{1.45}\\setlength{\\tabcolsep}{4pt}")
    out.append("\\begin{longtable}{@{}p{8mm}>{\\RaggedRight}p{55mm}>{\\RaggedRight}p{95mm}@{}}")
    out.append("\\toprule 底本页 & 公式 & 含义 \\\\ \\midrule\\endhead")
    out.append("\\bottomrule\\endfoot")
    for s, f, mean in formula_rows:
        out.append("%d & $\\displaystyle %s$ & %s \\\\" % (s, f, mean))
    out.append("\\end{longtable}}")
    out.append("\\normalsize")
    # C 版式档案索引（只列题目，不占正文的批注）
    lay = [a for a in notes if a["kind"] == "排版"]
    out.append("\\clearpage\\section*{附录 C\\quad 版式校勘档案索引（不占正文）}")
    out.append("\\addcontentsline{toc}{section}{附录 C 版式校勘档案索引}")
    out.append("{\\small\\color{w06muted} 本版把版式工程信息退出正文，只保留索引。%d 条「排版」批注的完整正文、坐标、字号、色值与 run\\_id 仍保存在 \\texttt{data/w06\\_annotations.jsonl}、\\texttt{layout\\_runs.jsonl} 与 v1.0 档案本；它们的原文颜色与样式戳在 v1.0 中逐页可查。}" % len(lay))
    out.append("\\par\\vspace{1.5mm}")
    out.append("{\\footnotesize\\renewcommand{\\arraystretch}{1.08}\\setlength{\\tabcolsep}{3.5pt}")
    out.append("\\begin{longtable}{@{}>{\\RaggedRight}p{14mm}p{8mm}>{\\RaggedRight}p{45mm}>{\\RaggedRight}p{68mm}@{}}")
    out.append("\\toprule 编号 & 页 & 校勘对象 & 主题 \\\\ \\midrule\\endhead")
    out.append("\\bottomrule\\endfoot")
    for a in sorted(lay, key=lambda x: (x["slide"], x["id"])):
        out.append("%s & %d & %s & %s \\\\" % (a["id"].replace("W06-", ""), a["slide"], bt.esc_plain(a["title"]), "见 v1.0 / data"))
    out.append("\\end{longtable}}")
    out.append("\\normalsize")
    out.append("\\vfill{\\fontsize{8}{10}\\selectfont\\color{w06muted} 原文版权归 Edward Witten 与相应权利人。本册为学术研读用的非官方数学导读；底本 PDF/页图不入库。}")
    (SRC / "back" / "appendix.tex").write_text("\n".join(out) + "\n", encoding="utf-8")


def main():
    core = load_core()
    blocks = [json.loads(l) for l in open(DATA / "w06_blocks.jsonl", encoding="utf-8") if l.strip()]
    notes = [json.loads(l) for l in open(DATA / "w06_annotations.jsonl", encoding="utf-8") if l.strip()]
    byslide = defaultdict(list); notes_by_slide = defaultdict(list)
    for b in blocks: byslide[b["slide"]].append(b)
    for n in notes: notes_by_slide[n["slide"]].append(n)
    hexes = sorted(set(b["style"]["color"] for b in blocks if b["style"]["color"] != "mixed"))
    colors = OrderedDict((h, "w06c%02d" % i) for i, h in enumerate(hexes))
    colors["mixed"] = "w06ink"
    (SRC / "generated_colors.tex").write_text("% 自动生成\n" + "\n".join("\\definecolor{%s}{HTML}{%s}" % (v, h.upper()) for h, v in colors.items() if h != "mixed") + "\n", encoding="utf-8")
    sd = SRC / "slides"; sd.mkdir(parents=True, exist_ok=True)
    total_kept = 0
    for s in range(1, 49):
        c = core[s]
        out = []
        out.append("% 自动生成，勿手改：tools/build_math_reader.py ← math_core.tsv + data/w06_*.jsonl")
        out.append("\\clearpage")
        out.append("\\setcounter{sourcepage}{%d}" % s)
        bookmark = re.sub(r"\$[^$]*\$", "", c["theme"]).replace("\\", "").replace("{", "").replace("}", "").replace("^", "")
        out.append("\\phantomsection\\pdfbookmark[1]{p.%d %s}{W06M%02d}" % (s, bookmark.replace("β", "beta").replace("α", "alpha"), s))
        out.append("\\noindent\\begin{minipage}[t]{15mm}\\vspace{0pt}{\\fontsize{26}{28}\\selectfont\\sffamily\\bfseries\\color{w06accent}%02d}\\end{minipage}%%" % s)
        out.append("\\begin{minipage}[t]{\\dimexpr\\textwidth-15mm\\relax}\\vspace{0.8mm}{\\large\\bfseries\\color{w06ink}%s}\\par{\\fontsize{7.5}{9}\\selectfont\\sffamily\\color{w06muted}W06-S%02d\\,\\textperiodcentered\\,%s\\,\\textperiodcentered\\,底本 p.%d}\\\\[-0.6mm]{\\color{w06rule}\\rule{\\linewidth}{0.55pt}}\\end{minipage}\\par" % (c["theme"], s, bt.esc_plain(c["act"]), s))
        out.append("\\vspace{0.1mm}")
        # === 数学焦点（全页第一眼）===
        out.append("\\begin{w06focus}")
        out.append("{\\sffamily\\bfseries\\small\\color{w06accentdark} 数学焦点}\\hfill{\\fontsize{7.5}{9}\\selectfont\\sffamily\\color{w06muted}编者按\\,·\\,v1.1}\\\\[0.3mm]")
        out.append("{\\normalsize\\color{w06ink}%s}\\par" % c["core"])
        if c["formula"]:
            out.append("\\vspace{0.5mm}\\nopagebreak")
            out.append("\\begin{center}\\begingroup\\color{w06accentdark}%s\\endgroup\\end{center}" % render_formula(c["formula"]))
        out.append("\\end{w06focus}")
        # === Witten 原文（保持原色）与参考译文（小字灰）===
        for b in byslide[s]:
            out.append(render_block(b, colors))
        # === 只展示数学/物理注记 ===
        sel = sorted([n for n in notes_by_slide[s] if n["kind"] in KEEP_NOTE_KINDS], key=lambda x: (0 if x["kind"] == "数学" else 1, x["id"]))
        if sel:
            total_kept += len(sel)
            out.append("\\vspace{1.0mm}")
            out.append("\\noindent{\\sffamily\\bfseries\\color{w06accentdark} 数学\\,\\textperiodcentered\\,物理注记}\\hfill{\\fontsize{7.5}{9}\\selectfont\\sffamily\\color{w06muted}本页 %d 条}\\par" % len(sel))
            out.append("\\vspace{0.2mm}")
            for n in sel:
                col = NOTE_COLOR[n["kind"]]
                out.append("\\begin{w06mathnote}{%s}" % col)
                out.append("{\\small\\bfseries\\color{%s}%s\\,\\textperiodcentered\\,%s}\\quad{\\small\\bfseries\\color{w06ink}%s}\\hfill{\\fontsize{6.8}{8}\\selectfont\\sffamily\\color{w06muted}%s\\,|\\,置信：%s}\\par" % (col, n["id"], n["kind"], bt.esc_plain(n["title"]), n["anchor"], {"high":"高","medium":"中","low":"低"}.get(n["confidence"], n["confidence"])))
                out.append("{\\small\\color{w06ink}%s}\\par" % bt.esc_plain(n["text"].strip()))
                out.append("{\\fontsize{7.3}{9}\\selectfont\\color{w06muted}依据：%s}\\par" % bt.esc_plain(n["basis"].strip()))
                out.append("\\end{w06mathnote}")
        # 其他辅助批注指向档案
        others = [n for n in notes_by_slide[s] if n["kind"] not in KEEP_NOTE_KINDS]
        if others:
            out.append("\\vspace{0.4mm}{\\fontsize{7.2}{8.8}\\selectfont\\color{w06muted} 本页另有 %d 条术语/史实/原文/版式辅助批注，见 \\texttt{data/w06\\_annotations.jsonl} 与 v1.0 语料档案。}" % len(others))
        (sd / ("m%02d.tex" % s)).write_text("\n".join(out) + "\n", encoding="utf-8")
    main_tex = r"""% !TEX program = xelatex
% W06 数学精读本 v1.1（由 tools/build_math_reader.py 生成主控；手写 front/*.tex）
\documentclass[11pt,a4paper,fontset=windows]{ctexart}
\input{preamble}
\input{generated_colors}
\begin{document}
\input{front/cover}
\pagenumbering{roman}
\setcounter{page}{2}
\input{front/guide}
\clearpage
\pagenumbering{arabic}
\setcounter{sourcepage}{1}
""" + "\n".join("\\input{slides/m%02d}" % s for s in range(1, 49)) + r"""
\clearpage
\input{back/appendix}
\end{document}
"""
    (SRC / "main.tex").write_text(main_tex, encoding="utf-8")
    make_appendix(core, blocks, notes)
    print("[OK] math-reader: slides 48, math/physics notes kept=%d, formulas=%d, colors=%d" % (total_kept, sum(1 for c in core.values() if c["formula"]), len(colors)))


if __name__ == "__main__":
    main()
