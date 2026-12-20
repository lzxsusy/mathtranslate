#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble the 2026-12-20 daily verification records.

Lead-side notes: every issue's card_says was checked against the raw card JSON,
and every evidence quote was checked against the cited primary text.  This
script only writes records.jsonl; it never touches datasets/**.
"""
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
DATE = "2026-12-20"
OUT = os.path.join(ROOT, "11_card_audit", "daily_verify", DATE)
SAMPLE = json.load(open(os.path.join(OUT, "sample.json"), encoding="utf-8"))


def raw_card(path):
    return open(os.path.join(ROOT, path), encoding="utf-8").read()


def raw_piece(path, literal):
    """Return a substring as it literally occurs in the raw card JSON.

    The validator compares a decoded record string with whitespace removed
    from the *raw* JSON text.  Thus LaTeX-bearing card_says must retain the
    raw JSON double backslashes, which this helper obtains without guesswork.
    """
    raw = raw_card(path)
    assert literal in raw, (path, literal)
    return literal


def issue(severity, aspect, field, card_says, problem, should_be, evidence):
    return dict(severity=severity, aspect=aspect, field=field, card_says=card_says,
                problem=problem, should_be=should_be, evidence=evidence)


ISSUES = {i: [] for i in range(1, 21)}


# ---------------------------------------------------------------------------
# 2. Kontsevich--Soibelman -- explicit A-infinity equation has wrong ranges
# ---------------------------------------------------------------------------
p2 = "datasets/kshms/cards/concepts/dfn-07-nonunital-a-inf-pre-category.json"
ISSUES[2].append(issue(
    "critical", "formula", "formulas[2]",
    raw_piece(p2, r"\\sum_{i+j=n+1}\\sum_{0\\le l\\le i}\\epsilon(l,j)"),
    "显式 A∞ 关系式的求和指标与内层上界错一位。卡定义 d) 明定 m_n:⊗_{0≤i≤n−1}Hom(X_i,X_{i+1})→Hom(X_0,X_n)[2−n] 取 n 个输入，但按卡式 i+j=n+1、0≤l≤i：m_j 吃掉 j 个变量后，留给外层 m_i 的实参有 l 个（a_0…a_{l−1}）+1个内层结果+（n−l−j+1）个高端变量 = n−j+2 = i+1 个，不是 m_i 所需的 i 个。取总输入 n=0（唯一变量 a_0）时 i+j=1 只有 m_0 或 m_1(m_0)，得不到 m_1(m_1(a_0))=0；取 n=1 得 m_1(m_1(a_0),a_1) 等二元实参，定义域不匹配。卡虽已把内层末下标改为 a_{l+j−1}，仍沿用原作者 arXiv e-print 第1407-1408行的同一范围笔误；定义式作为形式化起点是错的。",
    "把外层指标上移并同步改求和范围：$\\sum_{i+j=n+2}\\sum_{0\\le l\\le i-1}\\epsilon(l,j)\\,m_i(a_0,\\dots,a_{l-1},m_j(a_l,\\dots,a_{l+j-1}),a_{l+j},\\dots,a_n)=0$（n≥0）。这样 n=0 唯一项 m_1(m_1(a_0))=0；n=1 给 m_1m_2、m_2(m_1⊗id)、m_2(id⊗m_1) 三项正确关系。ε(l,j) 的公式保持不变。",
    [
        {"kind": "arxiv_tex", "ref": "Kontsevich–Soibelman arXiv:math/0011041v2 e-print mirror-final-2.tex:1403（m_n 的元数；本地 %TEMP%\\dv1220_kshms_src\\mirror-final-2.tex）",
         "quote": "It is uniquely determined by its ``Taylor coefficients''\n$m_n:A^{\\otimes n}\\to A[2-n], n\\ge 1$."},
        {"kind": "arxiv_tex", "ref": "同上 mirror-final-2.tex:1407-1411（作者 e-print 本身的范围笔误；下一条为其自述推论）",
         "quote": "$$\\sum_{i+j=n+1}\\sum_{0\\le l\\le i}\\epsilon(l,j)\nm_i(a_0,...,a_{l-1},m_j(a_l,...,a_{l+j-1}),a_{l+j},...,a_n)=0$$\nwhere $a_m\\in A$, and $\\epsilon(l,j)=\n(-1)^{j\\sum_{0\\le s\\le l-1}deg(a_s)+l(j-1)+j(i-1)}$.\nIn particular, $m_1^2=0$."},
        {"kind": "pdf", "ref": "datasets/_audit/third_party_2026-11-26/tmp/sources/kshms.pdf PDF/印刷p.25 定义7 d)",
         "quote": "mn : ⊗0≤i≤n−1Hom(Xi, Xi+1) →\nHom(X0, Xn)[2 −\nn]."},
    ],
))


# ---------------------------------------------------------------------------
# 6. Fargues -- two substantive formula defects (one inherited from arXiv v1)
# ---------------------------------------------------------------------------
p6 = "datasets/sy02-29/cards/concepts/cartier-divisor-from-untilt.json"
ISSUES[6].append(issue(
    "critical", "formula", "formulas[1]",
    raw_piece(p6, r"\\varphi(\\Pi^+(\\xi))=\\frac{\\xi}{\\pi}\\,\\Pi^+(\\xi)"),
    "函数方程的因子取了倒数。按同页定义 Π⁺(ξ)=∏_{n≥0}φⁿ(ξ)/π，且 φ(π)=π、φ(a)=a^q，故 φ(Π⁺)=∏_{n≥1}φⁿ(ξ)/π=(π/ξ)Π⁺。ξ=π−a 不是单位，不能把 π/ξ 消成 ξ/π。arXiv:1602.00999v1 的 TeX 第1146行和 PDF p.15 本身也印成 ξ/π；这是源自带排印/推导错误，卡片逐字继承。形式化不能原样采用。",
    "\\varphi(\\Pi^+(\\xi))=\\frac{\\pi}{\\xi}\\,\\Pi^+(\\xi)；同时在卡内注明这是对 arXiv v1 p.15 排印的订正，并重核紧随的权次数。",
    [
        {"kind": "arxiv_tex", "ref": "Fargues arXiv:1602.00999v1 e-print Geometrization_review.tex:1140-1142（%TEMP%\\vb_src\\1602.00999\\）",
         "quote": "\\prod_{n\\geq 0} \\frac{\\ph^n(\\xi)}{\\pi}  \\\\ &=& \\prod_{n\\geq 0} \\Big ( 1- \\frac{a^{q^n}}{\\pi}\\Big )."},
        {"kind": "arxiv_tex", "ref": "同上:950（φ(π)=π 的权记号）",
         "quote": "t_\\e:=\\sum_{n\\in \\Z} \\e^{q^{-n}}\\pi^n \\in \\O(Y_{R,R^+})^{\\ph=\\pi}."},
        {"kind": "arxiv_tex", "ref": "同上:1146（原文 v1 自身也印成 ξ/π，故须标为 source erratum）",
         "quote": "\\ph \\big ( \\Pi^+(\\xi)\\big ) = \\frac{\\xi}{\\pi}. \\Pi^+(\\xi)."},
    ],
))
ISSUES[6].append(issue(
    "major", "definition", "definition.text",
    raw_piece(p6, r"\\oo(Y)_\\xi^{\\varphi=\\pi^{d-1}}"),
    "N_ξ 的权条件写错。作者 TeX 第1155行（又见1151、1176行）为 O(Y)^{ξφ=π^{d−1}}，即元素 f 满足 ξφ(f)=π^{d−1}f；ξ 与 φ 相乘，不能改成 O(Y) 对 ξ 的局部化下标再取 φ 的特征值 π^{d−1}。卡把 ξφ=π^{d−1} 写成 O(Y)_ξ^{φ=π^{d−1}}，丢掉权条件中的 ξ；同一错误还出现在 definition.notation、key_points[0]、formulas[2]、theorems[0].proof.steps[0].text。",
    "\\mathcal O(Y)^{\\xi\\varphi=\\pi^{d-1}}（保留 ξφ 的权条件）；并同步统一 notation、key_points、formulas、proof 中的同一记号。",
    [
        {"kind": "arxiv_tex", "ref": "Fargues arXiv:1602.00999v1 e-print Geometrization_review.tex:1155",
         "quote": "N_\\xi = \\bigoplus_{d\\geq 0} \\O(Y)^{\\xi\\ph=\\pi^{d-1}}."},
        {"kind": "arxiv_tex", "ref": "同上:1151",
         "quote": "\\GG ( X^{ad},\\L_\\xi^{ad} (d))  \\iso  \\O(Y)^{\\xi\\ph =\\pi^{d-1}}."},
        {"kind": "arxiv_tex", "ref": "同上:1176（命题1.31同样使用 ξφ 权）",
         "quote": "\\L_\\xi = \\big ( \\bigoplus_{d\\geq 0} \\O(Y)^{\\xi\\ph=\\pi^{d-1}} \\big )^{\\widetilde{\\ \\ \\ \\ }}"},
    ],
))
ISSUES[6].append(issue(
    "minor", "sources", "key_points[0]",
    "原文 (5) 式用它把",
    "方程编号引错：Fargues v1 中 Γ(Xad,Lξ(d))⊂O(Y)[1/ξ]^{φ=π^d} 是式 (6)，不是式 (5)。TeX 第1136-1138行的 equation 环境编译后 PDF p.14 显示编号 (6)。",
    "原文 (6) 式用它把",
    [
        {"kind": "pdf", "ref": "fargues_1602.00999.pdf PDF p.14（页眉14，偏移0）",
         "quote": "(6)"},
        {"kind": "arxiv_tex", "ref": "Geometrization_review.tex:1135-1138",
         "quote": "\\begin{equation}\\label{eq:sections de L xi tordues par pi puissance d}"},
    ],
))
ISSUES[6].append(issue(
    "minor", "sources", "sources[3].quote",
    '"quote": "that corresponds via GAGA to the Cartier divisor on Xad"',
    "引文删掉了目标的下标：原文命题1.31的 TeX 是 X^{ad}_{R,R+}，卡只写 Xad。允许用省略号截断，但不能把符号的下标降格/改小；PDF 文字层拍平是抽取现象，不是原文写法。",
    "that corresponds via GAGA to the Cartier divisor on $X^{ad}_{R,R^+}$ associated to the untilt of $R$ defined by $\\xi$.",
    [
        {"kind": "arxiv_tex", "ref": "Geometrization_review.tex:1176",
         "quote": "The couple $(\\L_\\xi,\\Pi^+(\\xi))$ defines a Cartier divisor on $X^{sch}_R$ that corresponds via GAGA to the Cartier divisor on $X^{ad}_{R,R^+}$ associated to the untilt of $R$ defined by $\\xi$."},
    ],
))


# ---------------------------------------------------------------------------
# 7. Witten 0902.0948 -- section labels and a summary symbol
# ---------------------------------------------------------------------------
ISSUES[7] += [
    issue("minor", "sources", "sources[1].section", "2.3 The Brane Construction",
          "§2.3 的原文标题是 “A More Concrete Approach”，不是 “The Brane Construction”。引文、PDF p.10 和 anchor 的 eq (2.10) 本身均命中。",
          "2.3 A More Concrete Approach",
          [{"kind": "arxiv_tex", "ref": "Witten arXiv:0902.0948v2 e-print TNsx.tex:279；PDF印刷p.6/PDFp.7 显示同名小节",
            "quote": "\\subsection{A More Concrete Approach}\\label{concrete}"}]),
    issue("minor", "sources", "sources[2].section", "2.5 Hyper-Kahler Quotients",
          "§2.5 的原文标题是 “Review Of Hyper-Kahler Quotient Construction”，没有 “Hyper-Kahler Quotients” 这一节名。引文、PDF p.20 和 anchor 的 eq (2.36) 本身均命中。",
          "2.5 Review Of Hyper-Kahler Quotient Construction",
          [{"kind": "arxiv_tex", "ref": "Witten arXiv:0902.0948v2 e-print TNsx.tex:784；PDF印刷p.18/PDFp.19 显示同名小节",
            "quote": "\\subsection{Review Of Hyper-Kahler Quotient Construction}\\label{review}"}]),
    issue("minor", "internal", "summary", "无限维超凯勒商 W///G",
          "记号漂移：卡的 definition 区分有限维模空间 W 与带平坦度量 (2.9) 的环境空间 \\mathcal W，并写 W=\\mathcal W///G；摘要却写成 W///G，把商空间当成被商的空间。原文也用花体 \\mathcal W。",
          "无限维超凯勒商 \\mathcal{W}///G",
          [{"kind": "arxiv_tex", "ref": "Witten arXiv:0902.0948v2 e-print TNsx.tex:420,432",
            "quote": "Such a hyper-Kahler quotient is often denoted $\\W/\\neg /\\neg /\\G$."}]),
]


# ---------------------------------------------------------------------------
# 8. Milicic -- summary contradicts Prop. 3.9 and the card's own pitfalls
# ---------------------------------------------------------------------------
p8 = "datasets/dmod/cards/concepts/dimension-theory-of-filtered-modules.json"
ISSUES[8].append(issue(
    "major", "internal", "summary", "两者对正合列可加",
    "摘要把 d_λ 与 e_λ 两条结论都写成“对正合列可加”，是错的，且与卡内命题3.9、命题3.10及 pitfalls 相矛盾。正合列上 d_λ(M)=max(d_λ(M′),d_λ(M″))，不是加法；e_λ(M)=e_λ(M′)+e_λ(M″) 只在三者维数相等时成立。命题3.10只断言维数在 tildeφ 下不变。",
    "……由此定义 d_λ(M) 与 e_λ(M)。对正合列 0→M′→M→M″→0，d_λ(M)=max(d_λ(M′),d_λ(M″))；当 d_λ(M)=d_λ(M′)=d_λ(M″) 时 e_λ(M)=e_λ(M′)+e_λ(M″)。",
    [
        {"kind": "repo_tex", "ref": "08_source_code/SY07-10_D-模的代数理论讲义（Miličić）/源码/chapters/chap1.tex:474",
         "quote": "\\item $d_\\lambda(M)=\\max(d_\\lambda(M'),d_\\lambda(M''))$；"},
        {"kind": "repo_tex", "ref": "同上:475",
         "quote": "\\item 若 $d_\\lambda(M)=d_\\lambda(M')=d_\\lambda(M'')$，则 $e_\\lambda(M)=e_\\lambda(M')+e_\\lambda(M'')$。"},
        {"kind": "pdf", "ref": "datasets/_audit/third_party_2026-11-26/tmp/sources/dmod.pdf PDF p.19（印刷p.13）命题3.9(i)",
         "quote": "(i) dλ(M) = max(dλ(M ′), dλ(M ′′));"},
    ],
))
ISSUES[8].append(issue(
    "minor", "sources", "sources[0].pdf_pages",
    '"pdf_pages": [\n        19,\n        20\n      ]',
    "sources[0].book 明写中译本（校订批注本），其 pdf_pages 却填 [19,20]，那是英文原始 dmod.pdf 的物理页（PDF19/20=英文印刷13/14）。实际中译校订批注成品 PDF 共153页，印刷 p.13 是 PDF p.17、印刷 p.14 是 PDF p.18：命题3.9在PDF18，命题3.10在PDF18–19。故对所指中译本应填 [17,18]，否则按 pdf_pages [19,20] 翻到的是 §1.4 的后续内容。pages=[13,14]及源码anchor正确。",
    '"pdf_pages": [17, 18]',
    [
        {"kind": "pdf", "ref": "08_source_code/SY07-10_D-模的代数理论讲义（Miličić）/成品/D-模代数理论讲义-校订批注本.pdf PDF p.17（页脚印刷p.13）",
         "quote": "引理3.8. 设\n0 −→M ′ −→M −→M ′′ −→0\n是D-模的正合列。若FM 是M 上的好滤过，则诱导滤过FM ′ 和FM ′′ 是好的。\n13"},
        {"kind": "pdf", "ref": "同上 PDF p.18（页脚印刷p.14）",
         "quote": "命题3.9. 设\n0 −→M ′ −→M −→M ′′ −→0\n是有限生成D-模的正合列。则\n(i) dλ(M) = max(dλ(M ′), dλ(M ′′))；\n(ii) 若dλ(M) = dλ(M ′) = dλ(M ′′)，则eλ(M) = eλ(M ′) + eλ(M ′′)。"},
    ],
))


# ---------------------------------------------------------------------------
# 9. HMV -- g_3 applies to n=9, not uniformly to 9,10,11
# ---------------------------------------------------------------------------
p9 = "datasets/sy0363/cards/concepts/e-string.json"
ISSUES[9].append(issue(
    "major", "example", "key_points[3]",
    raw_piece(p9, r"在 $n=9,10,11$ 的极小模型里，小瞬子表现为 $g_{3}(z^{\\prime})$ 的零点"),
    "过度概括了 g_3：作者原文先说自交数 −9、−10、−11 的曲线都有小瞬子，随后明确以 “For example, in the n=9 theory” 引出 y²=x³+g₃(z′)z⁵，且 g₃ 是三次多项式。n=10、11 的方程原文没有写成同一个 g₃，不能把三次 g₃ 套到三个 n 上。独立计数也不符：吹胀 12−n 个零点使 −n 曲线的自交数变为 −n−(12−n)=−12，故零点多项式次数应为 12−n：n=9 为 3，n=10、11 分别为 2、1。结论“吹胀后得 −12 曲线交 12−n 条 −1 曲线”对 n=9,10,11 成立，但触发零点的多项式应随 n 变。",
    "原文只对 n=9 写出 y²=x³+g₃(z′)z⁵，g₃ 是三次多项式，其零点是小瞬子位置；对 n=9,10,11 原文说存在小瞬子并说吹胀得一条 −12 曲线交 12−n 条 −1 曲线。若要写通式，应写 g_{12−n}(z′)（n=10 为二次、n=11 为一次），并注明 n=10,11 的式子不是原文给出的，不能冒充原文。",
    [
        {"kind": "author_tex", "ref": "08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码_原文/onezeroFINALv3.tex:383-389",
         "quote": "For curves of self-intersection $-9$, $-10$, and $-11$, we again find\ngauge symmetry $\\mathfrak{e}_8$.  However, in these cases there are\n``small instantons'' as well.\nFor example, in the $n=9$ theory, this is associated\nwith a minimal Weierstrass model:%\n\\begin{equation}\ny^{2}=x^{3}+g_{3}(z^{\\prime})z^{5},"},
        {"kind": "author_tex", "ref": "同上:393-394",
         "quote": "and $g_{3}(z^{\\prime})$ is a degree three polynomial, and its zeroes specify\nthe locations of \\textquotedblleft small instantons\\textquotedblright."},
        {"kind": "pdf", "ref": "08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/底本/SY03-63_底本_1312.5746.pdf PDF p.7（印刷p.6）",
         "quote": "For example, in the n = 9"},
    ],
))
ISSUES[9].append(issue(
    "minor", "internal", "verification.checks[2].asserts",
    "n=9,10,11 的 g3(z′) 零点为小瞬子，吹胀得 −12 曲线与 12−n 条 −1。",
    "verification 并非陈旧，而是和当前 key_points[3] 重复同一过度概括：它把原文只对 n=9 写出的 g₃(z′) 断言当成 supports。被引 PDF p.7（印刷p.6）不能支持把 g₃ 用于 n=10、11。自检记录本身也应视为错误断言，而不能当独立证据。",
    "原文：对 n=9,10,11 均存在小瞬子；仅 n=9 举例写出 g₃(z′)（三次多项式）的零点，并断言吹胀零点得 −12 曲线交 12−n 条 −1。",
    [
        {"kind": "author_tex", "ref": "onezeroFINALv3.tex:386-389",
         "quote": "For example, in the $n=9$ theory, this is associated\nwith a minimal Weierstrass model:%\n\\begin{equation}\ny^{2}=x^{3}+g_{3}(z^{\\prime})z^{5},"},
    ],
))


# ---------------------------------------------------------------------------
# 10. Honda--Tate: only an over-extended page_note; theorem itself passes
# ---------------------------------------------------------------------------
p10 = "datasets/hav04/cards/concepts/honda-tate-theorem.json"
ISSUES[10].append(issue(
    "minor", "sources", "sources[0].page_note",
    "定理陈述同页起，延续到 p.327",
    "page_note 说定理陈述延续到 p.327，实际中译 PDF p.340（页脚印刷 p.327）开头已是定理后的注文，不是定理陈述。定理15.4、所有公式和 quote 都完整落在 p.339（印刷 p.326）。pages=[326] 本身正确。",
    "中译 p.326（PDF p.339）含定理 15.4 前的 Weil q-整数定义及完整定理陈述；p.327 为定理后的注与后续定理15.5。",
    [
        {"kind": "pdf", "ref": "08_source_code/SY02-82_调和分析迹公式与志村簇（Clay 4）/成品PDF/zh.pdf PDF p.340（页脚印刷 p.327）",
         "quote": "注。除了每个πA 都来自某个A 这一断言, 这个定理是 Tate 的结果。"},
        {"kind": "pdf", "ref": "同上 PDF p.339（页脚印刷 p.326）定理末句",
         "quote": "此外,2 dim A = [D : F ]1/2 · [F : Q]。"},
    ],
))


# ---------------------------------------------------------------------------
# 13. Hausel -- six minor locator errors (math statement itself passes)
# ---------------------------------------------------------------------------
HAUSEL_TEX = "HauselICM-arxiv.tex"
HAUSEL_PDF = "11-Hausel_Enhanced_mirror_symmetry_Langlands_dual_Hitchin_systems_ICM2022.pdf"
def hausel_ev(ref, quote):
    return {"kind": "author_tex_or_pdf", "ref": ref, "quote": quote}

ISSUES[13] += [
    issue("minor", "sources", "sources[0].anchor",
          '"anchor": "A p.2238 eq (3.4)"',
          "该锚点把定义3.4错写成公式(3.4)，并把它放到印刷p.2238。实际定义3.4（含 m_E(t) 的显示式，原文未给该式编号）在印刷p.2237（PDF p.10）；p.2238只有定理3.5起的内容。原文真正的公式(3.4)在印刷p.2241（PDF p.14），是Grassmannian闭包的支配序分解，与等变重数无关。",
          '"anchor": "A p.2237 Definition 3.4"',
          [
              {"kind": "author_tex", "ref": HAUSEL_TEX+":599-601",
               "quote": "We call it the {\\em equivariant multiplicity} of $W^+_\\calE$."},
              {"kind": "pdf", "ref": HAUSEL_PDF+" PDF p.10 = 印刷 p.2237（页脚 2237；Definition 3.4）",
               "quote": "Definition 3.4. For E 2 MsT , define the rational function"},
              {"kind": "author_tex", "ref": HAUSEL_TEX+":658（编译为公式(3.4)，见PDF p.14=印刷p.2241）",
               "quote": "\\beq\\label{partition}\\oGr^\\mu=\\coprod_{\\mu \\geq \\lambda\\in P^+}\\Gr^\\lambda\\eeq"},
          ]),
    issue("minor", "sources", "sources[0].pages",
          '"pages": [\n        2238,\n        2238\n      ]',
          "该来源条目的 pages=[2238,2238] 不覆盖定义3.4及其 m_E(t) 公式：二者在印刷p.2237（PDF p.10）。印刷p.2238（PDF p.11）只覆盖定理3.5；sources[0]既指定义就应覆盖 p.2237。",
          '"pages": [2237, 2237]',
          [
              {"kind": "author_tex", "ref": HAUSEL_TEX+":599-601（定义3.4未编号显示式）",
               "quote": "We call it the {\\em equivariant multiplicity} of $W^+_\\calE$."},
              {"kind": "pdf", "ref": HAUSEL_PDF+" PDF p.10 = 印刷 p.2237（页脚2237）",
               "quote": "Definition 3.4. For E 2 MsT , define the rational function"},
              {"kind": "pdf", "ref": HAUSEL_PDF+" PDF p.11 = 印刷 p.2238（页脚2238）",
               "quote": "Theorem 3.5 ([29, Corollary 5.4]). When E 2 MsT is very stable, mE.t/ is a polynomial"},
          ]),
    issue("minor", "sources", "sources[1].anchor",
          '"anchor": "A p.2238 eq (3.5)"',
          "页码p.2238对定理3.5是对的，但编号写成公式(3.5)错了。印刷p.2238上没有公式(3.5)；原文公式(3.5)在印刷p.2241（PDF p.14），定义的是 Hecke 对应空间 H^μ，与等变重数无关。应引用 Theorem 3.5 本身。",
          '"anchor": "A p.2238 Theorem 3.5"',
          [
              {"kind": "author_tex", "ref": HAUSEL_TEX+":604-606（未编号定理3.5的编号由环境自动生成）",
               "quote": "\\begin{theorem}(\\cite[Corollary 5.4]{hausel-hitchin}).\\label{eqmul}"},
              {"kind": "author_tex", "ref": HAUSEL_TEX+":663（编译为公式(3.5)，见PDF p.14=印刷p.2241）",
               "quote": "\\beq  \\label{general}\\calH^\\mu:=\\left\\{ (\\calE_a,V)\\in W^+_0\\times \\Gr^\\mu"},
          ]),
    issue("minor", "sources", "theorems[0].source",
          '"source": "A p.2238 eq (3.4)"',
          "定理所在页p.2238正确，但定位符 eq (3.4) 错：定理是 Theorem 3.5；原文公式(3.4)是印刷p.2241上的支配序分解，与等变重数无关。",
          '"source": "A p.2238 Theorem 3.5"',
          [
              {"kind": "pdf", "ref": HAUSEL_PDF+" PDF p.11 = 印刷 p.2238",
               "quote": "Theorem 3.5 ([29, Corollary 5.4]). When E 2 MsT is very stable, mE.t/ is a polynomial"},
              {"kind": "author_tex", "ref": HAUSEL_TEX+":658（编译为公式(3.4)）",
               "quote": "\\beq\\label{partition}\\oGr^\\mu=\\coprod_{\\mu \\geq \\lambda\\in P^+}\\Gr^\\lambda\\eeq"},
          ]),
    issue("minor", "sources", "key_points[3]",
          "它与 §3.2 定义 3.11 的重数 ",
          "定义3.11的节号错。该定义在印刷p.2242（PDF p.15），属§3.3 “Explicit Hitchin system for wobbly Lagrangians”（§3.3标题在印刷p.2241）；§3.2从印刷p.2238起，是重数代数。",
          "§3.2 → §3.3（即「它与 §3.3 定义 3.11 的重数」）",
          [
              {"kind": "author_tex", "ref": HAUSEL_TEX+":652",
               "quote": "\\subsection{Explicit Hitchin system for wobbly Lagrangians}"},
              {"kind": "author_tex", "ref": HAUSEL_TEX+":668（Definition 3.11）",
               "quote": "\\begin{definition} Let $\\calE\\in \\M^{s\\T}$. We call the upward flow $W^+_\\calE$ {\\em dominant} if the Hitchin map $h_\\calE:W^+_\\calE\\to \\calA$ is dominant."},
              {"kind": "author_tex", "ref": HAUSEL_TEX+":738（下一小节 §3.4 开始）",
               "quote": "\\subsection{Towards a classical limit of the geometric Satake correspondence}"},
          ]),
    issue("minor", "sources", "pitfalls[0]",
          "与 §3.2 的重数 ",
          "同 key_points[3]：这里指的定义3.11在§3.3、印刷p.2242，不在§3.2。",
          "§3.2 → §3.3",
          [
              {"kind": "author_tex", "ref": HAUSEL_TEX+":652",
               "quote": "\\subsection{Explicit Hitchin system for wobbly Lagrangians}"},
              {"kind": "author_tex", "ref": HAUSEL_TEX+":668（Definition 3.11）",
               "quote": "\\begin{definition} Let $\\calE\\in \\M^{s\\T}$. We call the upward flow $W^+_\\calE$ {\\em dominant} if the Hitchin map $h_\\calE:W^+_\\calE\\to \\calA$ is dominant."},
          ]),
]


# ---------------------------------------------------------------------------
# 15. Donagi--Gaitsgory -- false "or" decomposition in key_points[0]
# ---------------------------------------------------------------------------
ISSUES[15].append(issue(
    "major", "theorem", "key_points[0]",
    "该同构由「负根集合」的分割 w₁w₂(α)<0 ⟺ w₂(α)<0 或 w₁(w₂(α))<0 得到。",
    "这个逐根「或」等价不成立。反例：W=S₂={e,s}，取同一单反射 w₁=w₂=s 与正根 α。右边 w₂(α)=s(α)=−α<0 为真；左边 w₁w₂(α)=e(α)=α>0 为假。实际上第二个析取 w₁(w₂(α))<0 就是 w₁w₂(α)<0，而额外加入 w₂(α)<0 会在长度不相加时留下并不属于 N(w₁w₂) 的根。原文的 R^w_X=⊗_{α>0,w(α)<0}R^α_X 对所有 w 定义；正确的同构由该定义与 w^*(R^α_X)≃R^{w^{-1}(α)}_X 直接合并、允许 R^{-α}⊗R^α 相消得到，不是简单的逐根 OR 分拆。反例中 s^*(R^α_X)≃R^{-α}_X，与 R^{s}_X=R^α_X 张量后正负根相消为平凡丛 R^e_X；错误的 OR 会保留 α。",
    "删除该“或”等价。改为：由 R^w_X:=⊗_{α>0,w(α)<0}R^α_X 与 w^*(R^α_X)≃R^{w^{-1}(α)}_X 直接合并得到；当长度不相加时允许 R^{-α}_X⊗R^α_X 相消。若需要逐根分拆，必须另加乘积长度可加等假设，原引理对所有 w₁,w₂ 成立。",
    [
        {"kind": "pdf", "ref": "08_source_code/SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）/工程文件/work/底本.pdf PDF/印刷 p.16 §5.3",
         "quote": "where α runs over those positive roots for which w(α) is negative."},
        {"kind": "pdf", "ref": "同上 p.17，式(1)与 Lemma 5.4、证明首句",
         "quote": "The proof follows imediately from the deﬁnition of Rw"},
    ],
))


# ---------------------------------------------------------------------------
# 16--20. D-branch candidate issues.  Every object below was re-read by the
# lead against the cited primary text; only the accepted objects are loaded.
# ---------------------------------------------------------------------------
_dpath = os.path.join(os.environ.get("TEMP", ""), "verify-d", "issues_draft.jsonl")
if os.path.exists(_dpath):
    _d = [json.loads(x) for x in open(_dpath, encoding="utf-8") if x.strip()]
    assert len(_d) == 12
    ISSUES[16].append(_d[0])
    ISSUES[17] += [_d[1], _d[5]]
    ISSUES[18] += [_d[2], _d[3], _d[4]]
    ISSUES[19] += [_d[6], _d[7], _d[8]]
    ISSUES[20] += [_d[9], _d[10], _d[11]]


# ---------------------------------------------------------------------------
# 3. Frenkel Bourbaki -- three wrong section labels (+ false proof rationale)
# ---------------------------------------------------------------------------
FR_PDF = "Frenkel-2009-GaugeTheoryAndLanglandsDuality_0906.2747.pdf（arXiv:0906.2747v1，本地 Desktop/01_译注工程/威腾讨论班_第二期/refs）"
_sec_ev = [
    {"kind": "pdf", "ref": FR_PDF+" PDF/印刷 p.22 §6 标题与 6.1", "quote": "6.1. Geometric Endoscopy"},
    {"kind": "pdf", "ref": FR_PDF+" PDF/印刷 p.25，§6.2 标题前的分界", "quote": "6.2. S-duality of more general boundary conditions"},
]
ISSUES[3] += [
    issue("minor", "sources", "sources[0].section", '"section": "§6.2"',
          "第一条 quote 在印刷p.24，属于§6.1 Geometric Endoscopy（§6.1 从p.22起，§6.2 标题直到p.25才出现），不是§6.2。引文本身逐字命中。",
          '"section": "§6.1"', _sec_ev),
    issue("minor", "sources", "sources[1].section", '"section": "§6.2"',
          "第二条 quote（the fractional Hecke property）也在印刷p.24的§6.1 Geometric Endoscopy，不是§6.2。引文跨行但逐字命中。",
          '"section": "§6.1"', _sec_ev),
    issue("minor", "sources", "sources[2].section", '"section": "§6.3"',
          "第三条 quote 在印刷p.25，但位于§6.2标题之前的§6.1末尾；全文没有§6.3（只有6.1 Geometric Endoscopy 与6.2 S-duality of more general boundary conditions）。",
          '"section": "§6.1"', _sec_ev),
    issue("major", "theorem", "theorems[0].proof.steps[0].why",
          "这是 (6.1)：$O_2$ 的不可约表示只有行列式与标准表示。",
          "该“why”含假的表示论断言。原文 PDF p.24 的 O₂ 指 Z₂⋉C×（约化 PGL₂ 的平坦丛结构群）；其复代数表示并非只有 det 与标准表示 U：除平凡表示外，SO₂=C× 的任意特征 z↦z^m（m≥1）诱导出不同的不可约二维表示，且还有由分量群给出的 det 等一维表示。原文只对 PGL₂ 的伴随表示做具体分解，列出 (det U⊗I)⊕(U⊗S)，并未声称这是 O₂ 全部不可约表示。该分解与 (6.1) 正确，故这不是公式错，而是证明理由中的错误分类；proof 标 sketch 不能使这条假的前提高真。",
          "删去“O₂的不可约表示只有行列式与标准表示”。改为：把 PGL₂ 的三维伴随表示限制到 O₂×Z₂（第二因子为中心化子），在给定点的纤维按 (6.1) 分解为 (det U_E⊗I)⊕(U_E⊗S)；此处只需这一具体分解，不需也不应声称 O₂ 只有两个不可约表示。",
          [
              {"kind": "pdf", "ref": FR_PDF+" PDF/印刷 p.24 §6.1",
               "quote": "Recall that the structure group of our flat PGL2-bundle E is reduced to\nthe subgroup O2 = Z2 ⋉C×. Denote by U the deﬁning two-dimensional representation\nof O2."},
              {"kind": "pdf", "ref": FR_PDF+" 同上 p.24",
               "quote": "(det U ⊗I) ⊕(U ⊗S)"},
              {"kind": "pdf", "ref": FR_PDF+" 同上 p.24，显示 (6.1) 后的解释",
               "quote": "as a representation of O2 × Z2, where Z2 is the centralizer of O2 in PGL2 (the center\nof O2), S is the sign representation of Z2, and I is the trivial representation of Z2."},
          ]),
]
ISSUES[3].append(issue(
    "minor", "theorem", "theorems[0].name",
    '"name": "分数 Hecke 性质 (6.2)"',
    "名称把式号与概念混同。原文 (6.2) 是 Wilson 算子作用在 B± 上的公式 Wx·B±=(B∓⊗UE|x)⊕(B±⊗det UE|x)，不是“分数 Hecke 性质”本身；fractional Hecke property 是对偶侧 D-模 F₁,F₂ 各自满足的、对 (6.2) 的一个类似公式，[FW] 才如此命名。定理陈述正文把它们放在一起尚可，但 name 写“分数 Hecke 性质 (6.2)”会把读者引向错误归属。",
    "分数膜上的 Wilson 作用 (6.2)，以及对偶 D-模的分数 Hecke 性质",
    [
        {"kind": "pdf", "ref": FR_PDF+" PDF/印刷 p.24",
         "quote": "Furthermore, these two D-modules should then separately satisfy an analogue of formula (6.2), which is a\nnatural modiﬁcation of the standard Hecke property. We called it in [FW] the fractional\nHecke property, and the D-modules F1 and F2 fractional Hecke eigensheaves."},
    ],
))


# ---------------------------------------------------------------------------
# 4. Seidel -- printed pages shifted; p.3 is Introduction, not §1/Definitions
# ---------------------------------------------------------------------------
p4 = "datasets/seidel/cards/concepts/a-infinity-algebra.json"
_se_ev = [
    {"kind": "book_pdf", "ref": "Seidel, Fukaya Categories and Picard–Lefschetz Theory（原书334页；PDF=印刷+8）PDF p.11=印刷 p.3",
     "quote": "Introduction\n3"},
    {"kind": "book_pdf", "ref": "同上 PDF p.16=印刷 p.8，章 I §1 起首",
     "quote": "8\nI A1-categories\n1 Deﬁnitions"},
    {"kind": "book_pdf", "ref": "同上 PDF p.17=印刷 p.9，Remark 1.1(iv)",
     "quote": "(iv) Our signs follow the “bar-convention”,"},
]
ISSUES[4] += [
    issue("minor", "sources", "sources[0].pages", '"pages": [\n    3,\n    8\n  ]',
          "原书印刷p.3（PDF p.11）是 Introduction，不是§1，也不含 A∞定义；§1 Definitions 从印刷p.8（PDF p.16）起，卡自己在 pitfalls[1] 引用的 bar-convention 注(iv) 在印刷p.9（PDF p.17）。sources.pages=[3,8] 起点误且末端不覆盖其所用符号约定；应覆盖 p.8–9（或若只保留定义则[8,8]并另注 p.9）。",
          '"pages": [8, 9]', _se_ev),
    issue("minor", "sources", "sources[0].anchor", '"anchor": "原书 p.3–8 §1"',
          "anchor 的页码范围与节归属同错：p.3是Introduction，§1 Definitions 只在印刷p.8起，bar-convention 在p.9。应写原书p.8–9 §1。",
          '"anchor": "原书 p.8–9 §1"', _se_ev),
    issue("minor", "sources", "theorems[0].source", '"source": "原书 p.3、p.7–8 §1"',
          "定理“最低阶 A∞关系”的来源页错位：p.3是Introduction；定义/式(1.1)–(1.2)在p.8，bar-convention在p.9。d=1,2 的展开由p.8的式(1.2)直接得出，p.7尚未进入§1。应写原书p.8–9 §1（或仅 p.8 §1 的定义/方程，另注p.9约定）。",
          '"source": "原书 p.8–9 §1"', _se_ev),
    issue("minor", "sources", "provenance_note",
          "原书 p.3（定义）、p.7–8（非含幺与符号）",
          "provenance_note 重复同一页码偏移：定义不在p.3而在p.8；Remark1.1(i) 非含幺=p.8，其完整 Remark 与 (iv) bar-convention 在p.9；p.7是 Introduction 末页，不属§1。与上面 pages/anchor/theorem.source 同一根因，但这是单独的字段，报告以完整反映来源错误。",
          "原书 p.8（定义、式(1.1)–(1.2)、Remark1.1(i)）、p.9（Remark1.1(iv) bar-convention）",
          _se_ev),
]


# ---------------------------------------------------------------------------
# 5. GeoQ -- lower-left block accidentally blackboard C
# ---------------------------------------------------------------------------
p5 = "datasets/geoq/cards/concepts/symplectic-group.json"
ISSUES[5].append(issue(
    "minor", "definition", "definition.text",
    raw_piece(p5, r"A&B\\\\mathbb{C}&D"),
    "定义中把分块矩阵 φ=[[A,B],[C,D]] 的左下块 C 误排成集合符号 \\mathbb C（黑板粗体 C），成了一个把域当作矩阵元的类型错误。中译一手源码 ch05a.tex:69 为 \\begin{pmatrix}A&B\\\\C&D\\end{pmatrix}，同卡的条件与证明也一直用普通 C（A^TC、C^TB 等），可见是记号转写错误而非约定。",
    "\\phi=\\begin{pmatrix}A&B\\\\C&D\\end{pmatrix}（左下块为 n×n 矩阵变量 C；全文统一普通 C）",
    [
        {"kind": "repo_tex", "ref": "08_source_code/SY07-03_量子力学与几何/源码/chunks/ch05a.tex:67-71（原书印刷p.251§5.1.1）",
         "quote": "\\phi=\\begin{pmatrix}A&B\\\\C&D\\end{pmatrix},\n\\]\n其中 $A,B,C,D$ 是 $n\\times n$ 矩阵。保持辛配对的条件是"},
        {"kind": "repo_tex", "ref": "同上:87-91",
         "quote": "A^TC-C^TA=0\\\\\nB^TD-D^TB=0\\\\\nA^TD-C^TB=I_n"},
    ],
))


# ---------------------------------------------------------------------------
# 19. The one quantifier omission found by the lead (not in D's draft file).
# ---------------------------------------------------------------------------
p19 = "datasets/sy02-32/cards/concepts/groupe-lambda-h.json"
ISSUES[19].insert(0, issue(
    "major", "formula", "formulas[2]",
    raw_piece(p19, r"$\\{A(\\pi_v)\\}=\\{\\psi(A(\\pi_{H,v}))\\}$"),
    "原文 FLN p.4 在展示 {A(π_v)}={ψ(A(π_{H,v}))} 后另起一行明确写 “pour presque tout v”（对几乎所有 v）；中译 s02-sec1.tex:24–26 也作“使得对几乎所有的 v 有”。卡 definition 正文与 formulas[2] 把等式写成无条件的集合相等，漏掉几乎处处/例外有限位集这一关键量词，把原文本地几乎处处匹配加强为所有位。",
    "对几乎所有的位 v（等价地，存在有限位集 S 使 v∉S）有 {A(π_v)}={ψ(A(π_{H,v}))}；在 formulas[2] 写成 $\\{A(\\pi_v)\\}=\\{\\psi(A(\\pi_{H,v}))\\}\\quad\\text{（对几乎所有 }v\\text{）}$。",
    [
        {"kind": "arxiv_tex", "ref": "FLN arXiv:1003.4578v2 e-print main.tex:368-372（PDF p.4同）",
         "quote": "à noyau central, et une représentation $\\pi_H$ telle que \n$$\n\\{A(\\pi_v)\\}=\\{\\psi(A(\\pi_{H,v})\\}\n$$ \npour presque tout $v$."},
        {"kind": "repo_tex", "ref": "08_source_code/SY02-32_迹公式与函子性_一个纲领的开端/源码/sections/s02-sec1.tex:24-27",
         "quote": "以及一个表示 $\\pi_H$，使得对几乎所有的 $v$ 有\n\\[\n\\{A(\\pi_v)\\}=\\{\\psi(A(\\pi_{H,v}))\\}.\n\\]"},
    ],
))


# ---------------------------------------------------------------------------
# Compact checks/notes for all twenty cards.
# ---------------------------------------------------------------------------
def C(aspect, verdict, detail):
    return {"aspect": aspect, "verdict": verdict, "detail": detail}


CHECKS = {
1: [
    C("definition", "ok", "KW2006 原 PDF p.71（页脚印刷 p.70，PDF=印刷+1）§5.3：S=[[0,1/sqrt(n_g)],[-sqrt(n_g),0]] 映射 Ψ→−1/(n_gΨ)，Ψ=∞ 取 t=i 得复结构 J 中 B-模；S 后得 ^LG 上结构 K 中 A-模；再复合 I:φ→iφ 得 J 中镜像对。卡的 B_J(G)≅A_K(^LG) 与复合说明一致。"),
    C("formula", "ok", "同 p.71 核对 Ψ↦−1/(n_gΨ)、t=i、ψ 符号无系数错；§5.5/5.6 原 PDF p.77–78（印刷76–77）确认 Ξ 对 simply-laced G 为恒等，以及 S 在底空间 Ξ 与对偶环面纤维上的 T-对偶。"),
    C("sources", "ok", "三条 pages 70/71/76–77 都是印刷页；对应 kw06.pdf PDF 71/72/77–78，页脚逐页核对正确。Table 2 在印刷p.71（PDF72）确有六个模型 IB、IA、JB、JA、KB、KA 的 S-对偶列。无 quote 需核。"),
    C("internal", "ok", "summary、definition、formulas、唯一 theorem 与 pitfalls 对 Ψ、I、S、J/K、n_g 的用法一致；四个 related 均存在；无 verification 字段。proof.status=complete 是原文三步物理论证的整理，不是独立数学证明。"),
],
2: [
    C("definition", "ok", "kshms.pdf PDF/印刷 p.25 §4.3 定义7：Z-分次交换结合环 k；对 n≥1 给 C_n^tr⊂C^n、C_1^tr=C；Hom 只对横截对；m_n:⊗Hom(X_i,X_{i+1})→Hom(X_0,X_n)[2−n]；子序列闭合，方程同非幺 A∞。卡逐项一致。"),
    C("formula", "issue", "原 p.25 抽取的复合式写 m_j(a_l,…,a_{l+j}),a_{l+j+1}，m_j 为 j 元，确系内层下标错位；卡与译本 ch04.tex:166 修正为 a_{l+j−1},a_{l+j} 是对的。但外层求和仍写 i+j=n+1、0≤l≤i、外层 m_i：此时它实收 i+1 个实参，与定义 d) 的 n 元 m_n 及 n=0 应给 m₁²=0 矛盾；作者 e-print 第1407行也有同一范围笔误，经独立元数计数确认须改 i+j=n+2、0≤l≤i−1。ε(l,j) 表达式在修正范围后保留。"),
    C("sources", "ok", "pages=[25] 是原 PDF 印刷页码（p.25 页脚25）；anchor 源码/chunks/ch04.tex:147-170 完整切出定义7，172-176 是下标笔误的译者注；无 quote、无伪造 URL。"),
    C("internal", "issue", "summary/key_points 对横截序列、非对称性、j 元内层下标一致，p.26 非对称与 C_n^tr=C^n 回非幺 A∞范畴亦对；但 definition d) 明定 m_n 为 n 元，formulas[2]/statement 的显式方程按 i+j=n+1 让外层 m_i 吃 i+1 元，并令 n=0 得不到 m₁²=0，故正文与显式公式内部矛盾。三个 related 均存在；无 verification。"),
],
3: [
    C("definition", "ok", "Frenkel arXiv:0906.2747v1 PDF/印刷 p.23–24 §6.1：^LG=PGL₂ 的平坦丛约化到 O₂=Z₂⋉C×；B₊、B₋ 为 Z₂-轨形点两个不可约 B-膜；V_E 的三维伴随表示按 O₂×Z₂分解为 (det U_E⊗I)⊕(U_E⊗S)，I 平凡、S 符号；(6.2) W_x·B±=(B∓⊗U_E|x)⊕(B±⊗det U_E|x)。卡 main定义/formulas 正确。"),
    C("theorem", "issue", "引理：p.24 说单个 B± 不是 Wilson 本征膜、只有 B₊⊕B₋（正则表示）是；对偶地只有 A₁⊕A₂ 和是 't Hooft 本征膜；F₁,F₂ 各自应满足修正的 (6.2) 型分数 Hecke 性质，[FW] 称 fractional Hecke property 并推广。卡 theorem statement与 sketch/gap_note 基本忠实。但 theorems[0].name 把式(6.2)的 Wilson 作用与 fractional Hecke property 混为一体；proof.steps[0].why 更声称 O₂ 的全部不可约表示只有 det 与标准表示，这是假分类，原文只做具体伴随表示分解。"),
    C("sources", "issue", "三条 quote 去空白后在原文 PDF p.24（前两条）与p.25（第三条）逐字命中；pages数值24/24/25正确。但三条 section 均写错：p.24属于§6.1 Geometric Endoscopy；p.25前句在§6.1末，§6.2标题在其后；全文无§6.3。首条原PDF缺空格 B−are 属抽取/印刷字形，卡照录可接受。"),
    C("internal", "issue", "summary、definition、formulas、key_points 对 B±、A₁⊕A₂、F₁,F₂、分数 Hecke 的叙述相互一致；三个 related 均存在；无 verification 字段。gap_note 明说一般群推广本篇未证，sketch本身诚实；问题仅在 proof.steps[0].why 的错误表示论理由及三处 section。"),
],
4: [
    C("definition", "ok", "Seidel 原书 PDF p.16（=印刷p.8；PDF=印刷+8）§1 Definitions：式(1.2)为 ∑_{m,n}(-1)^{z_n} μ^{d−m+1}(…,μ^m(…),…)=0，z_n=|a_1|+⋯+|a_n|−n。改名 r=n、s=m、t=d−m−n 后与卡的 r+s+t=d、⋆_r 公式逐符号相同；deg μ^d=2−d 与该书分次移位约定一致。"),
    C("formula", "ok", "独立由卡式算 d=1：唯一 (r,s,t)=(0,1,0) 给 μ¹μ¹=0；d=2 合法 (0,1,1),(0,2,0),(1,1,0)，由 ⋆_1=|a_1|−1 得 μ¹μ²(a_2,a_1)=(-1)^{|a_1|}μ²(μ¹a_2,a_1)−μ²(a_2,μ¹a_1)。与卡 theorems[0] 一致；bar-convention 确在 PDF p.17（印刷p.9）Remark 1.1(iv)，not necessarily unital 在同 Remark(i)（印刷p.8）。"),
    C("sources", "issue", "原书 PDF p.11（印刷p.3）仍是 Introduction；§1 Definitions 从 PDF p.16（印刷p.8）才开始，bar-convention 在 PDF p.17（印刷p.9）。卡 sources[0].pages=[3,8] 起点错且未覆盖 p.9，anchor 写 p.3–8、provenance 又把定义放 p.3；theorem.source 的 p.3、p.7–8 同样错位。"),
    C("internal", "ok", "除页/来源定位符外，summary、definition、key_points、formulas、proof、pitfalls 在数学上一致；三个 related 均存在；无 verification 字段。proof 的 d=1,2 推导经重算成立。"),
],
5: [
    C("definition", "issue", "译本 ch05a.tex:59-93 的定义5.1.3与分块条件正确：Sp 保 ω；(A B; C D) 给 A^TC=C^TA、B^TD=D^TB、A^TD−C^TB=I_n。但卡 definition.text 把矩阵左下块 C 误排成 \\mathbb{C}，源行69为 C；卡后文及 theorem[1] 均用 C，属坏记号。"),
    C("theorem", "ok", "命题5.1.7 见 ch05a.tex:198-206，三交=U(V) 的陈述与卡同；逐步验算保 ω 与 g_J 推出 φJ=Jφ，保 J 与 g_J 推出保 ω，保 ω 与 J 推出保 g_J，均用非退化/可逆正确。分块乘法和切空间维数 n(2n+1) 复算正确。"),
    C("sources", "ok", "第一条 pages[251]、pdf_pages[252]、anchor:59-93 覆盖定义与分块方程；第二条 pages[253]、pdf_pages[254]、anchor:198-207 覆盖命题；与译本 % [原文 p.251]/p.252/p.253 标记和 README 的 PDF=印刷+1 一致；无 quote。"),
    C("internal", "ok", "除 definition.text 的 \\mathbb C 外，summary/key_points/formulas/theorems/pitfalls 的 Sp(V)、J、g_J、g_J+iω 及维数一致；六个 related 均存在；无 verification 字段。"),
],
6: [
    C("definition", "issue", "Fargues arXiv:1602.00999v1 PDF/印刷 p.14–15：untilt 给 Cartier 除子、Π⁺、Nξ、Lξ 的构造与卡主线一致；但 Nξ 原定义为 O(Y)^{ξφ=π^{d−1}}，卡写成局部化下标 O(Y)_ξ^{φ=π^{d−1}}，丢掉 ξ 因子。"),
    C("formula", "issue", "按卡和原文的乘积 Π⁺=∏_{n≥0}φⁿ(ξ)/π 及 φ(π)=π、φ(a)=a^q，直接重算得 φ(Π⁺)=(π/ξ)Π⁺；卡 formulas[1] 与 arXiv v1 p.15 都写 (ξ/π)Π⁺，为倒数，属源自带错误被卡继承。"),
    C("sources", "issue", "pages 14/15 与 PDF 页脚一致；4条 quote 去空白/连字后前3条命中，sources[3] 把 X^{ad}_{R,R+} 的下标删成 Xad。key_points[0] 把原文式(6)误称式(5)。命题1.30/1.31 页码、编号与 anchor A p.14–15 正确。"),
    C("internal", "issue", "summary 与命题1.30/1.31 主线一致，但 definition/notation/key_points/formulas/proof 多处用错权 O(Y)_ξ；formula 的倒数函数方程与 Π⁺ 定义直接冲突。三个 related 均存在；无 verification。"),
],
7: [
    C("definition", "ok", "Witten arXiv:0902.0948v2 PDF p.6–11、19–20（页脚印刷5–10、18–19；PDF=印刷+1）：E1 模空间 W、环境空间 𝒲、g(0)=1 的 G、G★（两端为1）、1→G★→G→U(1)→1、W★=R7×S1 与 W=𝒲///G 全部核对。definition 正确区分 W 与 𝒲。"),
    C("formula", "ok", "(2.9) 的 1/2∫₀^{2πR}(|dX(y)|²+|dA(y)|²)dy 取常值 X、A=α/(2πR) 得 (2.14)：|dH|²+πR|dX|²+(1/(4πR))dα²；第二步 (ψ,θ)→(ψ+t,θ+t)、χ=ψ−θ，代入 dθ+r/(r+λ²)(dχ+ω·dr)=0 得 (2.36)，与 (2.1)(2.2) U=1/r+1/λ² 一致。θ/ψ 周期4π见 p.6 脚注6。"),
    C("sources", "issue", "本集 META/notes 约定 pages 是 PDF 页，故 [6],[10],[20] 与 PDF 页脚实际5/9/19 的偏移属正常约定，notes 中说明。三条 quote 去空白逐字命中、eq (2.2)/(2.10)/(2.36) 正确；但 sources[1].section 与 sources[2].section 的节名都不是原文标题。"),
    C("internal", "issue", "definition/theorem/formulas/pitfalls 对 W、𝒲、G、G★、α、θ 的用法一致；summary 写成 W///G 与 definition 的 W=𝒲///G 冲突，是记号漂移。三个 related 均存在；无 verification。"),
],
8: [
    C("definition", "ok", "Miličić 英文底本 dmod.pdf PDF p.18–19（印刷p.12–13）：λ 是有限生成 D0-模上取非负值的可加函数；好滤过下 Gr M 有限生成，Hilbert 多项式给 λ(F_nM) 的公共次数 dλ 与首项系数 eλ/dλ!；两条好滤过夹逼 F_n⊂F′_{n+k}⊂F_{n+2k}。卡 definition/notation 与 chap1.tex:443-449 一致。"),
    C("theorem", "issue", "Prop3.9（原 PDF p.19，印刷13）为 dλ(M)=max(dλ(M′),dλ(M″))，且 e 只在三维数相等时相加；卡 theorem[1] 正文和 pitfalls 都正确。Prop3.10（p.19–20）只断言 dλ(tildeφ(M))=dλ(M)，证明用 φ(D1)⊂D_d、F_p tildeφ=F_{dp}M 及更细好滤过比较次数，正确。但 summary 写成“两者对正合列可加”，与正文相反/漏关键条件。"),
    C("sources", "issue", "pages=[13,14] 对印刷页正确；anchor chap1.tex:443-503 覆盖定义、引理3.8、命题3.9/3.10及证明；无 quote。但 sources[0].book 是中文校订批注本，其实际 PDF 共153页：印刷p.13=PDFp.17（引理3.8起）、p.14=PDFp.18（命题3.9、3.10起），故 pdf_pages 应为[17,18]。卡填[19,20]是英文原始 dmod.pdf（149页，印刷=PDF−6）的物理页；读者按所标中译本PDF页会翻错，属minor。"),
    C("internal", "issue", "verification.status=source-only、checks=[]、checked_on=2026-11-19，无陈旧断言；四个 related 均存在。矛盾在 summary 的“两者可加”与 theorem[1]/key_points[1]/pitfalls[1] 的 max/条件相加。"),
],
9: [
    C("definition", "ok", "HMV arXiv:1312.5746v3 原 PDF p.3（印刷2）§1 与 p.10（印刷9）§3.2：E-弦为异质 E8×E8 的小 E8 瞬子理论，E8 由规范变味；F-理论底 B=O(−1)→P1，缩 P1 得共形相；局部 y²=x³+z′z⁵ 在 z=z′=0 小瞬子，吹胀得额外 P1，沿 z=0 非紧七膜给 E8 味。卡 definition 一致。"),
    C("formula", "ok", "式(3.4) y²=x³+z′z⁵ 在 PDF p.10（印刷9）逐符号一致；式(3.5) y²=x³+f₄(z,z′)x+g₆(z,z′) 在 PDF p.11（印刷10），f₄/g₆ 分别为4/6次齐次，原文说只是 irrelevant deformations，不是不同理论。torus 上紧化得4d N=2 E8 Minahan–Nemeschansky 见 PDF p.3。"),
    C("sources", "ok", "三条 quote 去空白/连字在指定 PDF p.3/10/11 命中；pages 为印刷2/9/10，pdf_pages 3/10/11 偏移+1正确；anchor 中译 chunk_01.tex:19、chunk_03.tex:55-63、chunk_03.tex:65-71 覆盖引文，作者 TeX 与 arXiv e-print 哈希一致。"),
    C("example", "issue", "n=9,10,11 都有小瞬子、吹胀得交 12−n 条 −1 的 −12 曲线正确；但 g₃(z′)（三次）只在 n=9 的例句写出，不能套到 n=10,11。卡的 key_points[3] 与 verification.checks[2].asserts 过泛。"),
    C("internal", "issue", "key_points[3] 与其 self-verification.checks[2].asserts 重复同一过度概括，verification.status=source-verified与supports给人已独立核实之感但实际继承正文错；verification 不陈旧。三个 related 均存在；summary/definition 其余部分一致。"),
],
10: [
    C("definition", "ok", "Clay 卷英文原版 en.pdf PDF p.348–349（印刷335–336）和中译 zh.pdf PDF p.339（印刷326）：Weil q-整数为代数整数 π，使每个嵌入 ρ:Q[π]→C 有 |ρπ|=q^{1/2}。Honda–Tate 给 Σ(AV(F_q))→Weil q-整数共轭类双射；单 A 的 D=End⁰(A)，中心 F=Q[π_A]；三个 inv_v 分支及 2dimA=[D:F]^{1/2}[F:Q] 与卡逐式一致。"),
    C("formula", "ok", "inv_v=1/2（实位）、ord_v(π_A)/ord_v(q)·[F_v:Q_p]（v|p）、0（其余）与英原 PDF p.349 和作者英译 TeX p02b 一致；实位仅 π=±√(p^n)，± 采纳中译脚注92纠正原书漏负号；右端是共轭类不是单个整数；Γ\\W₁(q) 等价形式正确。"),
    C("sources", "issue", "中译 PDF p.339 页脚326、quote 去空白后命中；pages=[326]、pdf_pages=[339] 正确，anchor p02b.tex:1916-1937 覆盖；但 page_note 声称定理陈述延续到 p.327 不实，p.327 开头已是定理后的“注。”。"),
    C("internal", "ok", "summary/key_points/formulas/theorems/pitfalls 对同源、End⁰、共轭类、AV→AV⁰ 的说明一致；proof.status=cited、gap_note 对 Tate/Honda 分工诚实；三个 related 均存在；无 verification。"),
],
11: [
    C("formula", "ok", "作者原 TeX 04_mult 原文 main.tex:2130-2134：a:=m∘(AJ^P×id)，a^*θ_m=breveν^*(ω_C)⊠θ_m，breveν 为对偶群 (nu) 中映射。arXiv:1403.3981v3 PDF p.32（印刷32）与编译后 Remark 4.2.4 同；TeX 工作副本与中译 04_mult.tex:118-122 一致。"),
    C("definition", "ok", "卡定义域 (tildeC×X_bullet)×_B P、m 与 AJ^P×id、θ_m 为乘性1-形式均与原 TeX:2127-2134一致；右端第一因子拉回曲线典范1-形式 ω_C，第二因子 θ_m，外张量 ⊠ 沿 B，无系数/twist 遗漏。"),
    C("sources", "ok", "pages=[32]、无 pdf_pages 的写法按印刷/PDF同页 p.32正确；anchor 源码/chapters/04_mult.tex:118 是 remark 正文首行（:117为@card注释）；quote 含 \\ref 为作者 TeX 原文，逐字与 main.tex:2131-2132相符，PDF抽取仅把宏展开。"),
    C("internal", "ok", "summary/statement/why/formulas/pitfalls 对 breve 的必要性一致；三个 related（mult-relation-omega、mult-section-multiplicative、mult-theta-m）均存在且对应注4.1.2/推论4.2.2/记号；无 verification。"),
],
12: [
    C("theorem", "ok", "Anschütz 2020 PDF/印刷 p.41 Theorem5.5：对每个有限素数集 S 与 Hecke 特征系统 {ã_p,b̃_p}_{p∉S}，至多存在一个 S_k 的不可约子表示 V 具有该系统（等价类）。卡 summary/definition/theorem 保留 at most one、有限 S、等价类；未写成存在唯一。"),
    C("definition", "ok", "p.41 推论要求 0≠f∈S_k 被 K(m) 固定、对 p∤m 为 T̃_p,S̃_p 本征向量，则 <f>_{GL2(A_f)} 不可约；卡推论条件逐项齐全。p.40、44 的归一化 T̃_p f=p a_p f、T_p=p^{-1}T̃_p 支持 pitfalls[2] 的 ã_p=p a_p。"),
    C("sources", "ok", "三条 quote 在指定 pages/p041.txt 逐字命中（ﬁ 连字、原文拼写 multiplicit y/multiplicty、弯引号均照录；PyMuPDF 折叠 ligature 属抽取差异）；pages=[41,41]正确；无 anchor 到源码。related 三目标均存在；无 verification。"),
    C("internal", "ok", "summary 至多一个、key_points[1] 至多≠存在、proof.status=gap 与原文只引 [GH19,Thm11.7.2] 和 [GH19,Thm6.5.1] 一致；gap_note 诚实；theorems[1] 推论 sketch 补两步合理。"),
],
13: [
    C("formula", "ok", "Hausel ICM 正式 PDF=印刷 p.N=2227+N；作者 TeX HauselICM-arxiv.tex:552 的 χ_T 定义 Σ dim H^k(RHom(F1,F2))^l(-1)^k t^{-l}∈C((t)) 与卡 formulas[1]相同；:599-602 的 m_E(t)=χ_T(Sym T_E^{+*})/χ_T(Sym A*)∈Z(t) 与卡 definition/formulas[0]相同。"),
    C("theorem", "ok", "TeX:604-607 / PDF p.11=印刷p.2238 Theorem3.5：very stable ⇒ m_E(t) polynomial with nonnegative coefficients, palindromic, monic, m_E(1)=m_{F_E} 为幂零锥分量 N_{F_E}⊂N 的重数。卡五条结论和回文公式 t^deg m(1/t)=m(t) 正确；proof.status=sketch、gap_note 说原文引[29,Cor5.4]诚实。"),
    C("sources", "issue", "定义3.4在印刷p.2237（PDFp.10）而非2238；真正公式(3.4)(3.5)都在印刷p.2241（PDFp.14），分别是支配序闭包分解与 Hecke 对应 H^μ，非本卡公式；定理是 Theorem3.5 在 p.2238，不是 eq(3.4)/(3.5)。定义3.11在§3.3（印刷p.2242），不是§3.2。共六处定位符/节号 minor，见 issues。"),
    C("internal", "ok", "除定位符与节号外，summary/definition/key_points/formulas/theorems/pitfalls 的 m_E(t) 与 m_{F_E}、m_E=[C(W+):C(A)] 区分一致；related 三个均存在；无 verification。"),
],
14: [
    C("definition", "ok", "Anschütz PDF p.36 定义分歧集 S：p∈S iff V^{GL2(Zp)}=0；p.37 对 p∉S 给 C-代数同态 σ_{V,p}:H(GL2(Qp),GL2(Zp))→C；p.38 定义 T_S=H(GL2(A_f^S),GL2(hatZ^S))，受限张量积同构，Hecke 特征系统为 T_S 的极大理想。卡 definition/formulas 与原文一致。"),
    C("theorem", "ok", "p.37 Gelfand trick：σ(g)=g^{tr}、σ(f1*f2)=σ(f2)*σ(f1)、对角双陪集张成且转置不变，故交换；p∤m 时嵌入全局 Hecke 代数为中心。tame 的 σ_{V,p} 与扩大 m 不变性、p.38 可数维极大理想剩余域 C，结论与卡相符。note：最后一条证明 step1 多写“有限生成（作为域）”，属冗余表述且未用，step2 的可数维/不可数线性无关已独立推出 k=C，不构成实质错误。"),
    C("sources", "ok", "四条 quote 在指定 pages/p037.txt、p038.txt 逐字命中（Deﬁnition/ﬁnite 为 U+FB01 连字，PDF 抽取会折叠）；pages=[37]/[38]正确；无 anchor 源码；四个 related 均存在；无 verification。"),
    C("internal", "ok", "summary 的 σ_{V,p}、极大理想、剩余域 C、等价类与 key_points/formulas/pitfalls 一致；ã_p=p a_p 归一化见 p.44–45；proof 第二/三命题的 sketch/完整级别与原文证明量相称。formalization_notes 提醒不要复制“有限生成域扩张”这句多余理由。"),
],
15: [
    C("formula", "ok", "Donagi–Gaitsgory arXiv:math/0005132v3 原 PDF/印刷 p.17 Lemma5.4：R^{w1·w2}_X→w2^*(R^{w1}_X)⊗R^{w2}_X 的顺序、w2*、张量积与规范同构 ϖ 均与卡 definition/formulas 一致。全 PDF48页，印刷=PDF。"),
    C("theorem", "issue", "原文 p.16 §5.3：R^w_X:=⊗_{α>0,w(α)<0}R^α_X（T-丛），p.17 式(1) w^*(R^α_X)≃R^{w−1(α)}_X，Lemma5.4 只写“由定义和(1)立得”。卡 key_points[0] 的逐根 OR w1w2(α)<0⇔w2(α)<0 或 w1(w2(α))<0 被 W=S2,w1=w2=s,α>0 反驳；真实合并含 R^−α⊗R^α 相消。主公式不受影响。"),
    C("sources", "ok", "pages=[17]、pdf_pages=[17] 按本文印刷=PDF正确；quote 保留原文错拼 isomoprhism，在原 PDF p.17 与工程 work/底本_full.txt 均命中；anchor 指定的译文 ch-07.tex:46-61 是本集页级起点（\\ysrc{17}起），按 dg02 SCHEMA 页锚约定可接受，不报错。无伪造 URL。"),
    C("internal", "ok", "summary/definition/formulas/pitfalls 的主同构、ϖ依赖 w1,w2 次序均一致；两个 related（r-twist、r-twisted-wequiv）存在；无 verification。错误仅在 key_points[0] 的证明解释，不改变引理公式。"),
],
16: [
    C("formula", "ok", "作者原 PDF kshms.pdf p.25=印刷25 Definition7 明印 m_j(a_l,…,a_{l+j}),a_{l+j+1},…；原 PDF p.23 Definition3 与中译 ch04.tex:166 为 m_j(a_l,…,a_{l+j−1}),a_{l+j}。m_j 是 j 元运算，原文错位确实存在；卡的 resolution/aliases/pitfalls 的更正形式正确。"),
    C("definition", "ok", "勘误对象为定义7的非幺 A∞-预范畴复合方程；卡 summary、statement、resolution 对原文错下标、数学更正及“译本已改”叙述一致；中译 ch04.tex:172-176 逐字有译者勘误注。"),
    C("sources", "issue", "pages=[25]是原 PDF印刷页正确、anchor 声称定义7但源码ch04.tex:207-215实际是定义9拟同构；定义7在:147-170、笔误公式:166、勘误注:172-176。B4 行范围不覆盖所声明陈述，minor；无 quote；related 唯一目标存在；无 verification。"),
    C("internal", "ok", "summary、statement、resolution、pitfalls 与 aliases 都一致指向同一更正下标公式；related 目标 kshms/concept/dfn-07-nonunital-a-inf-pre-category 存在且就是同一对象；无 verification 字段可陈旧。唯一内部问题是 sources.anchor 与所声明定义7不符（已列 sources issue）。"),
],
17: [
    C("definition", "ok", "Kudla 第7章：原书 OCR BOOK p.140–141（PDF p.144–145；PDF=BOOK+4）的 Definition2.2/(2.6)、Theorem2.5限制张量积、Theorem2.6(i)–(iv) 与中译 ch07.tex:313-429 一致。重数一 Jacquet–Langlands、强重数一 Miyake/Casselman、very strong 的 <1/8 Ramakrishnan、SL_n n≥3 Blasius 例均核过；proof 分解为直接和与 Whittaker 局部决定整体见 raw BOOK143。"),
    C("formula", "ok", "取 Wφ(g)=∫_{Q\\A}φ(n(x)g)ψ(−x)dx（n(x)=(1 x;0 1)），尖点性使常数项为0；逐ξ Fourier 系数利用φ的G(Q)-左不变性、a(ξ)=diag(ξ,1)与乘积公式|ξ|_A=1 等于Wφ(a(ξ)g)，故展开正确。形式化时必须显式定义 a(ξ) 并写 Wφ(a(ξ)g)；卡把 a(ξ)g 简写为 ξg，仅有约定俗成的解释，不能当作标量中心元。此为 notation 提醒，不单独判公式错。"),
    C("sources", "issue", "主 quote 无；sources[0].pages=[141,143]、pdf_pages=[145,147] 漏定义开篇的 Definition2.2 所在 BOOK140/PDF144，而 anchor ch07.tex:313-429 正是从那里开始；应含140/144。annotations[0].text 把第7章§5说成 zeta 积分和 Rankin–Selberg/对称平方定义前提；实际 raw BOOK149–150/ch07.tex:673–698 用 Satake 参数的 Euler 乘积定义 Langlands L 函数，并无该构造。verification=source-only,checks=[] 非陈旧。"),
    C("internal", "ok", "summary/definition/key_points/formulas/pitfalls 对尖点、Whittaker 模型、有限例外集与密度阈值一致；三个 related 存在；无自相矛盾的核心断言。超出 cited p.143 的背景注释错误单列在 annotations issue；原书 PDF 本地副本尾部损坏，改用工程 hooks 的逐页 OCR 原文+译本源码+中译成品交叉核对，属可访问一手文本。"),
],
18: [
    C("definition", "issue", "Gaitsgory arXiv:1811.02468v6 PDF p.32–33 / 作者 TeX work/原文/paper.tex:3093-3105：对 λ∈Λpos，def=λ 的局部闭子叠中各 κ^{checkλ} 经 D 分解；原书 p.32 印 D 次数 ⟨λ,checkλ⟩，但同页紧接写 λ=Σ n_i α_i（α_i 正余根）及 (X−x)^λ=∏(X−x)^{(n_i)}，后者子因子次数 n_i，故每个 checkλ 分量除子的次数应为 ⟨λ,checkλ⟩=Σ n_i⟨α_i,checkλ⟩（Dynkin 标号加权），总零点数/映射到乘积对称积的次数为Σn_i=⟨λ,checkρ⟩。原文⟨λ,checkλ⟩是真笔误；卡 pitfalls[0] 诊断正确，但 definition.text/summary 仍把错式当定义，矛盾且未给可形式化的正确公式。"),
    C("theorem", "ok", "除 D 次数外，原文 p.32–33：按 x 外零点阶数局部分层；κ 映射 (ω^{1/2})^{⟨checkλ,2ρ⟩}→…(D)→V^{checkλ}_{P_G}(⟨μ,checkλ⟩x)；def=0=good elswhr；固定μ时 =μx 非拟紧、def≤λ 开并拟紧；∞版本非局部闭、非代数叠。均与卡 key_points/formulas 对应。"),
    C("sources", "issue", "三条 quote 在 v6 原文逐字命中；quote1/2在p.32，quote3 Remark4.2.3在p.33，卡 sources[2].pages=[32]少1。三个 anchor 都只指中译04a_global.tex:78的空 \\sssec{}，不覆盖各自正文/引文（应约:80-81、:90-95、:110-120）；B4不达标。四个 related 存在；无 verification。"),
    C("internal", "issue", "卡自身 pitfalls[0] 已说 D 的正确次数应 checkρ，但 definition.text 与 summary 仍断言 ⟨λ,checkλ⟩，一个字段内自相矛盾，不能直接形式化；其余定义/公式/引理公式一致。无 verification 可陈旧。"),
],
19: [
    C("definition", "ok", "FLN arXiv:1003.4578v2 PDF p.4（印刷4）原文：自守Galois群太大无用；更有用的是假设 ξ 的像的 Zariski 闭包 λHπ，比 ξ 更基本；要找 F 上约化 H、中心核满射 ψ:^LH→λH⊂λGφ、Ramanujan 型 π_H。卡 summary/definition/notation 的方向、Ramanujan 型、中心核均正确；几乎处处条件见 formula issue。"),
    C("formula", "issue", "原文 p.4 在展示 {A(πv)}={ψ(A(πH,v))} 后明确写 “pour presque tout v”（对几乎所有 v；译本 s02-sec1.tex:24–26 也译出）。卡 formulas[2] 只写等式，未带准量词/例外有限位集，等于把匹配加强到所有位，漏关键条件。"),
    C("sources", "issue", "source A pages=[4,4]、section §1、anchor A p.4正确；quote Plus utiles… 在原文 p.4命中（PDF文字层 λ 与 Hπ间多空格属抽取）。sources[1] 是本库已改写概念卡 lbook04/concept/ch11-functoriality，不是一手/权威来源，且 §11/pages[1,1]/B p.1 与该卡实际信息不符，应删。pitfalls[1] 的 p.16 应为 p.14，且原文讲 q^{n/2} 嵌入的符号歧义，非 Zariski 闭包随基域改变。"),
    C("internal", "issue", "key_points[2] 把原文明说 “difficulté mineure / cela n'a aucune importance” 的“λH不必是某约化群L群”升级为中心困难；原文 p.9 的关键困难是需证明嵌入/映射的函子性。三个 related 均存在；无 verification。pitfalls[2] 的 λHπ=^LG⇒H=G 过强，只宜写与 G 中心同源/不存在更小对偶群，作为 formalization_notes 提醒，不另计 issue。"),
],
20: [
    C("definition", "issue", "Witten arXiv:0905.2720v1 PDF/印刷 p.21–22（偏移0）：Γ_k 元素为 TN_k 上 unitary line bundle L，带 anti-selfdual、square-integrable curvature，且连接限制在 μ:TN_k→R³ 的无穷远纤维上平凡；离散阿贝尔群，二次型 (L,L)=−∫F∧F/4π²，Γ_k≅Z^k 对应 Σy_i²/U(k)权格，H̃³(W×TN_k,Z)=H¹(W,Z)⊗Γ_k。summary/key_points/formulas 正确，但 definition.text 三处把 Γ_k 的 LaTeX 转义成双反斜杠，见 issue。"),
    C("formula", "issue", "原文 p.22 给出 (L,L)=−∫F∧F/4π² 后明确对应正平方和 y_1²+…+y_k²；按原文定向 ASD 曲率 F∧F=−|F|²dvol≤0，减号使之正定。卡 formulas 与 definition 写平方和正确，但 pitfalls[1] 称“负定”与原文和卡内正文相反，漏负号会变号，保留负号也仍正定。"),
    C("sources", "issue", "本地 SY02-62 工程 source.pdf 与 arXiv:0905.2720v1 同为30页；pages/pdf_pages=[22]包含quote句及二次型，但 definition 从 p.21 末段开始，sources[0].pages仅[22]漏定义首页p.21，provenance 自己写p.21–22。quote 与 work/pages/p022.txt:14-16逐字一致，anchor正确。related三目标均存在；verification=source-only、checks=[]非陈旧。"),
    C("internal", "issue", "definition.text 的 Γ_k 被 JSON 双重转义（解析值两反斜杠），title/summary/key_points/formulas 正常；pitfalls[1] 负定与 definition 正平方和冲突；其余 summary↔definition↔key_points一致。"),
],
}


NOTES = {
1: "一手指本：datasets/_audit/third_party_2026-11-26/tmp/sources/kw06.pdf（arXiv:hep-th/0604151v3，231页），PDF页=印刷页+1；本卡引用印刷pp.70,71,76,77=PDF pp.71,72,77,78。E1直接核对；Table2、S矩阵、Ξ恒等均已复算。",
2: "一手指本：datasets/_audit/third_party_2026-11-26/tmp/sources/kshms.pdf（arXiv:math/0011041v2，66页），PDF=印刷，p.25=Definition7；并下载同版e-print到%TEMP%/dv1220_kshms_src/mirror-final-2.tex核对源公式:1403-1411。内层下标笔误确实存在且卡/译本已改对；但外层求和i+j=n+1,0≤l≤i系原作者公式自带的范围错误，卡未修，导致元数矛盾，critical。",
3: "一手指本：Frenkel, Gauge theory and Landau duality? 正确题名 Gauge theory and Langlands duality，Séminaire Bourbaki no.1010，arXiv:0906.2747v1，32页；PDF=印刷页。E1原PDF核对§6.1/6.2标题与pp.23-25。证明理由的O₂不可约表示分类用基础表示论独立反驳；不改卡。",
4: "一手底本：Seidel, Fukaya Categories and Picard–Lefschetz Theory, EMS 2008，334 PDF页，印刷1–326，PDF=印刷+8（本地 D:/moved/归档/01_镜像对称与同调镜像对称/Seidel_Fukaya_修订版01_中文译注/原文_Seidel_FukayaCategoriesAndPLT.pdf）。Definition/式(1.2)在PDF pp.16-17=印刷pp.8-9；p.3（PDF11）确为Introduction。原书PDF直接核对。",
5: "底本为李思《量子力学与几何》第5章中译项目 SY07-03；本集约定pages=印刷，pdf_pages=印刷+1，ch05a.tex的%[原文 p.251]/p.252/p.253可定位。无仓内原书PDF/外部可替代原版时，按playbook §4.2列出的中译源码逐式核验并用独立矩阵乘法复算；原书版权页不入仓。",
6: "一手指本：Fargues arXiv:1602.00999v1《Geometrization of the local Langlands correspondence: an overview》，46页，PDF=印刷（本地 _dv_work/2026-12-13/src/fargues_1602.00999.pdf），并用作者e-print Geometrization_review.tex核对。重大发现：arXiv v1 p.15自身把函数方程写成ξ/π，按Π⁺定义应为π/ξ；卡继承原文erratum，故仍判critical。权空间O(Y)^{ξφ=π^{d−1}}的ξ因子也被卡改成局部化下标。",
7: "一手指本：Witten arXiv:0902.0948v2（64页；本地 Downloads/daily_verify_src/0902.0948.pdf；另作者e-print TNsx.tex）。本集META/notes/excerpts明确pages=PDF页；PDF=印刷+1，故sources [6]/[10]/[20]=印刷[5]/[9]/[19]。公式(2.9)(2.14)(2.35)(2.36)系逐项重算；引文命中。仅节名与summary记号问题。",
8: "一手指本：Miličić《Lectures on the Algebraic Theory of D-Modules》原英PDF dmod.pdf，149页，印刷=PDF−6，其PDF pp.19-20=印刷13-14含Prop3.9全/3.10及证明；中译源码chap1.tex:443-503与英文逐句一致。但卡片book写中译校订批注本（成品PDF153页）：印刷13/14=PDF17/18，卡pdf_pages[19,20]是英文底本物理页，对所指中译本错位2页，minor。数学正文与proof独立复算正确，summary“两者可加”major。",
9: "一手指本：Heckman–Morrison–Vafa arXiv:1312.5746v3，47 PDF页；印刷=PDF−1（PDF3页脚2）。本地底本 SY03-63_底本_1312.5746.pdf 与作者源码 源码_原文/onezeroFINALv3.tex（SHA256与arXiv e-print一致）双核。3条quote命中；n=9的g₃是原文例句，n=10/11不能沿用同一三次式。",
10: "一手指本：英文 Clay Math Proc.4 en.pdf PDF pp.348-350（页脚印刷335-337）Theorem15.4及注；中译 zh.pdf PDF339/340=印刷326/327，偏移+13。中译quote在p339（PDF）命中；定理全部在p326，p327已是“注。”。卡数学全部通过，仅page_note末句与页码口径中的pdf_pages属中译成品；无critical。",
11: "一手指本：Chen–Zhu arXiv:1403.3981v3 作者原TeX 08_source_code/SY02-53/工程文件/work/原文/main.tex:2127-2135，PDF p.32=印刷32；编译Remark4.2.4及(nu)编号经subagent提供的arXiv PDF核对。中译源码04_mult.tex:118-122对应。公式逐符号一致，pass。",
12: "一手指本：Anschütz 2020 lecture notes，датasets/_audit/third_party_2026-11-26/tmp/sources/anschuetz2020.pdf，103页，PDF=印刷；Theorem5.5及推论p.41原文，归一化p.40/44。quote在工程逐页p041.txt逐字命中，含U+FB01连字与原文拼写。pass。",
13: "一手指本：Hausel, Enhanced mirror symmetry for Langlands dual Hitchin systems, Proc.ICM2022 Vol3印刷2228–2249（22页）；正式PDF=印刷p.2227+N，作者TeX HauselICM-arxiv.tex（arXiv2112.09455v2）编号一致。定义3.4/p.2237、Thm3.5/p.2238、Def3.11/p.2242；真正公式(3.4)(3.5)在p.2241且无关。数学定义/定理/证明sketch通过，仅6个定位符/节号minor。",
14: "一手指本：同上anschuetz2020.pdf，PDF=印刷，p.36–38定义/命题，p.44–45归一化；4条quote在工程p037/p038文本逐字命中（ﬁ连字保留）。数学结论、Gelfand技巧、可数维剩余域证明正确；仅proof第1步冗余写“有限生成域扩张”，step2独立证明k=C，不列为issue，formalization_note提醒删除。pass。",
15: "一手指本：Donagi–Gaitsgory arXiv:math/0005132v3，48 PDF页，PDF=印刷；本地工程 work/底本.pdf p.17 Lemma5.4及proof首句、p.16 §5.3 R^w定义。原PDF文字抽取与arXiv e-print final.tex一致（subagent核对哈希/行）；主公式正确，key_points[0]逐根OR反例W=S₂,w₁=w₂=s,α>0。anchor按dg02 SCHEMA页级锚接受。",
16: "一手指本： Kontsevich–Soibelman arXiv:math/0011041v2，66页，PDF=印刷p.25=Definition7，PDF p.23=Definition3；勘误内容真实。中译ch04.tex:147-170定义7，:166更正下标，:172-176勘误注；卡anchor:207-215实际为定义9拟同构。仅anchor minor。",
17: "一手指本：Kudla, From Modular Forms to Automorphic Representations, in An Introduction to the Langlands Program (Birkhäuser 2004), ch7。本地lbook.pdf尾部损坏无法渲染/抽取；使用同工程原书OCR work/en/ch07_raw.txt（BOOK页标完整，PDF=BOOK+4）＋原书页面图线索＋中译ch07.tex交叉核对。raw BOOK140 Definition2.2、pp.141-143 Thms2.5/2.6/Whittaker段、p.149 §5 Euler乘积。主数学正确；2条minor（漏定义页、背景注释错述§5）。",
18: "一手指本：Gaitsgory arXiv:1811.02468v6，82 PDF页，PDF=印刷；本地 _dv_work/2026-12-13/src/whittaker_1811.02468v6.pdf、作者TeX 工程文件/work/原文/paper.tex（与e-print main.tex相同）及中译04a_global.tex。p.32–33 §4.2。D次数原文确为真笔误；checkλ是表示权/Dynkin标号，不是总零点数；形式化定义需用checkρ。定义正文仍用错式→major；另有anchor、pages minor。",
19: "一手指本：FLN arXiv:1003.4578v2法文，54 PDF页，PDF=印刷；本地 _dv_work/2026-12-13/src/fln_1003.4578v2.pdf 与 arXiv e-print main.tex。p.4定义（含pour presque tout v）、p.9 minor/key difficulty、p.14符号歧义。卡核心方向正确但formula漏几乎处处（major），另有3条minor：主次颠倒、p16错引、内部卡当source。",
20: "一手指本：Witten arXiv:0905.2720v1，30 PDF页，PDF=印刷；本地 SY02-62 工程 source.pdf 与 arXiv e-print main.tex（subagent下载，行号核对）及work/pages/p021,p022。Γ_k定义起p.21至p.22，二次型正定平方和；pitfalls[1]称负定反原文/正文（major）；pages漏p21、definition.text JSON双反斜杠各minor。",
}


FORMAL = {
1: ["变量类型先固定有限维半单 G 及复曲线 C、Hitchin 模空间 M_H；镜像等价是二维拓扑量子场论/导出范畴层面的等价，不是复流形同构。", "形式化核心是 S: Ψ↦−1/(n_gΨ) 在 {0,∞} 的交换及复合 I 后 B_J(G) 与 A_J(^LG) 的等价；物理对偶本身属未形式化输入。"],
2: ["固定 k 为 Z-分次交换结合环、对象类 C 及横截类 C_n^tr；Hom(X,Y) 仅当 (X,Y)∈C_2^tr 有定义，m_n 对 C_{n+1}^tr 有定义，是 n 元运算、次数 2−n。", "复合方程必须同时修两处：内层下标 m_j(a_l,…,a_{l+j−1}),a_{l+j}；外层范围 i+j=n+2、0≤l≤i−1，使外层 m_i 恰收 i 个输入。保留 ε(l,j) 的 Koszul 符号。n=0 的唯一项应为 m_1(m_1(a_0))=0；n=1 才得三阶 Leibniz 关系。原PDF与e-print的范围也错，不能以作者原文为由照抄。"],
3: ["先固定 LG=PGL₂、Z₂-轨形点、E约化到O₂及两个不可约B-膜B±；W_x作用(6.2)是线性映射，B±非本征而直和B₊⊕B₋是。", "F₁,F₂的分数Hecke性质是镜像对偶的预测/[FW]理论，卡本身标sketch；一般群只推广定义/概念，不可当作已证定理输入。proof中O₂不可约表示分类句必须删改。"],
4: ["取系数域 K 上 Z-分次向量空间 A=⊕A^k，μ^d 为次数2−d多重线性映射；d=1,2关系可由星号 ⋆_r 直接展开，已复算。", "这套公式用 Seidel 的 bar-convention；形式化时显式声明 [k] 移位方向（原书[1]把分次向下移）和 Koszul符号，不要换成常见 (-1)^{r+st} 约定。", "原文为整本书的 §1，正式引用需用 PDF p.16–17=印刷p.8–9；p.3是引言。"],
5: ["V有限维实辛空间 dim V=2n，ω非退化反对称；φ∈Sp(V) 定义保ω。分块需明确 φ=[[A,B],[C,D]] 四个 n×n 实矩阵，公式左端与条件中统一用 C。", "若形式化命题5.1.7，g_J正定、J^2=−1、ω相容及三个交等式要显式；Sp(2n)=SL(2n)?不，是n=1时Sp(2)=SL(2)（实2维），不要误推广。"],
6: [r"取 φ(π)=π、φ(a)=a^q；Π⁺(ξ)=∏_{n≥0}(π−a^{q^n})/π 收敛。由 φ(Π⁺)=(π/ξ)Π⁺，不得把因子取倒数；原文v1的ξ/π应登记erratum。", r"权空间是 {f∈O(Y): ξφ(f)=π^{d−1}f}，记 O(Y)^{ξφ=π^{d−1}}，不是局部化后φ的特征值π^{d−1}。不等特征命题1.31需显式先乘A中单位使 ξ∈π+W_{O_E}(R°°)。", "Σ_{k∈Z}φ^{k*}D 是 X^ad 上φ-不变Cartier除子的形式/直和记法，不是Y_S上收敛的普通级数。"],
7: ["区分环境仿射HL空间 𝒲=(X(y),A(y),H) 与有限维超Kähler商 W=𝒲///G；G={g:I→U(1)|g(0)=1}，G★ 另要求 g(2πR)=1。", "可严格复算的是两阶段商度量：G★切片 A=α/(2πR)、X常值给平坦 (2.14)，U(1)作用(ψ,θ)→(ψ+t,θ+t)，消去dθ得(2.36)，再与(2.1)(2.2)比较。θ周期4π与系数约定绑定。", "T-对偶与E0无模属于物理输入，Lean命题只能条件化这些前提；不要把完整物理推导当纯数学定理。"],
8: ["固定滤过环(D,D_n)、D0与有限生成D-模M；λ是可加且非负（并按eλ∈N需整值）函数。M=0时约定dλ(0)=0或−∞，避免deg零多项式未定义。", "Prop3.9: dλ(M)=max(dλ(M′),dλ(M″))；仅当三者维数相等时eλ(M)=eλ(M′)+eλ(M″)。summary必须补这两个限定，不能写两者可加。", "Prop3.10: φ为D自同构且φ(D0)=D0；F_p tildeφ(M)=F_{dp}M只是滤过，未必好，须用3.6取更细好滤过F′比较次数；不要断言重数不变。"],
9: ["可形式化的是局部几何/次数：y²=x³+z′z⁵、z′z⁵总次数6、f₄/g₆分别4/6次齐次、z=0七膜E8味；六维SCFT存在是物理背景。", "小瞬子零点：只对n=9写g₃(z′)三次多项式；若写n=10,11通式应为g_{12−n}（2次、1次），并注明这是由吹胀计数补足而原文未给这两式。", "区分同一奇点的不同Weierstrass表述是不相关形变，不是不同理论；吹胀后−n曲线的自交数变为−12且新增12−n条−1。"],
10: ["固定 q=p^n，A取同源类范畴Σ(AV⁰(F_q))（原文AV是简写/应读AV⁰），π_A为q-Frobenius，右端取Weil q-整数在Gal(Q̄/Q)的共轭类。", "D=End⁰(A)是F=Q[π_A]上中心除代数；inv_v(D)取值Q/Z，v|p分支为 ord_v(π_A)/ord_v(q)·[F_v:Q_p] mod 1，实位1/2，其他0；dim公式2dim A=[D:F]^{1/2}[F:Q]。", "证明状态保持cited：除surjectivity外Tate，满射Honda用10.10(Shimura–Taniyama)；实位条件π=±√p^n（±见译注92）。"],
11: [r"固定约化群G、光滑射影曲线C、B基底及P（适当Jacobie数据）；a=m∘(AJ^P×id)定义域 (tildeC×X_bullet)×_B P，像在P×_B P后乘到P。", r"θ_m是P上乘性1-形式；breveν是在对偶群重复nu:tildeC×X^check→T*C的映射。右端breveν*(ω_C)⊠θ_m是曲线因子与P因子的外张量，等式为典范1-形式拉回恒等式，无系数/twist。", "G=GL_n时为[BB,Theorem4.12]的变体，原文只作为对照；不是一般情形的证明替代。"],
12: ["先固定有限素数集S、不可约V⊆S_k及Hecke特征系统e={ã_p,b̃_p}_{p∉S}；等价类=在某个更大的有限例外集外一致。命题是 ∀V W, HasSystem(V,e)→HasSystem(W,e)→V=W，不是存在性。", "存在性须另用newform/Atkin–Lehner–Casselman；归一化ã_p=p a_p（p.44-45）不是经典a_p。深层[GH19,Thm11.7.2]与稠密性[Thm6.5.1]未在笔记证明，是外部未形式化输入，卡gap状态诚实。"],
13: ["固定G=GL_n、光滑射影曲线C、Hausel的M semistable Higgs丛、T=C×按(E,Φ)→(E,λΦ)的权；A是Hitchin基底，m_E(t)只对E∈M^{sT}定义。", "χ_T用H^k(RHom)^l的(-1)^k t^{-l}，不要反号；m_E(t)=χ_T(Sym T_E^{+*})/χ_T(Sym A*)∈Z(t)。very stable时Theorem3.5给非负系数、回文t^d m(1/t)=m(t)、首一及m_E(1)=m_{F_E}（幂零锥分量重数）。", "m_E(t)多项式与Definition3.11的域扩张次数m_E∈N同名不同物；proof标sketch，原文把多项式性质归[29,Cor5.4]。正式来源需修正所有公式/定理定位符。"],
14: ["固定V为不可约容许GL₂(A_f)-表示，S={p prime: V^{GL₂(Z_p)}=0}有限；p∉S 时局部球Hecke代数在H(GL₂(A_f),K(m)) (p∤m) 中中心，作用V^{K(m)}给σ_{V,p}:H_p→C。", "T_S=H(GL₂(A_f^S),GL₂(hatZ^S))是受限张量积的可数维交换C-代数；Hecke特征系统=极大理想；剩余域为C只需可数Hamel维+代数闭，直接反证：若k/C有超越元则{1/(x−a)}不可数线性无关。不要复制卡proof第1步的“有限生成（作为域）”。", "等价是除有限多个素数外一致；强重数一是另一个定理，由此定义不推出存在性。归一化ã_p=p a_p与b̃_p=中心特征相关。"],
15: [r"固定W有限Weyl群、正根集及T-丛 R_X^α（invariant sheaf的逆）；R_X^w:=⊗_{α>0,w(α)<0}R_X^α 带T作用。", r"Lemma5.4给典范同构 ϖ(w₁,w₂):R_X^{w₁w₂}→w₂^*(R_X^{w₁})⊗R_X^{w₂}，次序不可交换；w^*是X的拉回与T共轭的组合，不只是普通线丛拉回。", r"证明由定义与w^*(R_X^α)≃R_X^{w^{-1}α}合并，含R^{-α}⊗R^α相消；删除key_points[0]的假逐根OR。群律的2-cocycle相容性和一般T-丛版本是后续形式化工作。"],
16: ["勘误对象正确：m_j固定是j元运算；原文PDF印刷p.25 Definition7写m_j(a_l,…,a_{l+j}),a_{l+j+1},…，应为m_j(a_l,…,a_{l+j−1}),a_{l+j},…（与p.23 Definition3和译注ch04.tex:166一致）。", "若用于形式化，应引用定义7源码:147-170与勘误注:172-176，而非卡所写:207-215（定义9拟同构）。保留ε(l,j)与[2−n]移位。"],
17: [r"固定G=GL₂/Q、非平凡加法特征ψ及归一化Haar测度；尖点性使Wφ(g)=∫_{Q\A}φ(n(x)g)ψ(−x)dx收敛。Fourier系数为Wφ(a(ξ)g)，必须显式定义a(ξ)=diag(ξ,1)；卡把a(ξ)g简写为ξg，不能把ξ当中心标量（否则只给ω(ξ)因子，展开不成立）。", r"Whittaker映射φ↦Wφ单射且与右平移交换，给W(π,ψ)≅π。Thm2.5需每局部位不可约容许、几乎处处非分歧且指定球向量；Thm2.6(iii)例外有限，(iv)才放宽到密度<1/8（Ramakrishnan）；重数一JL、强重数一Miyake–Casselman。", "annotations背景文字不是定理前提，且有错；形式化只取Kudla ch7 pp.140–143的定理/定义。原书PDF本地损坏，用原始OCR+译本+PDF页图交叉核对。"],
18: [r"固定G约化、X光滑射影曲线、x∈X、μ∈Λ及λ∈Λ^{pos}=Σ n_iα_i（简单余根非负整锥）；checkλ跑对偶权格支配权，checkρ为其Weyl向量（⟨α_i,checkρ⟩=1）。", r"def=λ各κ^{checkλ}的因子D_checkλ次数是⟨λ,checkλ⟩=Σn_i⟨α_i,checkλ⟩（按Dynkin标号线性组合通用除子D_i）；对应到 (X−x)^λ=∏(X−x)^{(n_i)} 的总次数/零点数是Σn_i=⟨λ,checkρ⟩。原文p.32的D degree⟨λ,checkλ⟩与映射到对称积的n_i总次数矛盾，是真笔误；卡definition/summary仍用错式，须同时改正文并保留pitfall说明。", r"固定μ时=μx不拟紧，def≤λ开并拟紧；def=0=good elswhr是开子叠。所有μ的∞版本只是子函子，不是局部闭嵌入/甚至不是代数叠。若derived group非单连通，原文Remark4.1.2另有闭条件，需纳入假设。"],
19: [r"形式化要把ξ当假设对象、λHπ为条件性定义：在全局中心化子λGφ⊂^LG中取像的Zariski闭包；后续要找F上约化H、满射ψ:^LH→λHπ且核在中心、Ramanujan型π_H，使{A(πv)}={ψ(A(πH,v))}对几乎所有v成立。", "原文明说这些数据(φ,H,πH,ψ)不预期唯一；几乎处处≠所有位，也≠仅在有限个位相等。main difficulty按原文p.9是函子性证明，不是“λH不是某约化群L群”。", "pitfalls[2]的λHπ=^LG⇒H=G过强：中心核满射只给对偶侧中心同源/包含关系；宜写H与G同源或不存在更小对偶H，并将Zariski闭包指定在代数闭域/全局中心化子内。"],
20: [r"固定k≥1、TN_k上unitary线丛L、ASD且L²曲率、连接在无穷远纤维上平凡；Γ_k是这些对象的离散群（按张量积/同构类），不把它误当H²(TN_k,Z)的子群；后者是A_{k−1}=SU(k)根格。", r"二次型(L,L)=−∫_{TN_k}F∧F/4π²整值；按原文定向ASD给F∧F=−|F|²dvol，故该型为正定，Γ_k≅Z^k带Σy_i²，对偶于U(k)权格。若改负定约定必须同时翻转定向与公式并统一，不可保留原式却称负定。", r"应用公式tilde H³(W×TN_k,Z)=H¹(W,Z)⊗Γ_k（W Riemann面，(5.12)）。修JSON时保证解析后是单个\Gamma_k，不是\\Gamma_k（数学模式换行）。"],
}


records = []
for idx, item in enumerate(SAMPLE["items"], 1):
    path = item["path"]
    issues = ISSUES[idx]
    rec = {
        "n": idx,
        "date": DATE,
        "set": item["set"],
        "id": item["id"],
        "path": path,
        "verdict": "issue" if issues else "pass",
        "confidence": "high",
        "checks": CHECKS[idx],
        "issues": issues,
        "unverifiable_aspects": [],
        "notes": NOTES[idx],
        "formalization_notes": FORMAL[idx],
    }
    # Hard gate: decoded card_says, whitespace-removed, occurs in raw card.
    raw_norm = re.sub(r"\s+", "", raw_card(path))
    for j, it in enumerate(issues, 1):
        cn = re.sub(r"\s+", "", it["card_says"])
        if not cn or cn not in raw_norm:
            raise AssertionError("card_says miss %s #%d %s: %r" % (item["id"], j, it["field"], it["card_says"][:160]))
    records.append(rec)

assert len(records) == 20
with open(os.path.join(OUT, "records.jsonl"), "w", encoding="utf-8", newline="\n") as f:
    for rec in records:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

vc = {}
sev = {"critical": 0, "major": 0, "minor": 0}
ac = {}
for rec in records:
    vc[rec["verdict"]] = vc.get(rec["verdict"], 0) + 1
    for it in rec["issues"]:
        sev[it["severity"]] += 1
        ac[it["aspect"]] = ac.get(it["aspect"], 0) + 1
print("WROTE", os.path.join(OUT, "records.jsonl"))
print("verdicts", vc, "issues", sum(sev.values()), sev, "issue cards", sum(bool(r["issues"]) for r in records))
print("aspects", ac)
print("per-card issue counts", {r["n"]: len(r["issues"]) for r in records if r["issues"]})
