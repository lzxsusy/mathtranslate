# -*- coding: utf-8 -*-
"""SY02-133 卡片源数据（唯一真源）。运行后写 cards/concepts/*.json 与 index.jsonl。"""
import io, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(os.path.dirname(os.path.dirname(ROOT)),
                   "08_source_code", "SY02-133_参数叠上的凝聚层（Xinwen Zhu）", "源码")
PROJ = "08_source_code/SY02-133_参数叠上的凝聚层（Xinwen Zhu）"
BOOK = "Xinwen Zhu, Coherent sheaves on the stack of Langlands parameters, arXiv:2008.02998"

def anchor(label, note):
    """在译稿 sec/*.tex 中定位 label 所在环境的行区间。"""
    for fn in sorted(os.listdir(os.path.join(SRC, "sec"))):
        if not fn.endswith(".tex"): continue
        lines = io.open(os.path.join(SRC, "sec", fn), encoding="utf-8").read().split("\n")
        for i, l in enumerate(lines):
            if ("\\label{%s}" % label) in l:
                s = i
                while s > 0 and "\\begin{" not in lines[s]: s -= 1
                e = i
                while e < len(lines)-1 and "\\end{" not in lines[e]: e += 1
                return "%s/源码/sec/%s:L%d-L%d（%s）" % (PROJ, fn, s+1, e+1, note)
    raise SystemExit("label not found: " + label)

def q(text):
    """校验引文逐字存在于英文分片。"""
    for fn in sorted(os.listdir(os.path.join(SRC, "en"))):
        if fn.endswith(".tex") and text in io.open(os.path.join(SRC, "en", fn), encoding="utf-8").read():
            return text
    raise SystemExit("quote not found: " + text[:40])

