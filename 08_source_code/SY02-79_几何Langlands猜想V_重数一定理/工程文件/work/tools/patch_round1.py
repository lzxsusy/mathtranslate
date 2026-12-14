# -*- coding: utf-8 -*-
"""SY02-79 v1.1 精读加注本轮：术语统一、少量术语修正、插入 \yizhu 批注。"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CH = os.path.join(ROOT, "源码", "chunks")

def replace_one(fn, old, new):
    p = os.path.join(CH, fn)
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"{fn}: anchor count={n}: {old[:80]!r}")
    s = s.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline="\n").write(s)

# --- 1. 术语统一：almost simple → 几乎单（与 SY02-36/82 及本库用法一致） ---
p = os.path.join(CH, "ch03.tex")
s = open(p, encoding="utf-8").read()
assert s.count("殆单") == 3
s = s.replace("殆单", "几乎单")
open(p, "w", encoding="utf-8", newline="\n").write(s)
p = os.path.join(CH, "ch04.tex")
s = open(p, encoding="utf-8").read()
assert s.count("殆单") == 1
s = s.replace("殆单", "几乎单")
open(p, "w", encoding="utf-8", newline="\n").write(s)

# --- 2. unital associative algebra → 含幺结合代数 ---
replace_one("ch06.tex", "带单位结合代数", "含幺结合代数")

# --- 3. 新增 \yizhu 批注 ---
# ch01
replace_one("ch01.tex",
    "并确立了它的许多性质。",
    "并确立了它的许多性质。\\yizhu{$\\BL_G$ 是 GLC I 中由 Whittaker 系数构造的几何 Langlands 函子；GLC 断言它是范畴等价。de Rham 情形的谱侧是 $\\IndCoh_\\Nilp(\\LS_\\cG)$，其中「幂零奇异支撑」条件来自 \\cite{AG}。总览可参 nLab 条目 \\texttt{categorical geometric Langlands conjecture} 与 Scholze 的 Bourbaki 报告（exposé 1252）；本库已译 SY02-35、SY02-45 可对读。[来源：arXiv:2405.03599（GLC I）§1；arXiv:2409.09856 §1.1；nLab \"categorical geometric Langlands conjecture\"；Scholze, Séminaire Bourbaki 1252 (2026)]}{术语背景}")
replace_one("ch01.tex",
    "该函子关于 $\\QCoh(\\LS_{\\cG})$ 在 $\\Dmod_{\\frac{1}{2}}(\\Bun_G)$ 上的\\emph{谱作用}是线性的（见 \\cite[Sect. 1.2]{GLC1}）。",
    "该函子关于 $\\QCoh(\\LS_{\\cG})$ 在 $\\Dmod_{\\frac{1}{2}}(\\Bun_G)$ 上的\\emph{谱作用}是线性的（见 \\cite[Sect. 1.2]{GLC1}）。\\yizhu{「谱作用」指 Hecke 函子给出的 $\\QCoh(\\LS_\\cG)$ 在自守范畴上的作用；$\\BL_G$ 的谱线性即它与该作用相容，谱侧对应 Hecke 特征层。[来源：arXiv:2405.03599（GLC I）§1.2、§1.7；nLab \"Hecke eigensheaf\"；本库 SY02-35 §1]}{术语背景}")
replace_one("ch01.tex",
    "由于 \\eqref{e:AG irred Intro} 是代数的态射，故\n只需证明 $n=1$。",
    "由于 \\eqref{e:AG irred Intro} 是代数的态射，故\n只需证明 $n=1$。\\yizhu{这里用到了 $\\LS_\\cG^{\\on{irred}}$ 连通：在所设 $G$ 单、$g\\geq2$ 且排除 $g=2$ 与 $G=PGL_2$ 的条件下，\\thmref{t:pi 1 LS} 给出其单连通性，故 $H^0(\\LS_\\cG^{\\on{irred}},\\CO^{\\oplus n})\\simeq k^n$，维数正是 $n$。[来源：原文 \\secref{sss:dim count} 与 \\thmref{t:pi 1 LS}；$\\dim H^0=\\dim H^0(\\Gamma(\\LS_\\cG^{\\on{irred}},\\CO^{\\oplus n}))$]}{原文省略}")

# ch02
replace_one("ch02.tex",
    "$$\\BL_G:\\Dmod_{\\frac{1}{2}}(\\Bun_G) \\to \\IndCoh_\\Nilp(\\LS_{\\cG}).$$\n它满足以下性质：",
    "$$\\BL_G:\\Dmod_{\\frac{1}{2}}(\\Bun_G) \\to \\IndCoh_\\Nilp(\\LS_{\\cG}).$$\n它满足以下性质：\\yizhu{$\\IndCoh$ 是归纳凝聚层的 $\\infty$-范畴；下标 $\\Nilp$ 表示奇异支撑落在幂零锥中的子范畴。其六函子形式与对偶理论见 Gaitsgory--Rozenblyum 的著作及 \\cite{AG}；本库 SY02-124（DG 范畴）与 SY02-58（Ran 空间上的范畴）可作背景。[来源：原文本节与 \\cite{AG}；nLab \"ind-coherent sheaves\"、\"six operations\"]}{术语背景}")

# ch03
replace_one("ch03.tex",
    "我们需要假设群 $G$ 几乎单（即模去有限中心后为单群）且单连通。本节将完成到这一情形的归约。",
    "我们需要假设群 $G$ 几乎单（即模去有限中心后为单群）且单连通。本节将完成到这一情形的归约。\\yizhu{almost simple 按原文定义为「模去有限中心后为单群」；本库统一译作「几乎单」（与 SY02-36、SY02-82 一致），不译作「殆单」。[来源：原文 §2 首段；本库术语表与同主题工程用词]}{术语背景}")
replace_one("ch03.tex",
    "因此，只需分别对上述两种类型的 $\\phi$ 证明 \\thmref{t:change group 2}。",
    "因此，只需分别对上述两种类型的 $\\phi$ 证明 \\thmref{t:change group 2}。\\yizhu{任意同态可分解为「型 B—型 A—型 B」的复合：这是先除去核中与连通性有关的环面部分、再对导出群取像的标准分解。型 A 处理闭浸入，型 B 处理核为连通环面的满射。[来源：原文 §2.4.1 给出的分解；型 B/型 A 两小节各自的论证]}{原文省略}")

# ch04
replace_one("ch04.tex",
    "\\cite[Conjecture 4.5.7]{GLC4} 是已知的（事实上，它是\n\\cite{BKS} 的一个平凡特例）",
    "\\cite[Conjecture 4.5.7]{GLC4} 是已知的（事实上，它是\n\\cite{BKS} 的一个平凡特例）\\yizhu{GLC IV 的猜想 4.5.7 断言：不可约局部系统 $\\sigma$ 上的一般 oper 结构空间同调可缩；GLC IV 的推论 4.5.5 把它与 GLC 等价起来。\\cite{BKS} 对经典群（根数据为 $A$–$D$ 型）证明该可缩性，故此处 $\\cG=PGL_n$ 时该猜想已知。[来源：arXiv:2409.08670（GLC IV）Conjecture 4.5.7、Corollary 4.5.5；arXiv:1808.05801（[BKS]）；本库 SY02-78]}{术语背景}")

# ch05
replace_one("ch05.tex",
    "注意，我们也可以把 $\\on{Ge}_{\\pi_1(\\cG)}(X)$ 看作\n$$B^2(\\on{C}^\\cdot(X,\\pi_1(\\cG)))_{\\on{et}},$$",
    "注意，我们也可以把 $\\on{Ge}_{\\pi_1(\\cG)}(X)$ 看作\n$$B^2(\\on{C}^\\cdot(X,\\pi_1(\\cG)))_{\\on{et}},$$\\yizhu{对有限阿贝尔群 $\\Gamma$，$\\Gamma$-torsor 的分类叠是 $B\\Gamma$，而 $\\Gamma$-gerbe 的分类 $2$-叠是 $B^2\\Gamma$；因此 $X$ 上 $\\Gamma$-gerbe 的分类由 étale 上同调 $H^2(X,\\Gamma)$ 控制，这正是 $\\on{Ge}_\\Gamma(X)=B^2(\\on{C}^\\cdot(X,\\Gamma))_{\\on{et}}$ 的含义。[来源：原文 §4.1.1--§4.1.3；nLab \"gerbe\"；本库 SY02-45 对 gerbe 与扭曲的综述]}{术语背景}")
replace_one("ch05.tex",
    "为完备起见，我们将在 \\secref{ss:conn on stable bundles} 中给出证明。",
    "为完备起见，我们将在 \\secref{ss:conn on stable bundles} 中给出证明。\\yizhu{映射 $\\LS_\\cG^{\\on{stbl}}\\to\\Bun_\\cG^{\\on{stbl}}$ 的纤维是联络空间，因而是仿射空间；其光滑性归结为稳定丛的无穷小自同构为零（Serre 对偶）。这是把 $\\LS_\\cG^{\\on{irred}}$ 的基本群化到 $\\Bun_\\cG$ 的拓扑支柱。[来源：原文 §4.3.8 与 §7.4 的证明]}{原文省略}")

# ch06
replace_one("ch06.tex",
    "叠 $\\LS_\\cG$ 是经典局部完全交，其维数为\n$$\\dim(\\fg)\\cdot 2(g-1).$$",
    "叠 $\\LS_\\cG$ 是经典局部完全交，其维数为\n$$\\dim(\\fg)\\cdot 2(g-1).$$\\yizhu{Cohen--Macaulay 叠的局部对偶给出：若 $i:Z\\hookrightarrow Y$ 是余维 $\\geq k$ 的闭子叠，则 $\\wh i^!(\\CO_Y)$ 只在次数 $\\geq k$ 处有上同调；对偶化层的存在与性质见 Stacks Project Tag 0E4Z。正文 §5.5.2 正是用它把 $\\wh\\iota^!(\\CO_{\\LS_\\cG})$ 的消失次数压到 $\\geq2$。[来源：Stacks Project Tag 0E4Z（dualizing complex）；原文 §5.3 与 §5.5.2]}{术语背景}")
replace_one("ch06.tex",
    "回忆\n$$\\BL_G^L(\\CO_{\\LS_\\cG})\\simeq \\on{Poinc}^{\\on{Vac,glob}}_{G,!}.$$",
    "回忆\n$$\\BL_G^L(\\CO_{\\LS_\\cG})\\simeq \\on{Poinc}^{\\on{Vac,glob}}_{G,!}.$$\\yizhu{真空 Poincaré 层 $\\on{Poinc}^{\\on{Vac,glob}}_{G,!}$ 是 GLC I 中 Whittaker 范畴的真空对象经 !-直像得到的自守对象，也是 $\\BL_G^L(\\CO)$ 的化身；它在 Langlands 函子的刻画中处于中心位置。[来源：原文 §5.2、§5.5.2；arXiv:2405.03599（GLC I）§1.3.6、§1.4]}{术语背景}")

# ch07
replace_one("ch07.tex",
    "其中 $\\Psi$ 是 Kummer 层。我们希望证明该上同调是一维的。",
    "其中 $\\Psi$ 是 Kummer 层。我们希望证明该上同调是一维的。\\yizhu{这是 Gauss 和的标准计算：$\\on{exp}$ 是 $\\BA^1$ 上的指数层，Kummer 层 $\\Psi$ 由特征 $\\alpha$ 与加性特征 $\\psi$ 的 Kummer 构造复合而成；在 $\\BG_m$ 上计算紧支上同调即得 $\\Psi$ 的 Fourier 变换在 $1$ 处的纤维。平凡与非平凡两种情形分别对应纤维序列与干净扩张的不可约性。[来源：原文 §6.2 与 \\eqref{e:Gauss}；本库 SY02-45 对 Fourier 变换与指数层的综述]}{术语背景}")
replace_one("ch07.tex",
    "注意映射 $\\overset{\\circ}\\sff{}''$ 关于 $\\on{pt}/Z_G$ 等变。",
    "注意映射 $\\overset{\\circ}\\sff{}''$ 关于 $\\on{pt}/Z_G$ 等变。\\yizhu{$\\on{pt}/Z_G$ 是有限群 $Z_G$ 的分类叠，其上的等变层由 $Z_G$ 的表示分解；因此 $\\CF$ 为 $\\psi_\\alpha$ 的张量倍数时，自同态即化归为纤维向量空间的自同态。[来源：原文本段与下文「this multiple is by a one-dimensional vector space」]}{原文省略}")

# ch08
replace_one("ch08.tex",
    "注意当 $G=SL_2$ 且 $g=2$ 时，\\propref{p:compl 1} 的断言不成立：此时半稳定但不稳定的轨迹维数为 $2$，大于",
    "注意当 $G=SL_2$ 且 $g=2$ 时，\\propref{p:compl 1} 的断言不成立：此时半稳定但不稳定的轨迹维数为 $2$，大于\\yizhu{原文此处的 unstable 按其脚注意为「非稳定」而非「非半稳定」；故「半稳定但不稳定」指半稳定但非稳定的轨迹，并不矛盾。[来源：原文 §7.2.1 脚注与 Remark 7.2.3]}{术语背景}")
replace_one("ch08.tex",
    "使得\\footnote{这样的数据在 Kottwitz 的意义下称为 \\emph{z-扩张}（z-extension）。}",
    "使得\\footnote{这样的数据在 Kottwitz 的意义下称为 \\emph{z-扩张}（z-extension）。}\\yizhu{z-扩张是 Kottwitz 为约化群引入的满射 $G'\\to G$：核为环面、导出群单连通。它的作用是先把关于 $G$ 的陈述化到导出群单连通的情形，再由核环面控制中心。[来源：原文 §7.1.1 脚注与后续构造；本库 SY02-45 对 Langlands 对偶与 $z$-扩张的综述]}{术语背景}")

# ch09
replace_one("ch09.tex",
    "是等价。\n\n\\medskip\n\n注意预叠 $\\on{Ge}_{\\Gamma}(\\on{pt})$ \\emph{不是} 1-仿射的。",
    "是等价。\\yizhu{1-affine（1-仿射）是 Gaitsgory 在 \\cite{Ga3} 中提出的条件：$X\\mapsto\\QCoh(X)$ 与层范畴之间的自然函子构成范畴等价。1-仿射性保证整体截面函子在全范畴层上是等价，而不仅仅是保守；这也是下文能由整体截面判断映射等价的原因。[来源：原文 Remark 8.1.5；\\cite{Ga3}（Sheaves of categories and the notion of 1-affineness）；nLab \"categorical geometric Langlands conjecture\"]}{术语背景}\n\n\\medskip\n\n注意预叠 $\\on{Ge}_{\\Gamma}(\\on{pt})$ \\emph{不是} 1-仿射的。")
replace_one("ch09.tex",
    "设 $\\ul\\bC_1$ 是 $\\ShvCat(\\CH_1)$ 的对象，并置 $\\ul\\bC_2:=\\on{2-FM}_{\\CH_1\\to \\CH_2}(\\bC_2)$。又记",
    "设 $\\ul\\bC_1$ 是 $\\ShvCat(\\CH_1)$ 的对象，并置 $\\ul\\bC_2:=\\on{2-FM}_{\\CH_1\\to \\CH_2}(\\bC_2)$。又记\\yizhu{原文右端作 $\\bC_2$，但上一句定义的是 $\\ul\\bC_1\\in\\on{ShvCat}(\\CH_1)$，且 $\\on{2-FM}_{\\CH_1\\to\\CH_2}$ 的源应为 $\\ul\\bC_1$；按上下文应为 $\\ul\\bC_1$。译文照录原文并加此注。[来源：原文 §8.2 第 8.2.1 段（p.42）；同小节 \\eqref{e:fiber FM gen} 与 \\eqref{e:fiber FM gen zero} 的论证]}{原文笔误（原文 p.42）}")
replace_one("ch09.tex",
    "$$\\CH_1\\times \\CA_2\\to \\on{pt}/\\BG_m.,$$\n其中\n$$\\CA:=\\on{Aut}_{\\CH_2}(\\one_{\\CH_2}).$$",
    "$$\\CH_1\\times \\CA_2\\to \\on{pt}/\\BG_m.,$$\n其中\n$$\\CA:=\\on{Aut}_{\\CH_2}(\\one_{\\CH_2}).$$\\yizhu{原文此处有两个排印笔误：配对左端写 $\\CA_2$，下一行却定义 $\\CA:=\\on{Aut}_{\\CH_2}(\\one_{\\CH_2})$，按上下文应统一为 $\\CA$；且公式末尾多出一个句点。译文照录原文并加此注。[来源：原文 §8.2.3 段（p.42）]}{原文笔误（原文 p.42）}")
replace_one("ch09.tex",
    "本小节我们考虑一对互为 2-Fourier-Mukai 对偶的预叠。",
    "本小节我们考虑一对互为 2-Fourier-Mukai 对偶的预叠。\\yizhu{通常 Fourier--Mukai 变换是预叠上拟凝聚层的核积分函子；这里把层换成「范畴层」，得到层范畴 $2$-范畴之间的 $2$-函子。有限阿贝尔群情形下，Verdier 对偶把 $\\Gamma$-gerbe 与 $\\Gamma^\\vee(1)$-gerbe 的配对化为 $B^2$ 上的杯积，这是 \\thmref{t:Verdier FM} 的核心。[来源：原文 §8.1、§8.3；nLab \"ind-coherent sheaves\"、\"six operations\"；本库 SY02-58]}{术语背景}")
replace_one("ch09.tex",
    "\\ssec{非纯内形式的几何 Langlands}",
    "\\ssec{非纯内形式的几何 Langlands}\\yizhu{非纯内形式指用 $X$ 上的 $Z_G$-gerbe 对常群概形作扭所得的形式；若 gerbe 来自 $G_{\\on{ad}}$-torsor 则为纯内形式。这里证明 GLC 的谱侧对应物是 $\\IndCoh_\\Nilp(\\LS_\\cG)$ 沿同一 gerbe 的扭，见 \\corref{c:twisted GLC 1}--\\corref{c:twisted GLC 2}。[来源：原文 §8.6.5（Remark 8.6.5）、§8.10；nLab \"gerbe\"]}{术语背景}")

# ch10
replace_one("ch10.tex",
    "\\noindent 注意，$\\deg(\\CP_P)$ 是 $\\pi_{1,\\on{alg}}(M)$ 的一个元素。",
    "\\noindent 注意，$\\deg(\\CP_P)$ 是 $\\pi_{1,\\on{alg}}(M)$ 的一个元素。\\yizhu{配对 $\\langle 2\\rhoch_P,\\deg(\\CP_P)\\rangle$ 的几何意义是向量丛 $\\fn(P)_{\\CP_P}$ 在 $X$ 上的次数；因此半稳定定义就是要求所有抛物约化的这一次数 $\\leq0$（稳定时 $<0$），与通常斜率判别一致。[来源：原文 §A.1.1 与定义后的说明；正文 §7.2 对 $GL_n$ 的计算]}{术语背景}")

print("patched OK")
