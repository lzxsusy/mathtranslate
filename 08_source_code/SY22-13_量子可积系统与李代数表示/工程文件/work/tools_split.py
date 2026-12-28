# -*- coding: utf-8 -*-
r"""SY22-13：把 hep-th/9311132v1 的 amsppt（amstex 2.1）底本规范成可译的 LaTeX 派生源。

只做显示层／结构层的等价规范化，数学逐字照源（L4，不入库）：
  * 去掉 amsppt 导言与 \\def 宏（改由主前导区以同义 \\newcommand 提供）；保留原始 arxiv_src/9311132.tex 只读；
  * \\centerline{\\bf Introduction} / \\centerline{\\bf Acknowledgements} → \\section*；
    \\heading{...}...\\endheading / 编号 \\centerline → \\section（节号由 article 自动给 1..5）；
  * \\proclaim{Proposition 1.1} ... \\endproclaim → proposition 环境；Theorem→theorem、
    Corollary→corollary、Lemma→lemma、无编号 Definition→definition。定理类共用一个按节编号的
    计数器，复现底本编号 1.1/1.2/2.1/2.2/2.3/...；加 \\label 供对照（不改编号）；
  * 单独的 Lemma 2.3（\\bf 标题）、Remark（\\bf 标题）→ lemma / remark 环境；
  * \\demo{Proof} ... \\enddemo → proof 环境；去 Q.E.D. 与 \\blacksquare（proof 环境自带证毕符）；
  * $$...\\tag N$$ → equation + \\tag{N}\\label{eq:N}；含 \\gather...\\endgather 的 → gather + 同 label；
  * \\Bbb → \\mathbb；\\cite{*} → 字面 [*]（e-print 原样，参考文献表无对应条目）；
    \\cite{EK, Proposition 4.2} → \\cite{EK}, Proposition 4.2（第二个参数不是引文键）。
数学内容、上下标、符号一律不动。原始源与 PDF 均 L4、被 .gitignore 排除。

用法：python 工程文件/work/tools_split.py
"""
import io
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
RAW = os.path.join(ROOT, "arxiv_src", "9311132.tex")
OUT = os.path.join(WORK, "src_chunks")

# 分块按原始 9311132.tex 行号（1 起，含两端）；from/to 为底本 PDF 页（印刷页=PDF 物理页）。
CHUNKS = [
    dict(id="ch01", a=47, b=122, p1=1, p2=2, title="引论与致谢：Calogero–Sutherland 模型、量子积分、主要结果"),
    dict(id="ch02", a=125, b=226, p1=2, p2=3, title="§1 上：Sutherland 算子、Verma 模、V_mu、命题 1.1、定理 1.2"),
    dict(id="ch03", a=227, b=425, p1=3, p2=5, title="§1 下：定理 1.2 的证明（符号演算至式 (1.22)）"),
    dict(id="ch04", a=427, b=503, p1=5, p2=6, title="§2 上：量子积分的构造、命题 2.1–2.2"),
    dict(id="ch05", a=505, b=552, p1=6, p2=7, title="§2：命题 2.2 的证明（内含引理 2.3 的陈述与证明）"),
    dict(id="ch06", a=554, b=678, p1=7, p2=8, title="§2 下：Casimir 元与 L_j、命题 2.4–2.5、注（Frenkel 1976）"),
    dict(id="ch07", a=680, b=910, p1=8, p2=11, title="§3 上：仿射李代数、求值模、顶点算子、关联函数、正则表达式、定义；§4 标题"),
    dict(id="ch08", a=911, b=1024, p1=11, p2=13, title="§4 上：定理 4.1（L_Y(k) 的存在）及其证明"),
    dict(id="ch09", a=1025, b=1136, p1=13, p2=14, title="§4 下：定理 4.2、映射 chi、引理 4.3、定理 4.4"),
    dict(id="ch10", a=1138, b=1218, p1=15, p2=16, title="§5 上：Sugawara 算子、定理 5.1、推论 5.2 及证明"),
    dict(id="ch11", a=1219, b=1274, p1=16, p2=16, title="§5 下：定理 5.3 与 5.4、椭圆情形的完全可积性证明"),
]