CARDS = [
# ---------------- §2 ----------------
dict(slug="derived-representation-space", label="D: der hom space", sec="§2.1", pages=[7],
 title="导出表示空间 $\\mR_{\\Ga,M}$",
 aliases=["derived representation space", "R_{Γ,M}"],
 summary="对幺半群 $\\Ga\\in\\Mon(\\Spc)$ 与仿射群概形 $M$，用映射空间把「$\\Ga$ 到 $M$ 的同态」参数化成导出仿射概形 $\\mR_{\\Ga,M}$，它是全篇参数空间的母体。",
 question="如何把「群同态 $\\Ga\\to M(A)$」变成一个几何对象，并保留导出结构？",
 definition=dict(text="对 $\\Ga\\in\\Mon(\\Spc)$，定义 $\\mR_{\\Ga,M}\\colon\\CA_\\Lambda\\to\\Spc$ 为 $A\\mapsto \\Map_{\\Mon(\\Spc)}(\\Ga,M(A))$。$\\Ga$ 与 $M$ 都经典时，截断 ${}^{cl}\\mR_{\\Ga,M}$ 即通常的同态概形。",
   notation="$\\mR_{\\Ga,M}$；经典截断 ${}^{cl}\\mR_{\\Ga,M}$；$\\CA_\\Lambda=\\Ani(\\CA^\\heart_\\Lambda)$"),
 key_points=["取值于 $\\Spc$，故是导出仿射概形而非普通概形；$\\pi_0$ 恢复经典同态空间。",
   "定义只用 $M(A)$ 的幺半群结构，$M$ 不必是群，从而统一处理表示空间与参数叠。",
   "对单纯幺半群（如 $\\FM(I)$）逐字适用，无需额外假设。"],
 formulas=["\\mR_{\\Ga,M}(A)=\\Map_{\\Mon(\\Spc)}(\\Ga,M(A))"],
 theorems=[dict(name="定义 2.8", kind="定义", statement="对 $\\Ga\\in\\Mon(\\Spc)$ 定义 $\\mR_{\\Ga,M}(A)=\\Map_{\\Mon(\\Spc)}(\\Ga,M(A))$。",
   proof=dict(status="none", steps=[], gap_note=""), source="定义 2.8 / 底本 p.7")],
 pitfalls=["把 $\\mR_{\\Ga,M}$ 当成经典同态概形：只有截断 ${}^{cl}$ 才是闭子概形，导出结构记录「方程不构成正则序列」的信息。",
   "$\\Map$ 是 $\\Spc$ 中的映射空间，不是集合；写成集合会丢掉高阶同伦。"],
 related=["sy02-133/concept/free-monoid-approximation", "sy02-133/concept/continuous-representation-space"],
 quote="For $\\Ga\\in \\Mon(\\Spc)$, we define", note="定义 2.8 与公式 (2.3)",
 provenance="据底本定义 2.8 改写，公式沿用原文记号。"),

dict(slug="free-monoid-approximation", label="P: appr by free", sec="§2.1", pages=[8],
 title="用自由幺半群逼近 $\\mR_{\\Ga,M}$",
 aliases=["free monoid resolution", "Proposition 2.10"],
 summary="用自由幺半群 $\\FM(I)$ 的正合分解把 $\\mR_{\\Ga,M}$ 写成 $M^I$ 的极限，从而证明它是导出仿射概形，并给出函数环的余极限表达。",
 question="$\\mR_{\\Ga,M}$ 为什么是可表示的，它的函数环如何计算？",
 definition=dict(text="存在自然同构 $\\mR_{\\Ga,M}\\cong \\varprojlim_{(\\FFM/\\Ga)^{\\on{op}}} M^I$，极限在 $\\mathbf{DAff}_\\Lambda$ 中取；于是 $\\Lambda[\\mR_{\\Ga,M}]\\cong \\varinjlim_{\\FFM/\\Ga}\\Lambda[M^I]$。",
   notation="$\\FFM$：自由幺半群范畴；$(\\FFM/\\Ga)^{\\on{op}}$：切片范畴的反范畴"),
 key_points=["极限在导出仿射概形范畴中取，因此直接给出可表示性。",
   "函数环一侧方向相反：几何的极限对应代数的余极限。",
   "该表示是自由分解的直接推论，不依赖 $\\Ga$ 的具体结构。"],
 formulas=["\\mR_{\\Ga,M}\\cong \\varprojlim_{(\\FFM/\\Ga)^{\\on{op}}} M^I",
   "\\Lambda[\\mR_{\\Ga,M}]\\cong \\varinjlim_{\\FFM/\\Ga} \\Lambda[M^I]"],
 theorems=[dict(name="命题 2.10", kind="命题", statement="存在自然同构 $\\mR_{\\Ga,M}\\cong \\varprojlim_{(\\FFM/\\Ga)^{\\on{op}}} M^I$，从而 $\\mR_{\\Ga,M}$ 可表示为导出仿射概形。",
   proof=dict(status="cited", steps=[], gap_note="证明在底本 §2.1（用推论 2.9 的自由分解），本卡不复述。"),
   source="命题 2.10 / 底本 p.8")],
 pitfalls=["把极限与余极限写反：几何取 $\\varprojlim$，函数环取 $\\varinjlim$。",
   "指标范畴忘了取反：$\\FFM/\\Ga$ 上的极限要看成 $(\\FFM/\\Ga)^{\\on{op}}$ 上的图。"],
 related=["sy02-133/concept/derived-representation-space", "sy02-133/concept/cotangent-complex"],
 quote="which in particular implies the representability of $\\mR_{\\Ga,M}$ as a derived affine scheme",
 note="命题 2.10 前的引导句"),

dict(slug="cotangent-complex", label="P: cotan frame", sec="§2.2", pages=[11],
 title="表示空间的余切复形",
 aliases=["cotangent complex", "Proposition 2.15"],
 summary="当 $M$ 是光滑仿射群概形时，$\\mR_{\\Ga,M}$ 的余切复形典范同构于约化链复形 $\\overline{C}_*(\\Ga,{}_\\Ga\\Ad^*)[-1]$，把形变理论写成群上同调。",
 question="$\\mR_{\\Ga,M}$ 的形变由什么控制？",
 definition=dict(text="设 $M$ 为 $\\Lambda$ 上仿射光滑群概形。对任意 $\\Ga$，$\\mR_{\\Ga,M}$ 的余切复形典范同构于 $\\overline{C}_*(\\Ga,{}_\\Ga\\Ad^*)[-1]$。",
   notation="$\\overline{C}_*$：约化链复形；${}_\\Ga\\Ad^*$：$\\Ga$ 经 $\\Ad^*$ 作用的余伴随表示；$[-1]$ 为平移"),
 key_points=["同构含一个 $[-1]$ 平移，来自导出仿射概形的余切复形约定。",
   "$\\Ga$ 的作用经余伴随表示进入，而非平凡作用。",
   "光滑性假设只加在 $M$ 上，$\\Ga$ 任意。"],
 formulas=["\\bL_{\\mR_{\\Ga,M}}\\cong \\overline{C}_*(\\Ga,{}_\\Ga\\Ad^*)[-1]"],
 theorems=[dict(name="命题 2.15", kind="命题", statement="若 $M$ 为 $\\Lambda$ 上仿射光滑群概形，则对每个 $\\Ga$，$\\mR_{\\Ga,M}$ 的余切复形同构于 $\\overline{C}_*(\\Ga,{}_\\Ga\\Ad^*)[-1]$。",
   proof=dict(status="cited", steps=[], gap_note="证明在底本 §2.2，用余切复形与链复形的比较，本卡不复述。"),
   source="命题 2.15 / 底本 p.11")],
 pitfalls=["漏掉 $[-1]$ 平移，或把它错记成 $[1]$。",
   "把 ${}_\\Ga\\Ad^*$ 当成平凡系数：$\\Ga$ 的作用必须保留。"],
 related=["sy02-133/concept/derived-representation-space", "sy02-133/concept/tame-parameter-stack"],
 quote="Assume that $M$ is an affine smooth group scheme over $\\Lambda$.", note="命题 2.15 的假设句"),

dict(slug="continuous-representation-space", label="D: cont rep sp", sec="§2.4", pages=[20],
 title="连续表示空间 $\\mR^c_{\\Ga,M}$",
 aliases=["continuous representation space", "Definition 2.38"],
 summary="对局部投射有限群 $\\Ga$，把连续函数复形 $C_{cts}(\\Ga^\\bullet,A)$ 与 $\\mO_E[M^\\bullet]$ 的映射空间作为定义，再对 $r$ 取余极限，得到连续表示空间。",
 question="如何把「连续同态 $\\Ga\\to M(A)$」几何化？",
 definition=dict(text="定义 $\\mR^c_{\\Ga,M_r}(A)=\\on{Map}_{\\CA^\\Delta_{\\mO_E}}\\bigl(\\mO_{E,r}[M^\\bullet],C_{cts}(\\Ga^\\bullet,A)\\bigr)$，并对 $r$ 取余极限得 $\\mR^c_{\\Ga,M}=\\varinjlim_r\\mR^c_{\\Ga,M_r}$，其结构态射打到 $\\Spf\\mO_E$。",
   notation="$C_{cts}$：连续函数复形；$\\mO_{E,r}=\\mO_E/\\varpi^r$；$\\Ga^\\bullet$：单纯替换"),
 key_points=["连续性通过 $C_{cts}(\\Ga^\\bullet,A)$ 进入，而不是对离散同态加条件。",
   "$\\mR^c_{\\Ga,M}$ 是归纳概形，结构态射落在形式谱 $\\Spf\\mO_E$ 上。",
   "$r$ 层版本 $\\mR^c_{\\Ga,M_r}$ 才是可计算的有限层对象。"],
 formulas=["\\mR^c_{\\Ga,M_r}(A)=\\on{Map}_{\\CA^\\Delta_{\\mO_E}}\\bigl(\\mO_{E,r}[M^\\bullet],C_{cts}(\\Ga^\\bullet,A)\\bigr)",
   "\\mR^c_{\\Ga,M}=\\varinjlim_r \\mR^c_{\\Ga,M_r}"],
 theorems=[dict(name="定义 2.38", kind="定义", statement="按上述公式定义 $M$-值连续表示空间 $\\mR^c_{\\Ga,M_r}$ 及其余极限 $\\mR^c_{\\Ga,M}$。",
   proof=dict(status="none", steps=[], gap_note=""), source="定义 2.38 / 底本 p.20")],
 pitfalls=["把 $\\mO_{E,r}$ 与 $\\mO_E$ 混用：先定义在 $r$ 层再取余极限。",
   "把 $\\mR^c_{\\Ga,M}$ 当成有限型概形：它通常是无限型的归纳概形（见反例 2.50）。"],
 related=["sy02-133/concept/derived-representation-space", "sy02-133/concept/bad-moduli-example"],
 quote="Now we can give the definition of $\\mR^c_{\\Ga,M_r}$.", note="定义 2.38 前的引导句"),

dict(slug="bad-moduli-example", label="E: disc cont moduli", sec="§2.4", pages=[26],
 title="连续表示空间可以几何很差",
 aliases=["Example 2.50", "torsion points"],
 summary="取 $\\Ga=\\widehat{\\bZ}$、$M=\\bG_m$，连续表示空间就是 $\\bG_m$ 全部挠点之并，即无穷多个形式邻域的无交并；说明连续表示空间一般没有好的整体几何。",
 question="连续表示空间为什么不能直接当参数叠用？",
 definition=dict(text="设 $\\Ga=\\widehat{\\bZ}$。若 $M=\\bG_m$，则 $\\mR^c_{\\Ga,M}\\cong\\sqcup_x(\\bG_m)_x^\\wedge$（$x$ 取遍 $\\bG_m\\otimes\\kappa_E$ 的闭点）。对分裂连通约化群 $M$，$\\mR^c_{\\Ga,M}\\cong M\\times_{M/\\!\\!/M}(\\sqcup_x(M/\\!\\!/M)_x^\\wedge)$。",
   notation="$(\\bG_m)_x^\\wedge$：$x$ 处的形式完备化；$M/\\!\\!/M$：伴随商"),
 key_points=["挠点集在 $\\bG_m$ 中不构成有限型子概形，故 $\\mR^c$ 是无限型的。",
   "每个连通分支是闭点的形式邻域，分支之间没有代数关系。",
   "这正是后文要用 $\\Loc$ 把这些形式邻域「粘」起来的原因。"],
 formulas=["\\mR^c_{\\widehat{\\bZ},\\bG_m}\\cong\\bigsqcup_x(\\bG_m)_x^\\wedge"],
 theorems=[dict(name="例 2.50", kind="例", statement="$\\Ga=\\widehat{\\bZ}$、$M=\\bG_m$ 时 $\\mR^c_{\\Ga,M}$ 是全部挠点之并，同构于 $\\sqcup_x(\\bG_m)_x^\\wedge$。",
   proof=dict(status="none", steps=[], gap_note=""), source="例 2.50 / 底本 p.26")],
 pitfalls=["误以为 $\\mR^c$ 是 $\\bG_m$ 的闭子概形：挠点之并不是闭的，也不有限型。",
   "把形式完备化当成普通开邻域。"],
 related=["sy02-133/concept/continuous-representation-space", "sy02-133/concept/tame-parameter-stack"],
 quote="Let us consider the simplest case when $\\Ga=\\widehat{\\bZ}$.", note="例 2.50 开头"),
]

