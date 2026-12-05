# -*- coding: utf-8 -*-
"""SY02-98 施工脚本：切分 ssbim.tex 为 13 个 chunk + 拼 源码/main.tex。

用法:
  python tools_build_main.py --split     # 切 chunk（已存在的不覆盖）
  python tools_build_main.py --build     # 拼 main.tex
  python tools_build_main.py --stats     # 统计
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "source", "tex", "ssbim.tex")
OUT = os.path.join(ROOT, "源码")
CHUNKS = os.path.join(OUT, "chunks")
ORIG = os.path.join(OUT, "源文")

CHUNK_RANGES = [
    ("c01", 219, 443),    # §1 引言 前半（Soergel 双模、Schur algebroid、主定理 1/2/4）
    ("c02", 444, 743),    # §1 引言 后半（分类概览、结构）+ §2.1 Coxeter 群
    ("c03", 744, 1068),   # §2.2 Hecke 代数 + §2.3 Schur algebroid
    ("c04", 1069, 1290),  # §3 双模与同态 + §4.1 反射忠实表示 + §4.2 奇异标准模
    ("c05", 1291, 1600),  # §4.3 扩大正则函数 + §4.4 标准模与标量扩张
    ("c06", 1601, 1938),  # §4.5 支撑 + §5 等变 Schubert 演算
    ("c07", 1939, 2199),  # §6.1 nabla 旗与平移
    ("c08", 2200, 2407),  # §6.2 消没与分裂
    ("c09", 2408, 2640),  # §6.3 delta 旗与对偶
    ("c10", 2641, 2899),  # §7.1 Bott–Samelson + §7.2 同态 + §7.3 局部结果
    ("c11", 2900, 3142),  # §7.3 续 + §7.4 一般同态公式与分类
    ("c12", 3143, 3421),  # §7.4 续 + §7.5 特征标 + 致谢 + 参考文献
    ("c13", 3422, 3697),  # 勘误（Erratum）
]

THM_NAMES = {
    "Theorem": "定理", "Lemma": "引理", "Proposition": "命题", "Corollary": "推论",
    "Definition": "定义", "Remark": "注记", "Example": "例", "Claim": "断言",
    "Notation": "记号", "Conjecture": "猜想", "Fact": "事实", "Question": "问题",
    "Definition/Proposition": "定义/命题",
}

CTEX = r"""
% ===== 数译工程统一注入（ctex 中文化 + 版式修补）=====
\usepackage{xcolor}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\setlength{\emergencystretch}{8em}
\tolerance=5000
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!50!black}{【译注】#1}}}
\makeatletter
\AtBeginDocument{%
  \renewcommand{\uppercasenonmath}[1]{}%
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\abstractname}{摘要}%
  \renewcommand{\refname}{参考文献}%
  \def\@setdate{日期：\@date。}%
}
\makeatother
"""

FRONT = r"""
\begin{document}

\frenchspacing

\title{奇异 Soergel 双模}

\author{Ben Elias \quad Geordie Williamson}

\date{译自 arXiv:1010.1283v3（2024 年 1 月 2 日）\\
原载 \emph{Int. Math. Res. Not. IMRN} 2013, no. 20, 4555--4632}

\begin{abstract}
本文定义并研究奇异 Soergel 双模范畴，它是 Soergel 双模的一类自然的推广。
我们分类了不可分解的奇异 Soergel 双模，并由此推出：奇异 Soergel 双模
2-范畴的 split Grothendieck 群同构于 Schur 代数胚。我们还证明：
特征零域上关于不可分解 Soergel 双模特征标的 Soergel 猜想，
蕴含奇异 Soergel 双模特征标的类似猜想。
\end{abstract}

\maketitle

\setcounter{tocdepth}{2}
\tableofcontents