# 精确的标题行替换（规范化源仍用英文标题；译文用对应中文）。
HEAD_REPL = [
    ("\\centerline{\\bf Introduction}", "\\section*{Introduction}"),
    ("\\centerline{\\bf Acknowledgements} ", "\\section*{Acknowledgements}\n\n"),
    ("\\heading{\\bf 1. Diagonalization of the Sutherland operator}\\endheading",
     "\\section{Diagonalization of the Sutherland operator}"),
    ("\\centerline{\\bf 2. Quantum integrals of the Sutherland\noperator}",
     "\\section{Quantum integrals of the Sutherland operator}"),
    ("\\heading\n{\\bf 3. Affine Lie algebras, vertex operators, correlation functions,\nand regular expressions}\n\\endheading",
     "\\section{Affine Lie algebras, vertex operators, correlation functions, and regular expressions}"),
    ("\\heading\n{\\bf 4. The mapping $\\chi$}\n\\endheading",
     "\\section{The mapping $\\chi$}"),
    ("\\heading\n{\\bf 5. Sugawara operators and the integrability theorem}\n\\endheading",
     "\\section{Sugawara operators and the integrability theorem}"),
]

ENV_MAP = {"Proposition": "proposition", "Theorem": "theorem", "Corollary": "corollary",
           "Lemma": "lemma", "Definition": "definition"}
ABBR = {"proposition": "prop", "theorem": "thm", "corollary": "cor", "lemma": "lem", "definition": "def"}


def replace_proclaims(text, cid):
    """\\proclaim{...} ... \\endproclaim → 环境；同一节内共用编号计数器（靠 section 自动）。"""
    stack = []

    def repl(m):
        if m.group(0).startswith("\\endproclaim"):
            if not stack:
                raise ValueError("%s: unbalanced \\endproclaim" % cid)
            return "\\end{%s}" % stack.pop()
        inner = m.group(1).strip()
        mm = re.match(r"^(Proposition|Theorem|Corollary|Lemma|Definition)(?:\s+([0-9]+(?:\.[0-9]+)*))?$", inner)
        if not mm:
            raise ValueError("%s: unknown proclaim: %r" % (cid, inner))
        env = ENV_MAP[mm.group(1)]
        num = mm.group(2)
        if num is None and env != "definition":
            raise ValueError("%s: numbered env without number: %r" % (cid, inner))
        stack.append(env)
        lab = ("\\label{%s:%s}" % (ABBR[env], num)) if num else "\\label{def:regular}"
        return "\\begin{%s}%s" % (env, lab)

    out = re.sub(r"\\proclaim\s*\{([^{}]*)\}|\\endproclaim", repl, text)
    if stack:
        raise ValueError("%s: unclosed proclaim envs: %s" % (cid, stack))
    return out


def convert_display(m):
    body = m.group(1).strip()
    isgather = body.startswith("\\gather")
    if isgather:
        body = re.sub(r"^\\gather\s*", "", body)
        body = re.sub(r"\s*\\endgather\s*$", "", body).strip()
    if "$$" in body or "\\gather" in body or "\\endgather" in body:
        raise ValueError("nested/leftover gather in display: %r" % body[:80])
    mt = re.search(r"\\tag\s*\{?([0-9A-Za-z.]+)\}?", body)
    if not mt:
        raise ValueError("display without tag: %r" % body[:80])
    num = mt.group(1)
    body = re.sub(r"\\tag\s*\{?([0-9A-Za-z.]+)\}?",
                  lambda z: "\\tag{%s}\\label{eq:%s}" % (z.group(1), z.group(1)), body, count=1)
    env = "gather" if isgather else "equation"
    return "\n\\begin{%s}\n%s\n\\end{%s}\n" % (env, body.strip(), env)