CARDS += [
# ---------------- §3 ----------------
dict(slug="tame-parameter-stack", label="P: tame stack", sec="§3.1", pages=[17],
 title="驯顺商 $\\Ga_q$ 的表示空间是 l.c.i.",
 aliases=["tame stack", "Proposition 2.33"],
 summary="设 $\\Lambda$ 为 $\\bZ[1/p]$ 上的 Dedekind 整环，则驯顺商 $\\Ga_q$ 的表示空间没有导出结构：它是维数 $\\dim M^\\circ$ 的等维、平坦、局部完全交概形，对偶复形平凡。",
 question="驯顺参数（$\\Ga_q$ 的表示）的空间几何品性如何？",
 definition=dict(text="设 $\\Lambda$ 是 $\\bZ[1/p]$ 上的 Dedekind 整环，则 $\\mR_{\\Ga_q,M}={}^{cl}\\mR_{\\Ga_q,M}$；它是等维的、维数为 $\\dim M^\\circ$、在 $\\Lambda$ 上平坦、局部完全交，且相对对偶复形平凡。",
   notation="$\\Ga_q$：驯顺商；$M^\\circ$：单位分支"),
 key_points=["「$\\mR={}^{cl}\\mR$」表示没有非平凡导出结构，这是驯顺情形的关键。",
   "三条几何性质（等维、平坦、l.c.i.）合起来给对偶复形平凡。",
   "假设要求 $p$ 在 $\\Lambda$ 中可逆且 $\\Lambda$ 是 Dedekind 整环。"],
 formulas=["\\mR_{\\Ga_q,M}={}^{cl}\\mR_{\\Ga_q,M},\\qquad \\dim=\\dim M^\\circ"],
 theorems=[dict(name="命题 2.33", kind="命题", statement="$\\Lambda$ 为 $\\bZ[1/p]$ 上 Dedekind 整环时，$\\mR_{\\Ga_q,M}$ 等于其经典截断，等维、平坦、局部完全交，对偶复形平凡。",
   proof=dict(status="cited", steps=[], gap_note="证明在底本 §2.4 末（用 $\\Ga_q$ 的结构与几乎有限性），本卡不复述。"),
   source="命题 2.33 / 底本 p.17")],
 pitfalls=["对野分歧群 $\\Ga$ 也断言无导出结构：本命题只对驯顺商 $\\Ga_q$ 成立。",
   "漏掉「$\\Lambda$ 是 Dedekind 整环」或「$p$ 可逆」的条件。"],
 related=["sy02-133/concept/derived-representation-space", "sy02-133/concept/global-parameter-stack"],
 quote="Let $\\Lambda$ be a Dedekind domain over $\\bZ[1/p]$.", note="命题 2.33 的假设句"),

dict(slug="vanishing-cohomology-conjecture", label="Conj: vanishing O", sec="§3.3", pages=[37],
 title="参数叠上结构层的高阶上同调消没",
 aliases=["Conjecture 3.14", "H^i(Loc,O)=0"],
 summary="猜想参数叠 $\\Loc_{{}^cG,F,\\iota}$ 的结构层没有正次数上同调；这是把 $\\hat G$-不变量函子非正合性带来的障碍消掉，使整体截面可以替代不变量。",
 question="$\\Gamma(\\Loc,\\mO)$ 能否在导出意义下直接当作不变量环使用？",
 definition=dict(text="对每个 $i\\ge 1$，$H^i\\Gamma(\\Loc_{{}^cG,F,\\iota},\\mO)=0$。",
   notation="$\\Loc_{{}^cG,F,\\iota}$：沿 $\\iota$ 拉回的局部参数叠；$\\mO$：结构层"),
 key_points=["若成立，则 $\\Gamma$ 与取 $\\hat G$-不变量在导出意义下一致。",
   "底本脚注指出：当 $\\ell$ 不太小时已由 Fargues–Scholze 证明。",
   "它是猜想 4.24 中「用整体截面实现 Hecke 代数」的技术前提。"],
 formulas=["H^i\\Gamma(\\Loc_{{}^cG,F,\\iota},\\mO)=0\\quad(i\\ge1)"],
 theorems=[dict(name="猜想 3.14", kind="猜想", statement="对每个 $i\\ge1$，$H^i\\Gamma(\\Loc_{{}^cG,F,\\iota},\\mO)=0$。",
   proof=dict(status="none", steps=[], gap_note=""), source="猜想 3.14 / 底本 p.37")],
 pitfalls=["把猜想当成已证定理：一般 $\\ell$ 情形仍开放；$\\ell$ 不太小时由 [FS] 证明。",
   "忽略「导出整体截面」与「$\\hat G$-不变量」的区别。"],
 related=["sy02-133/concept/coherent-sheaf-conjecture", "sy02-133/concept/tame-parameter-stack"],
 quote="For every $i\\geq 1$, $H^i\\Gamma(\\Loc_{{}^cG,F,\\iota},\\mO)=0$.", note="猜想 3.14 的陈述"),

dict(slug="langlands-duality-tori", label="C: LL for tori", sec="§3.2", pages=[39],
 title="环面的 Langlands 对偶",
 aliases=["Conjecture 3.18", "Poincare line bundle"],
 summary="猜想存在 $\\Tor_{T,\\iso_F}\\times\\Loc_{{}^cT,F}$ 上的 Poincaré 线丛，给出 Picard 叠的同构 $\\Tor_{T,\\iso_F}\\cong\\Loc_{{}^cT,F}^\\vee$；这是非阿局部域上环面的局部 Langlands 对偶。",
 question="环面的局部 Langlands 对偶在叠层面怎样陈述？",
 definition=dict(text="存在 $\\Tor_{T,\\iso_F}\\times\\Loc_{{}^cT,F}$ 上的自然 Poincaré 线丛，诱导 Picard 叠的同构 $\\Tor_{T,\\iso_F}\\cong\\Loc_{{}^cT,F}^\\vee$。",
   notation="$\\Tor_{T,\\iso_F}$：$(\\mE,\\varphi)$ 构成的 Picard 群胚，$\\mE$ 为 $\\breve F$ 上 $T$-torsor，$\\varphi:\\mE\\simeq\\sigma^*\\mE$；$\\Loc^\\vee$：对偶 Picard 叠"),
 key_points=["$\\Tor_{T,\\iso_F}$ 被视为 $\\bZ[1/p]$ 上的常值 Picard 叠。",
   "$\\Loc_{{}^cT,F}^\\vee=\\underline{\\Hom}(\\Loc_{{}^cT,F},\\bB\\bG_m)$ 分类乘法线丛。",
   "该猜想是环面情形 LLC 的精确陈述，不含表示论。"],
 formulas=["\\Tor_{T,\\iso_F}\\cong\\Loc_{{}^cT,F}^\\vee"],
 theorems=[dict(name="猜想 3.18", kind="猜想", statement="存在 Poincaré 线丛诱导 Picard 叠同构 $\\Tor_{T,\\iso_F}\\cong\\Loc_{{}^cT,F}^\\vee$。",
   proof=dict(status="none", steps=[], gap_note=""), source="猜想 3.18 / 底本 p.39")],
 pitfalls=["把 $\\Loc^\\vee$（对偶 Picard 叠）误写成对偶群 $\\hat T$。",
   "忘记 $\\varphi$ 是 $\\sigma$-半线性同构，而非普通同构。"],
 related=["sy02-133/concept/tame-parameter-stack", "sy02-133/concept/coherent-sheaf-conjecture"],
 quote="local Langlands duality for tori over non-archimedean local fields", note="猜想 3.18 前的说明"),

dict(slug="global-parameter-stack", label="P: Loc global function", sec="§3.4", pages=[45],
 title="整体函数域的参数叠",
 aliases=["Theorem 3.29", "global Langlands parameters"],
 summary="当 $\\ell>2$ 时，整体函数域的参数叠 $\\Loc_{{}^cG,F,S}$ 是 $\\bZ_\\ell$ 上的拟光滑代数叠，并按 $\\Theta$ 分解为开闭子叠的无交并。",
 question="整体（函数域）Langlands 参数是否有几何上可用的模空间？",
 definition=dict(text="设 $\\ell>2$。则 $\\Loc_{{}^cG,F,S}$ 是 $\\bZ_\\ell$ 上的拟光滑代数叠，并分解为开闭子叠的无交并 $\\Loc_{{}^cG,F,S}=\\bigsqcup_\\Theta\\Loc_{{}^cG,F,S}^\\Theta$。",
   notation="$S$：包含所有无限位的非空有限位集；$\\Theta$：惯性型指标"),
 key_points=["结论是「代数叠 + 拟光滑」，不是概形；这已足够承载凝聚层。",
   "分解按 $\\Theta$（惯性型）给出，是局部情形分解的整体版本。",
   "假设 $\\ell>2$ 用于 $\\ell$-进表示的技术处理。"],
 formulas=["\\Loc_{{}^cG,F,S}=\\bigsqcup_\\Theta\\Loc_{{}^cG,F,S}^\\Theta"],
 theorems=[dict(name="定理 3.29", kind="定理", statement="$\\ell>2$ 时 $\\Loc_{{}^cG,F,S}$ 是 $\\bZ_\\ell$ 上拟光滑代数叠，并按 $\\Theta$ 分解。",
   proof=dict(status="cited", steps=[], gap_note="证明在底本 §3.4，用整体参数与局部参数的粘合，本卡不复述。"),
   source="定理 3.29 / 底本 p.45")],
 pitfalls=["漏掉 $\\ell>2$ 的假设。",
   "把「拟光滑」误当「光滑」：允许有限群商带来的稳定化子。"],
 related=["sy02-133/concept/tame-parameter-stack", "sy02-133/concept/local-global-compatibility"],
 quote="Here is the main result of this subsection.", note="定理 3.29 前的引导句"),
]