"""


def read_tex(path):
    raw = open(path, "rb").read()
    try:
        t = raw.decode("utf-8")
    except UnicodeDecodeError:
        t = raw.decode("latin1")
    return t.replace("\r\n", "\n").replace("\r", "\n")


def strip_excise(txt):
    """删除 \\excise{...}（花括号配对，不排版死代码）。"""
    out = []
    i = 0
    while True:
        j = txt.find("\\excise{", i)
        if j < 0:
            out.append(txt[i:])
            break
        out.append(txt[i:j])
        k = j + len("\\excise{")
        depth = 1
        while k < len(txt) and depth:
            c = txt[k]
            if c == "\\":
                k += 2
                continue
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            k += 1
        i = k
    return "".join(out)


def localize(pre):
    def repl(m):
        head, name, tail = m.group(1), m.group(2).strip(), m.group(3)
        return head + THM_NAMES.get(name, name) + tail
    return re.sub(r"(\\newtheorem\*?\{[^}]*\}(?:\[[^\]]*\])?\{)([^}]*)(\})", repl, pre)


def prelude():
    lines = read_tex(SRC).split("\n")
    idx = next(i for i, l in enumerate(lines) if l.startswith("\\begin{document}"))
    pre = "\n".join(lines[:idx])
    assert "\\documentclass" in pre and "\\begin{document}" not in pre
    pre = localize(pre)
    # 在 \documentclass 之后注入 ctex
    k = pre.index("\n", pre.index("\\documentclass")) + 1
    return pre[:k] + CTEX + pre[k:]


def do_split():
    os.makedirs(CHUNKS, exist_ok=True)
    os.makedirs(ORIG, exist_ok=True)
    lines = read_tex(SRC).split("\n")
    for cid, a, b in CHUNK_RANGES:
        seg = "\n".join(lines[a - 1:b]).rstrip() + "\n"
        seg = strip_excise(seg)
        if cid == "c13":
            seg = seg.replace("\\maketitle", "").replace("\\end{document}", "")
        # 结构自检
        for env in set(re.findall(r"\\begin\{([A-Za-z*]+)\}", seg)):
            nb = len(re.findall(r"\\begin\{" + re.escape(env) + r"\}", seg))
            ne = len(re.findall(r"\\end\{" + re.escape(env) + r"\}", seg))
            assert nb == ne, (cid, env, nb, ne)
        assert "\\begin{document}" not in seg and "\\end{document}" not in seg, cid
        op = os.path.join(ORIG, cid + ".tex")
        open(op, "w", encoding="utf-8", newline="\n").write(seg)
        dst = os.path.join(CHUNKS, cid + ".tex")
        if os.path.exists(dst):
            print("[skip]", cid)
        else:
            open(dst, "w", encoding="utf-8", newline="\n").write(seg)
            print("[split]", cid, "L%d-%d" % (a, b), len(seg), "chars")


def do_build():
    body = "".join("\\input{chunks/%s}\n" % cid for cid, _, _ in CHUNK_RANGES)
    doc = prelude() + FRONT + body + "\n\\end{document}\n"
    open(os.path.join(OUT, "main.tex"), "w", encoding="utf-8", newline="\n").write(doc)
    print("[build] 源码/main.tex", len(doc), "chars")
    # 参考文献说明
    print("[note] chunk c12 含第一份 thebibliography，c13 含勘误附的参考文献")


def do_stats():
    total = 0
    for cid, _, _ in CHUNK_RANGES:
        p = os.path.join(CHUNKS, cid + ".tex")
        t = open(p, encoding="utf-8").read()
        cjk = len(re.findall(r"[\u4e00-\u9fff]", t))
        total += cjk
        print(cid, len(t.split("\n")), "行", cjk, "汉字", len(t), "字符")
    print("合计汉字", total)


if __name__ == "__main__":
    if "--split" in sys.argv:
        do_split()
    elif "--build" in sys.argv:
        do_build()
    elif "--stats" in sys.argv:
        do_stats()
    else:
        print(__doc__)