def normalize(a, b, cid):
    lines = io.open(RAW, encoding="utf-8").read().splitlines()
    s = "\n".join(lines[a - 1:b]).strip("\n")

    # 1) 标题
    hit = 0
    for old, new in HEAD_REPL:
        if old in s:
            s = s.replace(old, new)
            hit += 1
    # 2) 去掉垂直间距命令
    s = re.sub(r"(?m)^\\vskip[^\n]*\n?", "", s)
    # 3) proclaim → 定理环境
    s = replace_proclaims(s, cid)
    # 4) 单独的 Lemma 2.3 与 Remark（原文不是 \proclaim）
    if cid == "ch05":
        assert "{\\bf Lemma 2.3. }" in s
        s = s.replace("{\\bf Lemma 2.3. }", "\\begin{lemma}\\label{lem:2.3}\n", 1)
        assert "{\\it Proof. }" in s
        # 原文的引理 2.3 嵌在命题 2.2 的同一个 proof 里（同一 \enddemo），
        # 故此处只收束 lemma，\"Proof.\" 保留为斜体小标题，proof 环境仍由外层 \demo 起、\enddemo 止。
        s = s.replace("{\\it Proof. }", "\\end{lemma}\n\n\\textit{Proof.}\n", 1)
    if cid == "ch06":
        assert "{\\bf Remark.}" in s
        s = s.replace("{\\bf Remark.}", "\\begin{remark}\\label{rem:frenkel1976}\n", 1)
    # 5) proof：\demo{Proof} → \begin{proof}；\enddemo → \end{proof}；去 Q.E.D. 与 ■
    s = re.sub(r"\\demo\s*\{\s*Proof\s*\}\s*\.?\s*", "\\\\begin{proof}\n", s)
    s = s.replace(" Q.E.D.", "")
    s = s.replace("$\\blacksquare$", "")
    s = s.replace("\\enddemo", "\\end{proof}")
    if cid == "ch06":
        s = s.rstrip() + "\n\\end{remark}\n"
    # 6) 引用规范化
    s = s.replace("\\cite{*}", "[*]")
    s = s.replace("\\cite{EK, Proposition 4.2}", "\\cite{EK}, Proposition 4.2")
    # 7) Bbb → mathbb
    s = s.replace("\\Bbb", "\\mathbb")
    # 8) 行间公式
    s = re.sub(r"\$\$(.*?)\$\$", convert_display, s, flags=re.S)
    # 9) 清理多余空行
    s = re.sub(r"[ \t]+\n", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s).strip("\n") + "\n"
    return s, hit


def main():
    os.makedirs(OUT, exist_ok=True)
    plan = []
    tot_disp = 0
    for c in CHUNKS:
        cid = c["id"]
        s, hit = normalize(c["a"], c["b"], cid)
        comment = "%% %s  orig lines %d-%d  PDF p%d-%d\n" % (cid, c["a"], c["b"], c["p1"], c["p2"])
        p = os.path.join(OUT, cid + "_src.tex")
        io.open(p, "w", encoding="utf-8", newline="\n").write(comment + s)
        nd = s.count("\\begin{equation}") + s.count("\\begin{gather}")
        tot_disp += nd
        plan.append(dict(id=cid, **{"from": c["p1"], "to": c["p2"]}, title=c["title"],
                         src_lines=[c["a"], c["b"]],
                         tokens=int(len(s) * 0.42)))
        print("%s lines %d-%d chars=%d displays=%d headchg=%d" % (cid, c["a"], c["b"], len(s), nd, hit))
    io.open(os.path.join(WORK, "chunks.json"), "w", encoding="utf-8", newline="\n").write(
        json.dumps(plan, ensure_ascii=False, indent=1) + "\n")
    print("chunks:", len(plan), "displays:", tot_disp)


if __name__ == "__main__":
    main()