CARDS += [
# ---------------- §4 ----------------
dict(slug="derived-satake-conjecture", label="C: derSat", sec="§4.3", pages=[58],
 title="导出 Satake 同构（猜想）",
 aliases=["Conjecture 4.11", "derived Satake"],
 summary="对非分歧 $G$ 与超特殊 $K$，猜想 $H_K$ 作为 $\\Lambda$-代数同构于 $\\End_{\\mO_{\\Loc}}(\\mO_{\\Loc^{\\ur}})^{\\on{op}}$；取 $H^0$ 即经典 Satake。",
 question="Hecke 代数 $H_K$ 能否被参数叠上的整体截面精确实现？",
 definition=dict(text="对每个超特殊子群 $K$，存在 $\\Lambda$-代数同构 $H_K\\cong\\bigl(\\End_{\\mO_{\\Loc_{{}^cG,F,\\iota}}}(\\mO_{\\Loc^{\\ur}_{{}^cG,F}})\\bigr)^{\\on{op}}$，取 $H^0$ 后回到经典 Satake 同构 $C_c(K\\backslash G(F)/K,\\Lambda)\\cong H^0\\Gamma(\\Loc^{\\ur},\\mO)$。",
   notation="$H_K$：Hecke 代数；$\\Loc^{\\ur}$：非分歧参数叠；恒等式的 $\\on{op}$ 表示反环"),
 key_points=["同构在导出层面成立，$H^0$ 才给出经典 Satake。",
   "要求 $G$ 非分歧、$K$ 超特殊；$\\Lambda$ 为 $\\bZ[1/p]$ 上的正则 Noether 代数。",
   "与不同 $\\iota$ 的选择相容（命题 4.13 给出环面情形的验证）。"],
 formulas=["H_K\\cong\\bigl(\\End_{\\mO_{\\Loc_{{}^cG,F,\\iota}}}(\\mO_{\\Loc^{\\ur}_{{}^cG,F}})\\bigr)^{\\on{op}}"],
 theorems=[dict(name="猜想 4.11", kind="猜想", statement="对每个超特殊 $K$，$H_K\\cong(\\End_{\\mO_{\\Loc}}(\\mO_{\\Loc^{\\ur}}))^{\\on{op}}$，且在 $H^0$ 上化为经典 Satake 同构。",
   proof=dict(status="none", steps=[], gap_note=""), source="猜想 4.11 / 底本 p.58")],
 pitfalls=["漏掉 $\\on{op}$：这是反环同构，方向写错会与 Hecke 卷积相反。",
   "把 $H^0$ 层级的经典 Satake 当成猜想本身。"],
 related=["sy02-133/concept/tame-parameter-stack", "sy02-133/concept/coherent-sheaf-conjecture"],
 quote="Our first conjecture can be regarded as the derived Satake isomorphism.", note="猜想 4.11 前的说明"),

dict(slug="coherent-sheaf-conjecture", label="Conj: coh sheaf", sec="§4.5", pages=[63],
 title="凝聚层 $\\frakA_G$ 的猜想",
 aliases=["Conjecture 4.24", "A_G"],
 summary="全文核心猜想：存在全忠实的嵌入 $\\frakA_G:\\Rep_{\\on{f.g.}}(G(F),\\Lambda)\\to\\Coh^{-\\beta}(\\Loc_{{}^cG,F,\\iota})$，与两种对偶函子相容，并在导出层面延拓为 $\\Ind\\Rep\\to\\Ind\\Coh$。",
 question="局部 Langlands 对应的「凝聚侧」对象是什么？",
 definition=dict(text="固定 $t\\in\\TS_G$ 及由它决定的 $\\beta\\in\\Xch(Z_{\\hat G}^{\\Ga_F})$。猜想存在 $\\Tor^0_{Z_G}$-等变的全忠实嵌入 $\\frakA_G:\\Rep_{\\on{f.g.}}(G(F),\\Lambda)\\to\\Coh^{-\\beta}(\\Loc_{{}^cG,F,\\iota})$，且 $\\frakA_G\\circ\\bD^{\\on{coh}}\\cong{}'\\bD^{\\on{Se}}\\circ\\frakA_G$；其 $\\Ind$-延拓仍记作 $\\frakA_G$。",
   notation="$\\Coh^{-\\beta}$：带 $\\beta$-平移的凝聚层范畴；$\\bD^{\\on{coh}}$、${}'\\bD^{\\on{Se}}$：两种对偶函子；$\\TS_G$：由 $t$ 标记的群胚"),
 key_points=["嵌入是全忠实的，不是等价；像的刻画留给后续工作。",
   "与 $\\iota$ 的选择相容，是猜想的一部分。",
   "平移 $-\\beta$ 由 $t\\in\\TS_G$ 决定，不能省略。"],
 formulas=["\\frakA_G:\\Rep_{\\on{f.g.}}(G(F),\\Lambda)\\hookrightarrow\\Coh^{-\\beta}(\\Loc_{{}^cG,F,\\iota})"],
 theorems=[dict(name="猜想 4.24", kind="猜想", statement="存在 $\\Tor^0_{Z_G}$-等变全忠实嵌入 $\\frakA_G:\\Rep_{\\on{f.g.}}(G(F),\\Lambda)\\to\\Coh^{-\\beta}(\\Loc)$，与两种对偶相容。",
   proof=dict(status="none", steps=[], gap_note=""), source="猜想 4.24 / 底本 p.63")],
 pitfalls=["把全忠实嵌入当成范畴等价。",
   "漏掉平移 $-\\beta$ 或把 $\\beta$ 的来源（$t\\in\\TS_G$）丢掉。"],
 related=["sy02-133/concept/vanishing-cohomology-conjecture", "sy02-133/concept/categorical-llc-conjecture", "sy02-133/concept/derived-satake-conjecture"],
 quote="We fix $t\\in \\TS_G$", note="猜想 4.24 的开头"),

dict(slug="categorical-llc-conjecture", label="Conj: cat LLC", sec="§4.6", pages=[69],
 title="范畴化局部 Langlands 对应",
 aliases=["Conjecture 4.37", "categorical LLC"],
 summary="猜想存在 $\\Tor_{Z_G,\\iso_F}$-等变的 $\\infty$-范畴等价 $\\bL_G:\\Shv(\\frakB(G),\\Lambda)\\to\\Ind\\Coh_{\\hat\\mN_{{}^cG}}(\\Loc_{{}^cG})$，把 Whittaker 层送到结构层；并与 $\\frakA_{G_b}$ 交换。",
 question="局部 Langlands 对应的范畴形式应该是什么？",
 definition=dict(text="设 $(G,B,T,e)$ 是 $F$ 上带 pinning 的拟分裂约化群。猜想存在自然 $\\Tor_{Z_G,\\iso_F}$-等变的 $\\infty$-范畴等价 $\\bL_G:\\Shv(\\frakB(G),\\Lambda)\\to\\Ind\\Coh_{\\hat\\mN_{{}^cG}}(\\Loc_{{}^cG})$，把 $\\on{Whit}_{(U,\\psi)}$ 送到 $\\mO_{\\Loc}$；且对每个基本 $b\\in B(G)$，$\\frakA_{G_b}$ 与 $\\bL_G$ 构成交换图表。",
   notation="$\\frakB(G)=LG/\\Ad_\\sigma LG$；$\\Ind\\Coh_{\\hat\\mN}$：支撑在幂零锥上的归纳凝聚层；$\\on{Whit}$：Whittaker 层"),
 key_points=["目标范畴是 $\\Ind\\Coh_{\\hat\\mN}(\\Loc)$，不是 $\\Coh(\\Loc)$。",
   "等价把 Whittaker 层（而非平凡层）送到结构层，这是与几何 Satake 的接口。",
   "与猜想 4.24 的 $\\frakA_{G_b}$ 通过交换图表相容。"],
 formulas=["\\bL_G:\\Shv(\\frakB(G),\\Lambda)\\xrightarrow{\\ \\sim\\ }\\Ind\\Coh_{\\hat\\mN_{{}^cG}}(\\Loc_{{}^cG})"],
 theorems=[dict(name="猜想 4.37", kind="猜想", statement="存在 $\\Tor_{Z_G,\\iso_F}$-等变等价 $\\bL_G:\\Shv(\\frakB(G),\\Lambda)\\to\\Ind\\Coh_{\\hat\\mN}(\\Loc)$，$\\on{Whit}\\mapsto\\mO$，并与 $\\frakA_{G_b}$ 交换。",
   proof=dict(status="none", steps=[], gap_note=""), source="猜想 4.37 / 底本 p.69")],
 pitfalls=["把目标写成 $\\Coh(\\Loc)$：必须是支撑在幂零锥上的归纳凝聚层。",
   "把 Whittaker 层与结构层的对应方向写反。"],
 related=["sy02-133/concept/coherent-sheaf-conjecture", "sy02-133/concept/local-global-compatibility"],
 quote="Assume that $(G,B,T,e)$ is a quasi-split reductive group equipped with a pinning over $F$.", note="猜想 4.37 的假设句"),

dict(slug="generalized-lz-theorem", label="T: gen LZ", sec="§4.7", pages=[72],
 title="广义 Lafforgue–Zhu 定理",
 aliases=["Theorem 4.45", "gen LZ"],
 summary="当 $\\Lambda=\\bQ_\\ell$ 时，每个上同调 $H^i_{I,V}$ 都可写成整体参数叠 ${}^{cl}\\Loc$ 上某个带 $H_K$ 作用的拟凝聚层 $\\frakA^i_\\Lambda$ 的整体截面，这是猜想 4.24 的一个已证特例。",
 question="Shtuka 上同调能否用参数叠上的凝聚层整体截面表示？",
 definition=dict(text="设 $\\Lambda=\\bQ_\\ell$，把 $\\Loc_{{}^cG,F,S}$ 视为 $\\bQ_\\ell$ 上代数叠。则对每个 $i$ 存在 ${}^{cl}\\Loc_{{}^cG,F,S}$ 上的拟凝聚层 $\\frakA^i_\\Lambda$（带 $H_K$ 作用），使得对每个 $({}^cG)^I$ 的有限维表示 $V$ 有自然同构 $H^i_{I,V}\\cong\\Gamma\\bigl({}^{cl}\\Loc_{{}^cG,F,S},({}_{W_{F,S}}V)\\otimes\\frakA^i_\\Lambda\\bigr)$。",
   notation="$H^i_{I,V}$：Shtuka 上同调；${}_{W_{F,S}}V$：$W_{F,S}$ 作用下的局部系统"),
 key_points=["这是定理而非猜想，是猜想 4.24 在 $\\bQ_\\ell$ 系数下的已证情形。",
   "$\\frakA^i_\\Lambda$ 带 $H_K$ 作用，故右边自动带 Hecke 作用。",
   "结论对每个 $i$ 分别成立，不要求有限性。"],
 formulas=["H^i_{I,V}\\cong\\Gamma\\bigl({}^{cl}\\Loc_{{}^cG,F,S},({}_{W_{F,S}}V)\\otimes\\frakA^i_\\Lambda\\bigr)"],
 theorems=[dict(name="定理 4.45", kind="定理", statement="$\\Lambda=\\bQ_\\ell$ 时存在带 $H_K$ 作用的拟凝聚层 $\\frakA^i_\\Lambda$，使 $H^i_{I,V}\\cong\\Gamma({}^{cl}\\Loc,({}_{W_{F,S}}V)\\otimes\\frakA^i_\\Lambda)$。",
   proof=dict(status="cited", steps=[], gap_note="证明在底本 §4.7，用 Shtuka 上同调与参数叠的对应，本卡不复述。"),
   source="定理 4.45 / 底本 p.72")],
 pitfalls=["把 ${}^{cl}\\Loc$ 写成 $\\Loc$：这里用的是经典截断。",
   "漏掉 $\\frakA^i_\\Lambda$ 上的 $H_K$ 作用。"],
 related=["sy02-133/concept/local-global-compatibility", "sy02-133/concept/coherent-sheaf-conjecture"],
 quote="Assume that $\\La=\\bQ_\\ell$ and regard $\\Loc_{{}^cG,F,S}$ as an algebraic stack over $\\bQ_\\ell$.", note="定理 4.45 的假设句"),

dict(slug="local-global-compatibility", label="Con: local-global", sec="§4.7", pages=[73],
 title="局部-整体相容性猜想",
 aliases=["Conjecture 4.49", "local-global compatibility"],
 summary="猜想 Shtuka 的紧支上同调（经 Satake 函子）同构于整体参数叠上由局部 $\\frakA_{K_v}$ 张量得到的整体截面，从而把局部凝聚层拼成整体对象。",
 question="局部的 $\\frakA_{K_v}$ 如何拼出整体的 Langlands 对应？",
 definition=dict(text="对 $({}^cG)^I$ 在自由 $\\Lambda$-模上的每个表示 $V$，存在典范的 $(H_K\\times W_{F,S}^I)$-等变同构 $C_c\\bigl(\\Sht_{\\Delta(\\overline\\eta),K},\\on{Sat}(V)\\bigr)\\cong\\Gamma\\bigl(\\Loc_{{}^cG,F,S},({}_{W_{F,S}}V)\\otimes\\res^!(\\boxtimes_{v\\in S}\\frakA_{K_v})\\bigr)$。",
   notation="$\\Sht_{\\Delta(\\overline\\eta),K}$：Shtuka 模叠；$\\on{Sat}$：Satake 函子；$\\res^!$：拉回"),
 key_points=["左边是整体 Shtuka 的紧支上同调，右边是整体参数叠上的截面。",
   "局部对象通过 $\\boxtimes_{v\\in S}\\frakA_{K_v}$ 与 $\\res^!$ 进入整体。",
   "同构是 $(H_K\\times W^I_{F,S})$-等变的。"],
 formulas=["C_c(\\Sht_{\\Delta(\\overline\\eta),K},\\on{Sat}(V))\\cong\\Gamma(\\Loc_{{}^cG,F,S},({}_{W_{F,S}}V)\\otimes\\res^!(\\boxtimes_{v\\in S}\\frakA_{K_v}))"],
 theorems=[dict(name="猜想 4.49", kind="猜想", statement="对每个 $V$，存在 $(H_K\\times W^I_{F,S})$-等变同构 $C_c(\\Sht,\\on{Sat}(V))\\cong\\Gamma(\\Loc,({}_{W_{F,S}}V)\\otimes\\res^!(\\boxtimes\\frakA_{K_v}))$。",
   proof=dict(status="none", steps=[], gap_note=""), source="猜想 4.49 / 底本 p.73")],
 pitfalls=["把 $\\res^!$ 写成 $\\res^*$。",
   "忘记 $\\boxtimes$ 只对 $v\\in S$ 取，$S$ 之外的位不出现。"],
 related=["sy02-133/concept/generalized-lz-theorem", "sy02-133/concept/global-parameter-stack"],
 quote="For every representation $V$ of $({}^cG)^I$ on free $\\Lambda$-module", note="猜想 4.49 的开头"),
]

