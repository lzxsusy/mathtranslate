#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""由 data/w06_blocks.jsonl + w06_annotations.jsonl 生成 XeLaTeX 源码（只改生成物）。
用法: python tools/build_tex.py
生成: 源码/main.tex, 源码/blocks/sNN.tex, 源码/generated_colors.tex
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path
from collections import defaultdict, OrderedDict

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SRC = ROOT / "源码"
TITLES = json.loads((ROOT / "tools" / "slide_titles.json").read_text(encoding="utf-8"))

KIND_COLOR = {"排版":"nlayout","原文":"nsource","术语":"nterm","物理":"nphysics","数学":"nmath","史实":"nhistory","关联":"nlink"}
ALIGN_ZH = {"left":"左","center":"中","right":"右"}
CONF_ZH = {"high":"高","medium":"中","low":"低"}
KIND_ZH = {"title":"标题","byline":"署名","body":"正文","item":"提纲项","display_math":"行间公式","reference":"文献","caption":"图注","diagram":"图示"}


UNICODE_MATH = {
    "α":"alpha","β":"beta","γ":"gamma","δ":"delta","ε":"epsilon","ζ":"zeta","η":"eta","θ":"theta",
    "ι":"iota","κ":"kappa","λ":"lambda","μ":"mu","ν":"nu","ξ":"xi","π":"pi","ρ":"rho","σ":"sigma",
    "τ":"tau","υ":"upsilon","φ":"phi","χ":"chi","ψ":"psi","ω":"omega",
    "Γ":"Gamma","Δ":"Delta","Θ":"Theta","Λ":"Lambda","Ξ":"Xi","Π":"Pi","Σ":"Sigma","Υ":"Upsilon",
    "Φ":"Phi","Ψ":"Psi","Ω":"Omega","ϵ":"epsilon","ϕ":"phi","ϑ":"vartheta",
    "≈":"approx","⊗":"otimes","∩":"cap","∪":"cup","∞":"infty","→":"to","←":"leftarrow",
    "↔":"leftrightarrow","≤":"leq","≥":"geq","≠":"neq","×":"times","±":"pm","∓":"mp",
    "∈":"in","∉":"notin","⊂":"subset","⊆":"subseteq","∼":"sim","≃":"simeq","≅":"cong",
    "⇒":"Rightarrow","⇔":"Leftrightarrow","∂":"partial","∇":"nabla","∑":"sum","∏":"prod",
    "∫":"int","√":"surd",
}


def esc_plain(s):
    """转义非数学段落的 LaTeX 特殊字符；保留 $...$ 内的数学写法。
    另把正文/批注中裸露的 Unicode 数学符号（希腊字母、≈、⊗ 等）送进数学模式，
    避免 Latin Modern 文本字体缺字；已在 $...$ 内的裸 Unicode 也同样换成命令。"""
    parts = s.split("$")
    out = []
    for i, p in enumerate(parts):
        if i % 2 == 1:
            pm = "".join("\\" + UNICODE_MATH[c] + " " if c in UNICODE_MATH else c for c in p)
            out.append("$" + pm + "$")
        else:
            # 已经手工写好的 \emph 等保留；只转义裸特殊字符（不含反斜杠转义）
            res = []
            j = 0
            while j < len(p):
                ch = p[j]
                # 西文省略号后的句读/右括号不与省略号拆行（否则 p.40 “inserted…. ” 的句号会单独掉到下一行）。
                # 只包 ASCII 句读，不动中文“……。”的断行；不改 TSV 原文。
                if ch == "…" and j + 1 < len(p) and p[j + 1] in ".,;:!?)]":
                    res.append("\\mbox{…" + p[j + 1] + "}")
                    j += 2
                    continue
                if ch == "\\" and j + 1 < len(p):
                    res.append(p[j:j+2]); j += 2; continue
                if ch in UNICODE_MATH:
                    res.append("$\\" + UNICODE_MATH[ch] + "$")
                elif ch in "#%&_":
                    res.append("\\" + ch)
                elif ch == "~":
                    res.append("\\textasciitilde{}")
                elif ch == "^":
                    res.append("\\textasciicircum{}")
                else:
                    res.append(ch)
                j += 1
            out.append("".join(res))
    return "".join(out)


