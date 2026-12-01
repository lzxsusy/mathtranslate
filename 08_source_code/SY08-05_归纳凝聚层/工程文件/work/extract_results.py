# -*- coding: utf-8 -*-
"""从 源码/sections/*.tex 抽出全部带编号的陈述（定理/定义/命题/引理/推论/注…），
生成 工程文件/work/results.tsv（编号 类型 文件 底本页 标题首句）。

用法（工程根目录）：
    python 工程文件/work/extract_results.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SEC = os.path.join(ROOT, "源码", "sections")
OUT = os.path.join(HERE, "results.tsv")

ENVS = ["theorem", "proposition", "lemma", "corollary", "definition", "remark",
        "example", "construction", "conjecture", "notation", "claim", "exercise", "question"]

RE = re.compile(r"\\begin\{(%s)\}\[([0-9]+(?:\.[0-9]+)+)\](.*?)\\end\{\1\}" % "|".join(ENVS), re.S)
RE_PAGE = re.compile(r"^%\s*p(\d+)\s*$", re.M)

ORDER = ["s01_intro", "s02_sec1", "s03_sec2", "s04_sec3a", "s05_sec3b", "s06_sec4",
         "s07_sec5a", "s08_sec5b", "s09_sec6", "s10_sec7a", "s11_sec7b", "s12_sec8",
         "s13_sec9", "s14_sec10a", "s15_sec10b", "s16_sec11"]


MACROS = {
    "IndCoh": "IndCoh", "QCoh": "QCoh", "Coh": "Coh", "Perf": "Perf",
    "DGCatcont": "DGCat_cont", "DGCat": "DGCat", "OO": "O",
    "Spec": "Spec", "Sym": "Sym", "Maps": "Maps", "Hom": "Hom", "Ext": "Ext",
    "Tor": "Tor", "into": "↪", "ot": "←", "push": "*", "pull": "!", "bang": "!",
    "op": "op", "cl": "cl", "id": "id", "iso": "≃", "adj": "⊣", "Too": "⇒",
    "otimes": "⊗", "Z": "Z", "Q": "Q", "C": "C", "R": "R",
    "F": "F", "G": "G", "A": "A", "B": "B", "E": "E", "K": "K",
    # 关系与运算符号：保留语义，避免首句变成一串粘连的词
    "subset": "⊂", "subseteq": "⊆", "supset": "⊃", "to": "→", "rightarrow": "→",
    "longrightarrow": "⟶", "leftarrow": "←", "hookrightarrow": "↪",
    "simeq": "≃", "cong": "≅", "approx": "≈", "ge": "≥", "geq": "≥",
    "le": "≤", "leq": "≤", "neq": "≠", "in": "∈", "notin": "∉",
    "oplus": "⊕", "otimes": "⊗", "times": "×", "cdot": "·", "pm": "±",
    "colon": ":", "circ": "∘", "infty": "∞", "infty-": "∞-",
    "varnothing": "∅", "emptyset": "∅", "pi": "π", "varphi": "φ", "phi": "φ",
    "a": "a", "b": "b", "c": "c", "d": "d", "e": "e", "f": "f", "g": "g",
    "h": "h", "i": "i", "j": "j", "k": "k", "l": "l", "m": "m", "n": "n",
    "o": "o", "p": "p", "q": "q", "r": "r", "s": "s", "t": "t", "u": "u",
    "v": "v", "w": "w", "x": "x", "y": "y", "z": "z",
    # 希腊字母与常见记号
    "Psi": "Ψ", "psi": "ψ", "Phi": "Φ", "phi": "φ", "Eta": "H", "eta": "η",
    "Sigma": "Σ", "sigma": "σ", "Delta": "Δ", "delta": "δ", "Gamma": "Γ",
    "gamma": "γ", "Lambda": "Λ", "lambda": "λ", "Omega": "Ω", "omega": "ω",
    "Xi": "Ξ", "xi": "ξ", "alpha": "α", "beta": "β", "epsilon": "ε",
    "varepsilon": "ε", "zeta": "ζ", "theta": "θ", "kappa": "κ", "mu": "μ",
    "nu": "ν", "rho": "ρ", "tau": "τ", "chi": "χ", "Upsilon": "Υ",
    "text": "", "mathrm": "", "operatorname": "", "mathcal": "", "mathbf": "",
    "underset": "", "overset": "", "left": "", "right": "", "big": "",
    "quad": " ", "qquad": " ", "noindent": "", "emph": "", "textit": "",
    "textbf": "", "textsc": "", "term": "", "width": "",
}
for _c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    MACROS["c" + _c] = _c


def clean(s):
    s = re.sub(r"\\begin\{(equation|align|gather|tikzcd)\*?\}.*?\\end\{\1\*?\}", " ", s, flags=re.S)
    s = re.sub(r"\\(sub)*section\{[^}]*\}", " ", s)
    s = re.sub(r"\\(label|index)\{[^}]*\}", "", s)
    s = re.sub(r"\\[A-Za-z]+", lambda m: MACROS.get(m.group(0)[1:], ""), s)
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def main():
    rows = []
    for name in ORDER:
        path = os.path.join(SEC, name + ".tex")
        if not os.path.exists(path):
            continue
        text = open(path, encoding="utf-8").read()
        # 预先算好每个位置所处的底本页（用 % pNNN 注释定位）
        marks = [(m.start(), int(m.group(1))) for m in RE_PAGE.finditer(text)]
        for m in RE.finditer(text):
            pos = m.start()
            page = "?"
            for p, pn in marks:
                if p <= pos:
                    page = pn
                else:
                    break
            body = clean(m.group(3))
            rows.append((m.group(2), m.group(1), name, "p%s" % page, body[:70]))
    rows.sort(key=lambda r: [int(x) for x in r[0].split(".")])
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("编号\t类型\t文件\t底本页\t内容首句\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    from collections import Counter
    c = Counter(r[1] for r in rows)
    print("共 %d 条 → %s" % (len(rows), OUT))
    print("  " + "  ".join("%s %d" % (k, v) for k, v in c.most_common()))


if __name__ == "__main__":
    main()
