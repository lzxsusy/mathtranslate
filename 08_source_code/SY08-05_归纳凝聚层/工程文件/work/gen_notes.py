#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""汇总全书译注 / 勘误 / 本节要点，生成 资料卡/../deliverable/译注汇总.md。

用法：python work/gen_notes.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent   # 工程文件/
PROJ = ROOT.parent
SEC = PROJ / "源码" / "sections"
OUT = PROJ / "deliverable" / "译注汇总.md"

# 文件 -> 章节名（用于汇总时分组），顺序即阅读顺序
ORDER = [
    ("s00_translator_note.tex", "译者说明"),
    ("s01_intro.tex", "§0 引言"),
    ("s02_sec1.tex", "§1 归纳凝聚层"),
    ("s03_sec2.tex", "§2 非诺特情形"),
    ("s04_sec3a.tex", "§3.1–3.3 基本函子性"),
    ("s05_sec3b.tex", "§3.4–3.6 基本函子性（续）"),
    ("s06_sec4.tex", "§4 从 QCoh 继承的性质"),
    ("s07_sec5a.tex", "§5.1–5.4 对应与 !-拉回"),
    ("s08_sec5b.tex", "§5.5–5.7 对应与 !-拉回（续）"),
    ("s09_sec6.tex", "§6 定理 5.2.2 的证明"),
    ("s10_sec7a.tex", "§7.1–7.4 最终余连接、Gorenstein"),
    ("s11_sec7b.tex", "§7.5–7.6 最终余连接、Gorenstein（续）"),
    ("s12_sec8.tex", "§8 下降"),
    ("s13_sec9.tex", "§9 Serre 对偶"),
    ("s14_sec10a.tex", "§10.1–10.5 预叠上的 IndCoh"),
    ("s15_sec10b.tex", "§10.6–10.7 预叠上的 IndCoh（续）"),
    ("s16_sec11.tex", "§11 Artin 叠上的 IndCoh"),
    ("s19_refs.tex", "参考文献"),
]

ENV = re.compile(
    r"\\begin\{(yizhu|kanwu|keytakeaways)\}(?:\[(?P<title>[^\]]*)\])?(?P<body>.*?)\\end\{\1\}",
    re.S,
)


def clean(tex: str) -> str:
    """把 LaTeX 片段变成可读的 Markdown 纯文本（保守：只处理常见宏，不追求完美）。"""
    s = tex
    s = re.sub(r"%[^\n]*", "", s)                      # 注释
    s = re.sub(r"\\(?:IndCoh|QCoh|Coh|Perf|Vect|DGCat)\b", lambda m: m.group(0)[1:], s)
    for a, b in [
        (r"\\cF", "F"), (r"\\cG", "G"), (r"\\cO", "O"), (r"\\cX", "X"), (r"\\cY", "Y"),
        (r"\\cN", "N"), (r"\\cC", "C"), (r"\\cA", "A"), (r"\\cB", "B"),
        (r"\\oO", "O"), (r"\\oo", "o"), (r"\\ZZ", "ℤ"), (r"\\QQ", "ℚ"), (r"\\CC", "ℂ"),
        (r"\\RR", "ℝ"), (r"\\NN", "ℕ"), (r"\\ot", "⊗"), (r"\\To", "→"), (r"\\too", "→"),
        (r"\\into", "↪"), (r"\\iso", "≃"), (r"\\dep", "⇄"), (r"\\depR", "⇄"),
        (r"\\subset", "⊂"), (r"\\in", "∈"), (r"\\times", "×"), (r"\\circ", "∘"),
        (r"\\simeq", "≃"), (r"\\cong", "≅"), (r"\\to\b", "→"), (r"\\mapsto", "↦"),
        (r"\\omega", "ω"), (r"\\Psi", "Ψ"), (r"\\Xi", "Ξ"), (r"\\Upsilon", "Υ"),
        (r"\\eta", "η"), (r"\\mu", "μ"), (r"\\epsilon", "ε"), (r"\\pi", "π"),
        (r"\\phi", "φ"), (r"\\psi", "ψ"), (r"\\tau", "τ"), (r"\\kappa", "κ"),
        (r"\\admon", "!"), (r"\\bang", "!"), (r"\\push", "*"), (r"\\pull", "!"),
    ]:
        s = re.sub(a, lambda _m, _b=b: _b, s)
    s = re.sub(r"\\term\*?\{([^{}]*)\}\{[^{}]*\}", r"\1", s)
    s = re.sub(r"\\term\*?\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\emph\{([^{}]*)\}", r"*\1*", s)
    s = re.sub(r"\\textbf\{([^{}]*)\}", r"**\1**", s)
    s = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?", "", s)  # 其余宏
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\$(.+?)\$", r"$\1$", s, flags=re.S)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    chunks, n_y, n_k, n_t = [], 0, 0, 0
    for fn, label in ORDER:
        p = SEC / fn
        text = p.read_text(encoding="utf-8")
        head = re.match(r"^% (?:覆盖底本|.*?)(p[\d–\-]+.*?)$", text, re.M)
        rows = []
        for m in ENV.finditer(text):
            kind, title, body = m.group(1), m.group("title"), m.group("body")
            if kind == "yizhu":
                n_y += 1
                tag = "译注"
            elif kind == "kanwu":
                n_k += 1
                tag = "勘误"
            else:
                n_t += 1
                tag = "本节要点"
            title = clean((title or "").strip()) if title else ""
            rows.append(f"#### {tag}{('：' + title) if title else ''}\n\n{clean(body)}\n")
        if rows:
            chunks.append(f"## {label}\n\n*（源文件 `源码/sections/{fn}`）*\n\n" + "\n".join(rows))

    header = f"""# 译注汇总

本文件由 `工程文件/work/gen_notes.py` 从 `源码/sections/*.tex` 自动抽取，共 {n_y} 条译注、{n_k} 条勘误、{n_t} 处本节要点。
四类方框的用途与格式见 `工程文件/STYLE_GUIDE.md`；每条译注末句的 `[来源：…]` 给出 A/B/I 级别与定位。

- **译注**（橙色）：补充背景、解释术语、指出与相邻文献的对应关系。
- **勘误**（红色）：底本的印刷错误，正文照原文排版，框内说明应读作什么。
- **本节要点**（蓝色）：每小节末的三五句话总结。

全书勘误的汇总表另见 `资料卡/04-术语文献勘误.md` 第三节。

---
"""
    OUT.write_text(header + "\n".join(chunks) + "\n", encoding="utf-8")
    print(f"[ok] {n_y} yizhu / {n_k} kanwu / {n_t} keytakeaways -> {OUT}")


if __name__ == "__main__":
    main()