def style_stamp(b):
    st = b["style"]
    parts = [b["block_id"], "#" + st["color"], f"{st['size_pt']:g}\\,pt"]
    if st["italic"]: parts.append("斜体")
    if st["bold"]: parts.append("粗体")
    if not st["italic"] and not st["bold"]: parts.append("正体")
    parts.append("对齐:" + ALIGN_ZH.get(st["align"], st["align"]))
    for f in st["flags"]:
        parts.append(f)
    return "\\,\\textperiodcentered\\,".join(parts)


def render_formula(s):
    """把 display_math 的 en/zh 统一成可排的数学内容。"""
    t = s.strip()
    if t.startswith("\\[") and t.endswith("\\]"):
        return t
    if t.startswith("$$") and t.endswith("$$"):
        return "\\[" + t[2:-2].strip() + "\\]"
    if t.startswith("$") and t.endswith("$") and t.count("$") == 2:
        return "\\[" + t[1:-1].strip() + "\\]"
    return "\\[" + t + "\\]"


def render_block(b, colors):
    c = colors[b["style"]["color"]]
    stamp = style_stamp(b)
    # 统一把数学外的裸特殊字符转义（保留已有 \_ \& \% \# 与 \emph 等命令）
    en, zh, kind = esc_plain(b["en"].strip()), esc_plain(b["zh"].strip()), b["kind"]
    lines = []
    if kind == "title":
        lines.append("\\begin{center}")
        lines.append("{\\fontsize{19}{24}\\selectfont\\bfseries\\color{%s}%s}\\par" % (c, en))
        if zh != en:
            lines.append("\\vspace{1.0mm}{\\fontsize{14}{18}\\selectfont\\color{w06ink}%s}\\par" % zh)
        lines.append("\\vspace{0.8mm}{\\fontsize{6.8}{8}\\selectfont\\sffamily\\color{w06muted}%s}\\par" % esc_plain(stamp))
        lines.append("\\end{center}")
    elif kind == "byline":
        lines.append("\\begin{center}")
        lines.append("{\\large\\color{%s}%s}\\par" % (c, en))
        if zh != en:
            lines.append("{\\small\\color{w06ink}%s}\\par" % zh)
        lines.append("{\\fontsize{6.8}{8}\\selectfont\\sffamily\\color{w06muted}%s}\\par" % esc_plain(stamp))
        lines.append("\\end{center}")
    elif kind == "display_math":
        lines.append("\\wstyle{%s}\\par\\nopagebreak" % esc_plain(stamp))
        lines.append("\\begin{center}")
        lines.append("{\\large\\color{%s}%s}" % (c, render_formula(en)))
        if zh != en and not (zh.strip("$\\[] ") == en.strip("$\\[] ")):
            lines.append("\\par\\vspace{0.6mm}{\\small\\color{w06ink}%s}" % zh)
        lines.append("\\end{center}")
    elif kind == "diagram":
        lines.append("\\begin{w06diagram}{w06muted}")
        lines.append("\\wstyle{%s --- 图示\\,diagram}\\par" % esc_plain(stamp))
        lines.append("{\\small\\itshape\\color{w06muted}%s}\\par" % en)
        lines.append("{\\small\\color{w06ink}%s}" % zh)
        lines.append("\\end{w06diagram}")
    else:
        lines.append("\\begin{w06block}{%s}{x}" % c)
        lines.append("\\wstyle{%s}\\par\\nopagebreak" % esc_plain(stamp))
        lines.append("{\\color{%s}%s}\\par" % (c, en))
        lines.append("\\vspace{0.6mm}\\nopagebreak")
        lines.append("{\\color{w06ink}%s%s}" % ("\\wzhlabel ", zh))
        lines.append("\\end{w06block}")
    return "\n".join(lines)