def build():
    outdir = os.path.join(ROOT, "cards", "concepts")
    index = []
    for c in CARDS:
        a = anchor(c["label"], c["note"])
        card = {
            "id": "sy02-133/concept/" + c["slug"], "type": "concept", "track": c["sec"],
            "title": c["title"], "aliases": c["aliases"], "summary": c["summary"],
            "question": c["question"], "definition": c["definition"],
            "key_points": c["key_points"], "formulas": c["formulas"],
            "theorems": c["theorems"], "pitfalls": c["pitfalls"],
            "related": c["related"],
            "sources": [{"book": BOOK, "section": c["sec"], "pages": c["pages"],
                         "quote": q(c["quote"]), "anchor": a}],
            "rights": "rewritten", "status": "dev", "provenance_note": c.get("provenance") or ("据底本 %s 改写；公式与编号沿用原文，术语按工程 glossary。" % c["theorems"][0]["name"]),
        }
        p = os.path.join(outdir, c["slug"] + ".json")
        io.open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(card, ensure_ascii=False, indent=2) + "\n")
        index.append({"id": card["id"], "type": "concept", "track": card["track"],
                      "title": card["title"], "summary": card["summary"],
                      "pages": c["pages"], "aliases": card["aliases"]})
    io.open(os.path.join(ROOT, "index.jsonl"), "w", encoding="utf-8", newline="\n").write(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in index) + "\n")
    print("cards:", len(CARDS))

if __name__ == "__main__":
    build()