def make_appendix(blocks, notes):
    import csv
    front = SRC / "front"
    front.mkdir(parents=True, exist_ok=True)
    notes_by_slide = defaultdict(list)
    blocks_by_slide = defaultdict(list)
    for n in notes: notes_by_slide[n["slide"]].append(n)
    for b in blocks: blocks_by_slide[b["slide"]].append(b)
    bykind = OrderedDict((k, 0) for k in KIND_COLOR)
    for n in notes: bykind[n["kind"]] = bykind.get(n["kind"], 0) + 1
    out = []
    out.append("% 自动生成：tools/build_tex.py ← data/；勿手改。")
    out.append("\\clearpage")
    out.append("\\setcounter{sourcepage}{0}")
    # ---- Appendix A: slide index
    out.append("\\section*{附录 A\\quad 底本页目（48 页）}")
    out.append("\\addcontentsline{toc}{section}{附录 A 底本页目}")
    out.append("{\\small\\color{w06muted} 页目同时给出每页主题、块数与本页批注号。页号一律是\\textbf{底本 PDF 页码}（1--48），不是本册页码。}")
    out.append("\\par\\vspace{1.5mm}")
    out.append("\\small\\setlength{\\tabcolsep}{4pt}")
    out.append("\\begin{longtable}{@{}p{11mm}>{\\RaggedRight}p{75mm}p{11mm}p{18mm}p{44mm}@{}}")
    out.append("\\toprule 底本页 & 主题 & 块数 & 批注数 & 批注 ID \\\\ \\midrule\\endhead")
    out.append("\\bottomrule\\endfoot")
    for s in range(1, 49):
        ids = ", ".join(n["id"].replace("W06-", "") for n in notes_by_slide.get(s, [])) or "--"
        # small enough; wrap ids if long
        title = TITLES.get(str(s), "")
        out.append(f"{s} & {title} & {len(blocks_by_slide.get(s, []))} & {len(notes_by_slide.get(s, []))} & {{\\fontsize{{7.5}}{{9}}\\selectfont {ids}}} \\\\")
    out.append("\\end{longtable}")
    out.append("\\normalsize")
    # ---- Appendix B: glossary
    gl_path = DATA / "w06_glossary.tsv"
    if gl_path.exists():
        with open(gl_path, encoding="utf-8-sig", newline="") as f:
            gl = list(csv.DictReader(f, delimiter="\t"))
        out.append("\\clearpage\\section*{附录 B\\quad 术语对照表}")
        out.append("\\addcontentsline{toc}{section}{附录 B 术语对照表}")
        out.append("{\\small\\color{w06muted} %d 条。中文译名以 SY02-37《电磁对偶与几何 Langlands 纲领（Kapustin–Witten）》的 GLOSSARY 为主；该表未收的词按本工程冻结稿。首现页为底本页码，可能有同词异形（如 Witten 的 \\emph{Hecke transformation} 对应表中的 Hecke 修正），以批注说明为准。}" % len(gl))
        out.append("\\par\\vspace{1.5mm}")
        # 65 行术语若用 \small + 38mm 依据列，最后 2 行会单独溢到一页几乎空白的第 3 页。
        # 改排 \footnotesize 并略放宽依据列（44mm），使 65 条自然收在 2 页；字号仍清晰可读。
        out.append("\\footnotesize\\setlength{\\tabcolsep}{4pt}")
        out.append("\\begin{longtable}{@{}p{14mm}>{\\RaggedRight}p{51mm}>{\\RaggedRight}p{39mm}p{11mm}>{\\RaggedRight}p{44mm}@{}}")
        out.append("\\toprule 术语 ID & 英文 & 中文 & 首现页 & 依据 \\\\ \\midrule\\endhead")
        out.append("\\bottomrule\\endfoot")
        for g in gl:
            out.append(f"{g['term_id']} & {g['en']} & {g['zh']} & {g.get('first_slide','')} & {{\\fontsize{{7.2}}{{8.6}}\\selectfont {esc_plain(g.get('short_basis',''))}}} \\\\")
        out.append("\\end{longtable}")
        out.append("\\normalsize")
    # ---- Appendix C: annotation index
    out.append("\\clearpage\\section*{附录 C\\quad 批注索引}")
    out.append("\\addcontentsline{toc}{section}{附录 C 批注索引}")
    summary = "\\quad ".join("%s %d" % (k, v) for k, v in bykind.items() if v)
    out.append("{\\small\\color{w06muted} 共 %d 条：%s。类别色：\\textcolor{nlayout}{排版}、\\textcolor{nsource}{原文疑点}、\\textcolor{nterm}{术语}、\\textcolor{nphysics}{物理}、\\textcolor{nmath}{数学}、\\textcolor{nhistory}{史实}、\\textcolor{nlink}{关联}。}" % (len(notes), summary))
    out.append("\\par\\vspace{1.5mm}")
    out.append("\\small\\setlength{\\tabcolsep}{4pt}")
    # 83 条批注原表最后 1 行单独溢到第 3 页（整页只有 N801）；行距略收紧即可收在 2 页。
    out.append("\\renewcommand{\\arraystretch}{1.08}%")
    # 编号/页/类别都是短固定宽；标题列由 52mm 放宽到 86mm 减少断行；锚点列显示 data 的规范锚点。
    # 类别用 \textcolor（不是 {\color ...} 分组），避免 p 列在着色组前产生空行、整格下坠一行。
    out.append("\\begin{longtable}{@{}p{14mm}p{7mm}>{\\RaggedRight}p{12mm}>{\\RaggedRight}p{86mm}>{\\RaggedRight}p{39mm}@{}}")
    out.append("\\toprule 编号 & 页 & 类别 & 标题 & 锚点 \\\\ \\midrule\\endhead")
    out.append("\\bottomrule\\endfoot")
    for n in notes:
        col = KIND_COLOR.get(n["kind"], "nlink")
        anchor = n.get("anchor") or n.get("block_id") or f"p.{n['slide']}"
        out.append("%s & %d & \\textcolor{%s}{%s} & %s & %s \\\\" % (n["id"].replace("W06-", ""), n["slide"], col, n["kind"], esc_plain(n["title"]), anchor))
    out.append("\\end{longtable}")
    out.append("\\renewcommand{\\arraystretch}{1.14}")
    out.append("\\normalsize")
    out.append("\\vfill{\\fontsize{8}{10}\\selectfont\\color{w06muted} 底本版权归原作者；本册只收重排的原文、译文、版式标注与批注，供研读与语料研究，非官方版本。}")
    (front / "appendix.tex").write_text("\n".join(out) + "\n", encoding="utf-8")


def main():
    blocks = [json.loads(l) for l in open(DATA / "w06_blocks.jsonl", encoding="utf-8") if l.strip()]
    notes = [json.loads(l) for l in open(DATA / "w06_annotations.jsonl", encoding="utf-8") if l.strip()]
    byslide = defaultdict(list); notes_by_slide = defaultdict(list)
    for b in blocks: byslide[b["slide"]].append(b)
    for n in notes: notes_by_slide[n["slide"]].append(n)
    # colors
    hexes = sorted(set(b["style"]["color"] for b in blocks if b["style"]["color"] != "mixed"))
    colors = OrderedDict()
    for i, h in enumerate(hexes):
        colors[h] = "w06c%02d" % i
    colors["mixed"] = "w06ink"
    (SRC / "generated_colors.tex").write_text(
        "% 自动生成：底本原文各文本色。\n" + "\n".join("\\definecolor{%s}{HTML}{%s}" % (v, h.upper()) for h, v in colors.items() if h != "mixed") + "\n",
        encoding="utf-8")
    bdir = SRC / "blocks"; bdir.mkdir(parents=True, exist_ok=True)
    for s in range(1, 49):
        bs = byslide.get(s, [])
        notes_s = notes_by_slide.get(s, [])
        out = []
        out.append("% 自动生成，勿手改：tools/build_tex.py ← data/w06_*.jsonl")
        out.append("\\clearpage")
        out.append("\\setcounter{sourcepage}{%d}" % s)
        out.append("\\phantomsection\\pdfbookmark[1]{p.%d %s}{W06S%02d}" % (s, re.sub(r"\$[^$]*\$", "", TITLES.get(str(s), "幻灯片")).replace("\\", ""), s))
        # slide heading
        out.append("\\noindent\\begin{minipage}[t]{15mm}\\vspace{0pt}{\\fontsize{26}{28}\\selectfont\\sffamily\\bfseries\\color{w06accent}%02d}\\end{minipage}%%" % s)
        out.append("\\begin{minipage}[t]{\\dimexpr\\textwidth-15mm\\relax}\\vspace{0.8mm}{\\large\\bfseries\\color{w06ink}%s}\\par{\\fontsize{7.5}{9}\\selectfont\\sffamily\\color{w06muted}W06-S%02d\\,\\textperiodcentered\\,版式标注中英对读语料}\\\\[-0.6mm]{\\color{w06rule}\\rule{\\linewidth}{0.55pt}}\\end{minipage}\\par" % (TITLES.get(str(s), ""), s))
        out.append("\\vspace{0.2mm}")
        for b in bs:
            out.append(render_block(b, colors))
        if notes_s:
            out.append("\\vspace{1.0mm}")
            out.append("\\noindent{\\sffamily\\bfseries\\color{w06accentdark} 批注}\\hfill{\\fontsize{7.5}{9}\\selectfont\\sffamily\\color{w06muted}本页 %d 条\\,\\textperiodcentered\\,全册 %d 条}\\par" % (len(notes_s), len(notes)))
            out.append("\\vspace{0.4mm}")
            for n in notes_s:
                col = KIND_COLOR.get(n["kind"], "nlink")
                # data/ 里每条批注已有规范锚点（W06-Snn-Bmm；整页级为 W06-Snn），此前误取不存在的 block_id，全部退化成 p.N。
                anchor = n.get("anchor") or n.get("block_id") or f"p.{n['slide']}"
                title = esc_plain(n["title"])
                text = esc_plain(n["text"].strip())
                basis = esc_plain(n["basis"].strip())
                out.append("\\begin{w06note}{%s}{x}" % col)
                out.append("{\\small\\bfseries\\color{%s}%s\\,\\textperiodcentered\\,%s}\\quad{\\small\\bfseries\\color{w06ink}%s}\\hfill{\\fontsize{6.8}{8}\\selectfont\\sffamily\\color{w06muted}%s\\,|\\,置信：%s}\\par" % (col, n["id"], n["kind"], title, anchor, CONF_ZH.get(n["confidence"], n["confidence"])))
                out.append("{\\small\\color{w06ink}%s}\\par" % text)
                out.append("{\\fontsize{7.4}{9}\\selectfont\\color{w06muted}依据：%s}\\par" % basis)
                out.append("\\end{w06note}")
        (bdir / f"s{s:02d}.tex").write_text("\n".join(out) + "\n", encoding="utf-8")
    main_tex = r"""% !TEX program = xelatex
% W06 · Witten Strings 2006 Beijing · 版式标注中英对读语料
% 自动主控（由 tools/build_tex.py 生成；手改请改 tools/build_tex.py / 源码/front/*.tex）
\documentclass[11pt,a4paper,fontset=windows]{ctexart}
\input{preamble}
\input{generated_colors}
\begin{document}
\input{front/cover}
\pagenumbering{roman}
\setcounter{page}{2}
\input{front/preface}
\clearpage
\pagenumbering{arabic}
\setcounter{sourcepage}{1}
""" + "\n".join("\\input{blocks/s%02d}" % s for s in range(1, 49)) + r"""
\clearpage
\input{front/appendix}
\end{document}
"""
    (SRC / "main.tex").write_text(main_tex, encoding="utf-8")
    make_appendix(blocks, notes)
    print(f"[OK] wrote {len(blocks)} blocks in 48 files; notes={len(notes)}; colors={len(colors)}")


if __name__ == "__main__":
    main()
