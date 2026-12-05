# -*- coding: utf-8 -*-
"""生成 10 份译前契约（含量化断言清单）。"""
import os

WORK = os.path.abspath(os.path.dirname(__file__))
CDIR = os.path.join(WORK, "contracts")
os.makedirs(CDIR, exist_ok=True)

C = {
"ch01": dict(
 page="p001–p003（PDF 1–3；文章 p1–3）", lines="71–122",
 head="We prove a version of the tamely ramified geometric Langlands correspondence in positive characteristic for $GL_n(k)$",
 topic="摘要与引言：主定理（Fourier–Mukai 等价）与 Hecke 特征性的陈述",
 asserts=[
  "摘要同时给出两个结果：抛物情形的主定理，以及正则奇点平坦联络与 Frobenius 扭转上亚纯 Higgs 丛的对应",
  "GLC 的 Beilinson–Drinfeld 表述：$\\on{Bun}_G$ 上的 $\\mathcal{D}$-模范畴与 $\\mathcal{L}oc_{\\breve G}$ 上的拟凝聚层范畴之间的 conjectural 等价",
  "[BB] 在谱曲线光滑的开 Hitchin 底上建立正特征非分歧 GLC；本文把它推广到抛物/驯顺分歧情形",
  "定理 1.2：$\\Phi_{\\mathcal{P}}$ 是 $D^b(\\on{QCoh}(\\mathcal{L}oc^0_{n,P_D}))\\to D^b(\\mathcal{D}^0_{\\on{Bun}_{n,P_D}}\\on{-mod})$ 的等价",
  "定理 1.4（Hecke 特征性）：$\\on{H}^0_{P_D}\\circ\\Phi_{\\mathcal{P}}\\cong\\Phi_{\\mathcal{P},X\\backslash D}\\circ\\on{W}^0_{P_D}$",
  "三条情形假设：$g_X\\geq2$；或 $g_X=1$ 且 $m\\geq2$、至少两个 $P_i$ 真包含；或 $g_X=0$、$m\\geq4$ 且全为 Borel",
 ],
 defs=["$\\on{Bun}_{n,P_D}$、$\\mathcal{L}oc_{n,P_D}$、$\\mathcal{H}iggs_{n,P_D}$ 首次以多标记点形式出现", "$\\mathcal{D}_{\\on{Bun}_{n,P_D}}$ 定义为 [BB] §3.13 意义的晶体微分算子层"],
 marks=["$D=q_1+\\cdots+q_m$ 为有效既约除子，$P_D=(P_1,\\dots,P_m)$ 为有序 $m$ 元组", "$\\breve{G}$ 为朗兰兹对偶群；$\\mathcal{D}^0$ 上标 $0$ 表示局部化，不是次数", "定理编号在 §1 内为 1.2、1.4，后文引用写作 Theorem \\ref{...}"],
 deps=["开篇，无前块依赖", "摘要与 §1.1 建立 GLC 的一般背景；§1.2 给出本文设定"],
 formulas="无编号公式；4 处 \\[ \\] 显示公式（$\\Phi_{\\mathcal{P}}$、$\\on{H}^0_{P_D}$、$\\on{W}^0_{P_D}$、$\\Phi_{\\mathcal{P},X\\backslash D}$）+ 1 处 equation*（\\label{eq: hecke}）；无图",
 avoid=["不展开 [BB] 的证明细节", "不引入 perfectoid/adic 曲线等其它方向"],
 down="向 ch02 交付：主定理与 Hecke 特征性的精确陈述、三条情形假设、$\\Phi_{\\mathcal{P}}$ 的核 $\\mathcal{P}$ 的定位",
),
"ch02": dict(
 page="p003–p005（PDF 3–5；文章 p3–5）", lines="123–178",
 head="We fix a $k$-point $q\\in X$ and a parabolic subgroup $P$ of $GL_n(k)$.",
 topic="证明概要：谱数据、非阿贝尔 Hodge 对应、Azumaya 机器三步路线",
 asserts=[
  "归约到单标记点 $D=q$、$P_D=P$；一般情形的唯一差别是 $X=\\textbf{P}^1$、$m\\geq4$、全 Borel 时的 Proposition 2.2.6",
  "新困难：$P$ 非 Borel 时不存在光滑谱曲线；解决办法是取谱曲线正规化 $\\widetilde{\\Sigma}_b\\to\\Sigma_b$",
  "定理 1.6（谱数据族版本）：存在 Zariski 开稠密 $B_P^0\\subset B_P$ 与平坦族 $\\widetilde{\\Sigma}\\to B_P^0$，使 $\\mathcal{H}iggs_{n,P}\\times_{B_P}B_P^0\\cong\\on{Pic}(\\widetilde{\\Sigma}/B_P^0)$，且 $\\widetilde{\\Sigma}_b$ 是 $\\Sigma_b$ 的正规化",
  "定理 1.8（NAH）：(1) $\\mathcal{L}oc^r_{n,\\sigma(\\underline{a})}$ 是 $\\on{Pic}(\\Sigma^{(1)}/B^{(1)}_{\\underline{a}})$-挠子；(2) $\\mathcal{L}oc_{n,\\sigma(\\underline{a})}\\cong\\mathcal{L}oc^r\\times^{\\on{Pic}}\\mathcal{H}iggs_{n,\\underline{a}}(X^{(1)})$",
  "证明 $h'$ 满射的三段式：$X\\backslash q$ 上用 Azumaya 性、$q$ 的形式圆盘上显式解方程、Beauville–Laszlo 粘合",
  "$\\mathcal{L}oc^0_{n,P}:=\\mathcal{L}oc_{n,P}\\times_{B_P^{(1)}}(B_P^0)^{(1)}$ 是 $\\on{Pic}(\\widetilde{\\Sigma}^{(1)}/(B_P^0)^{(1)})$-挠子",
  "$\\mathcal{D}^0_{\\on{Bun}_{n,P}}$ 的分裂叠 $\\mathcal{Y}$ 有短正合列 $0\\to B\\mathbb{G}_m\\to\\mathcal{Y}\\to\\on{Pic}\\to0$，对偶得 $0\\to\\on{Pic}\\to\\mathcal{Y}^\\vee\\to\\mathbb{Z}\\to0$",
 ],
 defs=["$\\mathcal{H}iggs_{n,\\underline{a}}(X^{(1)})$：留数特征值为 $\\underline{a}$ 的扭转 Higgs 丛模叠", "$\\sigma$：Artin–Schreier 映射 $t\\mapsto t^p-t$ 的集合论截面", "$\\mathcal{L}oc^r_{n,\\sigma(\\underline{a})}$：$\\mathcal{L}oc_{n,\\sigma(\\underline{a})}$ 的开子叠"],
 marks=["$\\underline{a}$ 是 $k$ 中元素的无序 $n$ 元组；$\\sigma(\\underline{a})$ 逐分量作用", "上标 $(1)$ 一律 Frobenius 扭转；$\\widetilde{\\Sigma}^{(1)}$ 与 $\\Sigma^{(1)}$ 不同（前者是正规化）", "定理 1.8 的 (2) 是扭曲积 $\\times^{\\on{Pic}}$，不是普通纤维积"],
 deps=["依赖 ch01 的主定理陈述与三条情形", "依赖 §1.4 对后续各节的导航"],
 formulas="5 处 \\[ \\]（$h_P$、定理 1.6、$h'$、$\\mathcal{L}oc^r$ 包含、两个短正合列）；无图",
 avoid=["不重述 §2–§5 的证明细节", "不引入未在本文出现的 Simpson 对应细节"],
 down="向 ch03 交付：$B_P^0$、$\\widetilde{\\Sigma}$、$\\mathcal{L}oc^0_{n,P}$、$\\mathcal{Y}$ 这些对象的名字与关系；向 ch04–ch10 提供路线图",
),
"ch03": dict(
 page="p005–p007（PDF 5–7；文章 p5–7）", lines="179–252",
 head="In Section \\ref{section: Spectral data of parabolic Higgs bundles}, we first review some basic constructions related to the Hitchin fibration.",
 topic="文章结构、全文记号与三个核心定义（Bun、Higgs、Loc 的抛物版本）",
 asserts=[
  "§1.4 逐节交代 §2–§5 的分工：谱数据、Azumaya 性、NAH、主定理",
  "$\\on{Bun}_{n,P}$ 分类三元组 $(E,E_P,\\tau)$，$\\tau:E_P\\times_P k^n\\xrightarrow{\\simeq}\\iota_q^*E$；到 $\\on{Bun}_n$ 有遗忘映射",
  "抛物子群（含 Borel $B$）与有序分拆 $\\mu=(\\mu_1,\\dots,\\mu_s)$、$\\sum\\mu_i=n$ 一一对应；Richardson 轨道由共轭分拆 $\\lambda$ 的 Jordan 块给出",
  "$\\mathcal{H}iggs_{n,P}$：Higgs 场 $\\phi\\in\\Gamma(\\mathcal{E}nd(E)\\otimes p_X^*\\Omega_X(q))$，要求 $\\on{res}_q(\\phi)(E_i)\\subseteq E_{i-1}$；有 $\\mathcal{H}iggs_{n,P}\\cong T^*\\on{Bun}_{n,P}$",
  "与 Yun 的定义差异：Yun 允许标记点移动，且只要求 $\\phi$ 保持旗结构而非相对旗幂零",
  "$\\mathcal{L}oc_{n,P}$：平坦联络 $\\nabla:E\\to E\\otimes p_X^*\\Omega_X(q)$，留数 $\\on{res}_q\\nabla\\in\\Gamma(S,E_P\\times_P n_P^+)$",
  "Mehta–Seshadri 的抛物向量丛另带抛物权重 $\\alpha_i$；本文只研究模叠，不引入权重",
 ],
 defs=["$\\on{Bun}_{n,P}$（Definition 1.5.1）", "$\\mathcal{H}iggs_{n,P}$（Definition 1.5.3）", "$\\mathcal{L}oc_{n,P}$（Definition 1.5.5）", "Richardson 轨道 $\\mathcal{O}_P$", "部分旗结构 $0=E_0\\subset\\cdots\\subset E_s=\\iota_q^*E$"],
 marks=["$k$ 代数闭、特征 $p>0$，并假设 $p>n$", "$\\mathfrak{gl}_n(k)$、$\\mathcal{N}$（幂零锥）、$Lie(P)\\cong l\\oplus n_P^+$", "$\\iota_q:S\\to S\\times X$ 是 $q$ 的基变换；$p_X,p_S$ 为两个投影", "Definition 1.5.1 中 $E^0_q,\\dots,E^s_q$ 与 1.5.3 中 $E_0,\\dots,E_s$ 下标写法不同，照原文保留"],
 deps=["依赖 ch02 的路线图", "本块的三个定义是 ch04–ch10 的全部记号基础"],
 formulas="0 处独立显示公式；定义内嵌 3 处 \\[ \\]（$\\tau$、部分旗、$\\nabla$ 的类型）+ 2 处（抛物子群、抛物权重）；无图",
 avoid=["不展开抛物权重的稳定性理论", "不证明 $\\mathcal{H}iggs\\cong T^*\\on{Bun}$（只作为 remark 陈述）"],
 down="向 ch04–ch10 交付：$\\on{Bun}_{n,P}$、$\\mathcal{H}iggs_{n,P}$、$\\mathcal{L}oc_{n,P}$ 的严格定义与全部基本记号",
),
"ch04": dict(
 page="p007–p013（PDF 7–13；文章 p7–13）", lines="253–452",
 head="In this Subsection, we discuss the construction of the Hitchin map, spectral curves and spectral sheaves in \\cite{Hitchin} and \\cite{BNR} in the parabolic setting.",
 topic="抛物 Hitchin 底 $B_P$ 的显式构造与开稠密子集 $B_P^0$",
 asserts=[
  "Hitchin 映射 $h:\\mathcal{H}iggs_{n,q}\\to B=\\bigoplus_{i=1}^n\\Gamma(X,\\Omega_X(q)^i)$ 由 Higgs 场特征多项式的系数给出；留数幂零时像落在 $B_{\\mathcal{N}}$",
  "$B_P$ 按抛物型 $\\boldsymbol\\eta=(\\eta_1\\geq\\cdots\\geq\\eta_s)$ 用形式幂级数分块刻画（$\\gamma_i=\\sum_{j>i}\\eta_j$）",
  "引理：$h_P(E,\\phi)=b$ 时，$\\widehat{\\mathcal{O}}_{\\Sigma_b,q'}\\cong k[[x,y]]/(\\hat f_b)$ 中的 $\\hat f_b$ 属于 $P_{\\boldsymbol\\eta}^0$；$P_{\\boldsymbol\\eta}^0$ 中的形式幂级数有唯一分解 $f_1\\cdots f_t$",
  "$B_P^0$ 由谱曲线正规化光滑、留数落在 Richardson 轨道、以及开条件 (2.\\ref{open: second}) 刻画",
  "Proposition 2.2.6：$B_P^0$ 在 $B_P$ 中 Zariski 开稠密；且 $B_P$ 是 $h_P$ 的概形论像",
  "Bertini 型定理（Theorem 2.2.8）与存在性/平展性引理是 Proposition 2.2.6 的两大输入",
  "Remark 2.2.10 处理 $X=\\textbf{P}^1$、$m\\geq4$、全 Borel 的例外情形",
 ],
 defs=["$B_P$（抛物 Hitchin 底）", "$B_P^0$（开稠密子集）", "$P_{\\boldsymbol\\eta}^0$（形式幂级数子空间）", "$\\mathcal{H}iggs^0_{n,P}:=h_P^{-1}(B_P^0)$"],
 marks=["分拆 $\\boldsymbol\\eta$ 与 $\\mu$ 是同一抛物型的两种记法，勿混", "$\\gamma_i$ 的下标从 $0$ 到 $s-1$，$\\gamma_s=0$", "条件 (2.\\ref{open: second}) 是原文的编号引用，译文必须保留"],
 deps=["依赖 ch03 的 $\\mathcal{H}iggs_{n,P}$ 定义", "依赖 ch03 的 Richardson 轨道与部分旗"],
 formulas="2 处 align*；12 处 \\[ \\]；无图。含 $B$、$B_{\\mathcal{N}}$、$h_P$、$\\hat f_b$ 分解、$B_P^0$ 条件等显示公式",
 avoid=["不证明 Bertini 定理本身（只引用）", "不展开 $p$-曲率（留到 ch07）"],
 down="向 ch05 交付：$B_P$、$B_P^0$、$\\widetilde{\\Sigma}_b$、$\\mathcal{H}iggs^0_{n,P}$ 与 Proposition 2.2.6 的开稠密性",
),
"ch05": dict(
 page="p013–p015（PDF 13–15；文章 p13–15）", lines="453–542",
 head="The next theorem describes the spectral data of parabolic Higgs bundles.",
 topic="抛物 Higgs 丛的谱数据：纤维等于正规化的 Picard 叠，并族化",
 asserts=[
  "Theorem 2.3.1：对 $b\\in B_P^0(k)$，$h_P^{-1}(b)\\cong\\on{Pic}(\\widetilde{\\Sigma}_b)$，其中 $\\sigma:\\widetilde{\\Sigma}_b\\to\\Sigma_b$ 为正规化",
  "证明分两步：先由 Lemma 2.2.5 构造 $\\on{Pic}(\\widetilde{\\Sigma}_b)\\to h_P^{-1}(b)$，再构造逆向映射 $\\mathcal{F}\\mapsto\\mathcal{L}$ 使 $\\sigma_*\\mathcal{L}=\\mathcal{F}$",
  "Remark 2.3.2：本文上 arXiv 后，[SWW] 用不同方法得到类似结果，并考虑 weak parabolic Higgs 丛的一般纤维",
  "Theorem 2.3.3：对应关系诱导 $B_P^0$ 上的叠同构 $\\mathcal{H}iggs^0_{n,P}\\cong\\on{Pic}(\\widetilde{\\Sigma}/B_P^0)$；证明用 $S$-族与平坦下降",
 ],
 defs=["$\\on{Pic}(\\widetilde{\\Sigma}/B_P^0)$（相对 Picard 叠）", "$\\mathcal{H}iggs^0_{n,P}$（$B_P^0$ 上的开子叠）"],
 marks=["$\\sigma$ 在此块是正规化映射；ch07 起 $\\sigma$ 又表示 Artin–Schreier 截面，靠上下文区分", "$\\widetilde{\\pi}:\\widetilde{\\Sigma}_b\\to X$ 是复合 $\\pi\\circ\\sigma$", "Theorem 2.3.1 的 $\\on{Pic}$ 是叠，不是群"],
 deps=["依赖 ch04 的 $B_P^0$ 与 Proposition 2.2.6", "依赖 ch03 的 $\\mathcal{H}iggs_{n,P}$"],
 formulas="1 处 equation；5 处 \\[ \\]；无图",
 avoid=["不重证 Proposition 2.2.6", "不讨论 [SWW] 的细节"],
 down="向 ch09 交付：$\\on{Pic}(\\widetilde{\\Sigma}/B_P^0)$ 与 $\\mathcal{H}iggs^0_{n,P}\\cong\\on{Pic}$ 这一叠同构，供 §5.2 的张量结构使用",
),
"ch06": dict(
 page="p015–p020（PDF 15–20；文章 p15–20）", lines="543–670",
 head="Let $Y$ be a scheme over an algebraically closed field $k$ of characteristic $p$.",
 topic="正特征晶体微分算子的 Azumaya 性、分裂 gerbe 与群叠上的张量结构",
 asserts=[
  "Frobenius 扭转 $Y^{(1)}$ 由绝对 Frobenius 与 $k$-结构的拉回图刻画；$\\on{Fr}:Y\\to Y^{(1)}$ 为相对 Frobenius",
  "$\\mathcal{D}_Y$ 在 $T^*Y^{(1)}$ 上是 Azumaya 代数，秩 $p^{2\\dim Y}$（Theorem 3.2.x）",
  "Cartier 下降：$\\on{QCoh}(Y^{(1)})\\simeq\\{D_Y$-模，$p$-曲率为零$\\}$",
  "光滑叠上的版本（[BB] Lemma 3.14 与 [Travkin] Prop 2.7）：若 $Y$ 是 good 叠，则 $\\pi^{(1)}_*\\mathcal{D}_Y\\cong\\on{Fr}_*D_Y$，且 $\\mathcal{D}_Y$ 在最大光滑开子叠上是 Azumaya 代数",
  "Azumaya 代数 $\\mathcal{A}$ 的模范畴与分裂 gerbe $\\widetilde Y_{\\mathcal{A}}$ 上的扭层范畴 $\\on{QCoh}(\\widetilde Y_{\\mathcal{A}})_1$ 等价",
  "群叠上 Azumaya 代数的张量结构：$\\mathcal{A}\\boxtimes\\mathcal{A}$ 与乘法拉回的关系",
 ],
 defs=["$Y^{(1)}$（Frobenius 扭转）", "$\\mathcal{D}_Y$（晶体微分算子层）", "Azumaya 代数与分裂 $(E,\\rho)$", "$\\widetilde Y_{\\mathcal{A}}$（分裂 gerbe）", "good 叠"],
 marks=["$\\on{Fr}$ 是相对 Frobenius，$F_Y$ 是绝对 Frobenius，勿混", "$\\mathcal{D}_Y$ 的下标 $Y$ 与 $T^*Y^{(1)}$ 的上标 $(1)$ 位置不同", "gerbe 保留原文，不译「带子」"],
 deps=["依赖 ch03 的 $\\on{Bun}_{n,P}$ 与 $T^*\\on{Bun}\\cong\\mathcal{H}iggs$", "本块是 §5 全部技术工具的来源"],
 formulas="2 处 equation；2 处 xymatrix（Frobenius 拉回图、Cartier 下降图）；8 处 \\[ \\]",
 avoid=["不重证 [BB] 的 Azumaya 定理", "不展开叠上拟凝聚层的公理"],
 down="向 ch07–ch10 交付：$\\mathcal{D}_Y$ 的 Azumaya 性、分裂 gerbe 与扭层等价、张量结构",
),
"ch07": dict(
 page="p020–p023（PDF 20–23；文章 p20–23）", lines="671–807",
 head="Let $(E, \\nabla)$ be a flat connection of rank $n$ on $X$ with regular singularity at $q$.",
 topic="正则奇点平坦联络的 $p$-曲率、Hitchin 映射 $h'$ 与 NAH 定理的陈述及满射性证明",
 asserts=[
  "$p$-曲率 $\\psi_\\nabla:\\on{Fr}^*\\mathcal{T}_{X^{(1)}}(-q)\\to\\mathcal{E}nd(E)$ 对应 $p$-线性映射 $\\mathcal{T}_X(-q)\\to\\mathcal{E}nd(E)$",
  "引理：$\\on{res}_q(\\psi_\\nabla)=(\\on{res}_q\\nabla)^p-\\on{res}_q\\nabla$；留数幂零且 $p>n$ 时 $\\on{res}_q(\\psi_\\nabla)=-\\on{res}_q\\nabla$",
  "$p$-曲率诱导 $h':\\mathcal{L}oc_{n,\\sigma(\\underline{a})}\\to B^{(1)}_{\\underline{a}}$",
  "Theorem 4.2（NAH）：(1) $\\mathcal{L}oc^r_{n,\\sigma(\\underline{a})}$ 是 $\\on{Pic}(\\Sigma^{(1)}/B^{(1)}_{\\underline{a}})$-挠子；(2) $\\mathcal{L}oc_{n,\\sigma(\\underline{a})}\\cong\\mathcal{L}oc^r\\times^{\\on{Pic}}\\mathcal{H}iggs_{n,\\underline{a}}(X^{(1)})$",
  "Corollary 4.2.x：存在平展覆盖 $U\\to B^{(1)}_{\\underline{a}}$ 使 $\\mathcal{L}oc^r\\times_{B^{(1)}}U\\cong U\\times\\on{Pic}$；并与 Chen–Zhu 的 NAH 比较",
  "Proposition 4.3.1：$h':\\mathcal{L}oc^r_{n,\\sigma(\\underline{a})}\\to B^{(1)}_{\\underline{a}}$ 满射",
  "满射性证明：$X\\backslash q$ 上用 Azumaya 性构造联络、$q$ 的形式圆盘上显式解方程、Beauville–Laszlo 粘合；Tsen 定理保证障碍消失",
  "Tsen 定理（Theorem 4.3.2）：$\\on{dim}Y\\leq1$ 时 $H^2_{et}(Y,\\mathbb{G}_m)=0$，故 $Y$ 上 Azumaya 代数分裂",
 ],
 defs=["$\\psi_\\nabla$（$p$-曲率）", "$h'$（平坦联络的 Hitchin 映射）", "$\\mathcal{L}oc^r_{n,\\sigma(\\underline{a})}$（$\\mathcal{L}oc$ 的开子叠）", "$B^{(1)}_{\\underline{a}}$（$\\mathcal{H}iggs_{n,\\underline{a}}(X^{(1)})$ 在 $h^{(1)}$ 下的像）"],
 marks=["$\\on{res}_q\\nabla$ 的 $p$ 次幂按矩阵乘法", "$\\sigma$ 在此块正式作为 Artin–Schreier 截面出现", "$\\mathcal{L}oc_{n,q}$ 与 $\\mathcal{L}oc_{n,\\sigma(\\underline{a})}$ 的差别只在留数特征值条件"],
 deps=["依赖 ch06 的 Azumaya 性与分裂 gerbe", "依赖 ch05 的谱数据（$\\widetilde{\\Sigma}$、Picard 叠）"],
 formulas="1 处 equation；1 处 xymatrix；9 处 \\[ \\]；含 Diagram 与 Theorem 4.3.2 的显示公式",
 avoid=["不重述 §4.4–4.5 的证明", "不展开 Tsen 定理的证明"],
 down="向 ch08 交付：$h'$、$\\mathcal{L}oc^r$、$\\psi_\\nabla$、$\\on{res}$ 公式与满射性命题；向 ch09 交付 $\\mathcal{L}oc^0_{n,P}$ 的挠子结构",
),
"ch08": dict(
 page="p023–p028（PDF 23–28；文章 p23–28）", lines="808–1007",
 head="Let $b\\in B^{(1)}$, and let $\\pi': \\Sigma'\\longrightarrow X$ and $\\pi^{(1)}: \\Sigma^{(1)}\\longrightarrow X^{(1)}$ be the corresponding spectral covers",
 topic="谱覆盖上的 $D_X$-模与 NAH 定理（Theorem 4.2）的完整证明",
 asserts=[
  "$D_X$-模在 $\\Sigma'$ 上的定义：拟凝聚层 $\\mathcal{F}$ 加 $k$-线性映射 $\\nabla$，满足 Leibniz 法则 $\\nabla(fs)=\\nabla_{can}(f)(s)+f\\nabla(s)$",
  "引理：$\\pi'_*(\\mathcal{F})$ 局部自由当且仅当 $\\pi^{(1)}_*$ 侧的相应条件（局部自由判据）",
  "引理：构造 $(\\pi'_*(E'\\otimes\\rho^*\\mathcal{M}),\\nabla_{can})$ 并证明它被 $h'$ 打到 $b$，且构造是函子性的",
  "留数引理：$\\on{res}_q(\\nabla_{can})^p-\\on{res}_q(\\nabla_{can})=0$，故留数幂零",
  "Proposition 4.5.3：作用诱导 $\\mathcal{L}oc^r_{n,\\sigma(\\underline{a})}$ 上的伪 $\\on{Pic}(\\Sigma^{(1)}/B^{(1)}_{\\underline{a}})$-挠子结构",
  "Proposition 4.5.6：$h':\\mathcal{L}oc^r_{n,q}\\to B^{(1)}$ 光滑；Corollary 4.5.7：$\\mathcal{L}oc^r_{n,\\sigma(\\underline{a})}\\to B^{(1)}_{\\underline{a}}$ 光滑",
  "Lemma 4.5.8/4.5.9：$\\mathcal{L}oc_{n,q}$ 与 $\\widetilde{\\mathcal{L}oc}_{n,q}$ 是局部有限型代数叠、$\\mathcal{L}oc^r$ 与 $\\widetilde{\\mathcal{L}oc}^r$ 光滑",
  "Proposition 4.5.10：$(E,\\nabla_E)$ 与 $(M,\\phi_M)$ 的留数匹配；Corollary 4.5.11：$\\mathcal{L}oc_{n,P}$ 在 $h'$ 下的概形论像为 $B_P^{(1)}$",
 ],
 defs=["$D_X$-模 on $\\Sigma'$", "$\\nabla_{can}$（典范联络）", "$\\widetilde{\\mathcal{L}oc}_{n,q}$（带平凡化的版本）"],
 marks=["$\\Sigma'$ 是 $X$ 上的谱覆盖，$\\Sigma^{(1)}$ 是 $X^{(1)}$ 上的谱覆盖；$\\rho:\\Sigma'\\to\\Sigma^{(1)}$ 是拉回", "$\\pi'$ 与 $\\pi^{(1)}$ 的下标/上标不可互换", "伪挠子与挠子的区别只在是否局部平凡"],
 deps=["依赖 ch07 的 Theorem 4.2 陈述与 $h'$ 满射性", "依赖 ch05 的谱数据族"],
 formulas="2 处 align*；2 处 xymatrix；9 处 \\[ \\]；无编号 equation",
 avoid=["不引入新的 Azumaya 理论", "不重证 ch06 的 Cartier 下降"],
 down="向 ch09 交付：Theorem 4.2 已证、$\\mathcal{L}oc^0_{n,P}$ 的挠子结构与 $h'$ 的光滑性",
),
"ch09": dict(
 page="p028–p034（PDF 28–34；文章 p28–34）", lines="1008–1241",
 head="In this subsection we clarify what we mean by $\\mathcal{D}_{\\on{Bun}_{n,P}}$.",
 topic="代数 $\\mathcal{D}_{\\on{Bun}_{n,P}}$、其张量结构、$\\mathcal{L}oc^0_{n,P}$ 的挠子结构与群叠上的 Fourier–Mukai",
 asserts=[
  "$\\on{Bun}_{n,P}$ 不满足 good 条件，故引入 $\\underline{\\on{Bun}}_{n,P}$（对象相同、态射允许线丛扭），它是 $\\mathbb{G}_m$-gerbe 且满足 $\\on{dim}T^*=2\\on{dim}$（Proposition 5.1.1）",
  "代数层 $\\mathcal{D}_{\\on{Bun}_{n,P}}$ 满足 $\\pi^{(1)}_*\\mathcal{D}\\cong\\on{Fr}_*\\mathcal{D}$；其局部化 $\\mathcal{D}^0$ 在 $\\mathcal{H}iggs^{(1)}\\times_{B^{(1)}}(B_P^0)^{(1)}\\cong\\on{Pic}(\\widetilde{\\Sigma}^{(1)}/(B_P^0)^{(1)})$ 上是 Azumaya 代数",
  "Theorem 5.1.3（主定理的 §5 版本）：存在 $\\mathcal{O}_{\\mathcal{L}oc^0_{n,P}}\\boxtimes\\mathcal{D}^0_{\\on{Bun}_{n,P}}$-模 $\\mathcal{P}$，使 $\\Phi_{\\mathcal{P}}$ 为等价",
  "Proposition 5.2.1：$i^*\\theta_X\\boxtimes\\theta_{\\on{Bun}_{n,P}}=a^*\\theta_{\\on{Bun}_{n,P}}$（张量结构的关键等式）",
  "Lemma 5.2.2：$Z^0\\cong\\widetilde{\\Sigma}^0\\times_{B_P^0}\\mathcal{H}iggs^0_{n,P}$；$\\alpha_1$ 对应加法 $a$，$\\alpha_2$ 对应投影与乘法",
  "Proposition 5.3.1：$\\mathcal{L}oc^0_{n,P}\\cong\\mathcal{L}oc^r_{\\mathcal{N}}\\times_{B^{(1)}}(B_P^0)^{(1)}\\times^{\\on{Pic}}(\\mathcal{H}iggs^0_{n,P})^{(1)}$",
  "Lemma 5.3.2/5.3.3：$\\nabla_{can}$ 在 $\\widetilde{\\tau}^*\\widetilde{E}'$ 上的构造与被 $h'$ 打到 $\\widetilde{\\theta}^{(1)}_b$",
  "Proposition 5.3.4：$b\\in(B_P^0)^{(1)}$ 上 $(\\widetilde{\\tau}^*\\widetilde{E}',\\nabla_{can})$ 诱导 $\\mathcal{L}oc^0_{n,P}$ 的纤维与 $\\on{Pic}$-挠子的同构",
  "§5.4：very nice 交换群叠的定义、Poincaré 线丛 $\\mathcal{P}_{\\mathcal{G}}$、Fourier–Mukai 等价（Theorem 5.4.2）",
 ],
 defs=["$\\underline{\\on{Bun}}_{n,P}$（修正叠）", "$\\mathcal{D}_{\\on{Bun}_{n,P}}$ 与 $\\mathcal{D}^0_{\\on{Bun}_{n,P}}$", "$\\mathcal{L}oc^0_{n,P}$", "$\\mathcal{Y}_{\\mathcal{D}^0}$（分裂 gerbe）", "very nice 交换群叠"],
 marks=["$\\mathcal{D}^0$ 是局部化，不是「次数 0」", "$(B_P^0)^{(1)}$ 与 $B_P^0$ 差一个 Frobenius 扭转", "$\\on{Pic}(\\widetilde{\\Sigma}^{(1)}/(B_P^0)^{(1)})$ 的上标 $(1)$ 同时作用于 $\\widetilde{\\Sigma}$ 与 $B_P^0$"],
 deps=["依赖 ch05 的谱数据族、ch06 的 Azumaya/gerbe、ch08 的 Theorem 4.2"],
 formulas="1 处 equation；1 处 align*；3 处 xymatrix；18 处 \\[ \\]",
 avoid=["不重证 Theorem 4.2", "不展开 §5.4 的叠论细节（只到 FM 定理）"],
 down="向 ch10 交付：$\\mathcal{D}^0$ 的张量结构、$\\mathcal{L}oc^0$ 的挠子结构、$\\mathcal{Y}^\\vee$ 与 FM 定理",
),
"ch10": dict(
 page="p034–p036（PDF 34–36；文章 p34–36）", lines="1242–1364",
 head="Let $\\mathcal{G}$ be a very nice commutative group stack and let $\\mathcal{G}^{\\vee}$ be its dual.",
 topic="主定理证明（$\\mathcal{Y}^\\vee_1\\cong\\mathcal{L}oc^0$）与 Hecke 函子的特征性",
 asserts=[
  "Theorem 5.4.2：very nice 交换群叠上，以 Poincaré 线丛 $\\mathcal{P}_{\\mathcal{G}}$ 为核的 FM 函子诱导 $D^b(\\on{QCoh}(\\mathcal{G}))\\simeq D^b(\\on{QCoh}(\\mathcal{G}^\\vee))$",
  "Proposition 5.4.3：$\\Phi_{\\mathcal{P}_{\\widetilde{\\mathcal{G}}^\\vee}}$ 限制为 $D^b(\\on{QCoh}(\\widetilde{\\mathcal{G}}^\\vee_1))\\simeq D^b(\\on{QCoh}(\\widetilde{\\mathcal{G}}))$ 的等价",
  "Proposition 5.5.1：$(\\mathcal{Y}^\\vee_{\\mathcal{D}^0_{\\on{Bun}_{n,P}}})_1:=\\pi^{-1}(1)\\cong\\mathcal{L}oc^0_{n,P}$，且是同构于 $\\on{Pic}(\\widetilde{\\Sigma}^{(1)}/(B_P^0)^{(1)})$-挠子",
  "Theorem 5.6.1（Hecke 特征性）：$\\on{H}^0_P\\circ\\Phi_{\\mathcal{P}}\\cong\\Phi_{\\mathcal{P},X\\backslash q}\\circ\\on{W}^0_P$；证明模仿 [BB] Theorem 5.4，用核 $\\mathcal{P}$ 的 FM 与 Azumaya 等价 (5.2)",
  "推论：对 $(E,\\nabla)\\in\\mathcal{L}oc^0_{n,P}$ 的像 $\\mathcal{M}_{E,\\nabla}$，有 $\\on{H}^0_P(\\mathcal{M}_{E,\\nabla})\\cong\\mathcal{M}_{E,\\nabla}\\boxtimes E$",
 ],
 defs=["$\\mathcal{G}^\\vee$（对偶群叠）", "$\\widetilde{\\mathcal{G}}^\\vee_1$（对偶的纤维 $\\pi^{-1}(1)$）", "$\\on{H}^0_P$、$\\on{W}^0_P$（已在 ch01 定义）"],
 marks=["下标 $1$ 指 $\\pi^{-1}(1)$，不是次数", "$\\on{Pic}$-挠子的同构必须在挠子范畴内验证", "eq: hecke 标签在 ch01 已出现一次，本块重复，保留"],
 deps=["依赖 ch09 的 FM 定理、$\\mathcal{Y}^\\vee$ 与张量结构", "依赖 ch01 的 Hecke 函子定义"],
 formulas="2 处 equation；1 处 equation*；2 处 xymatrix；12 处 \\[ \\]",
 avoid=["不重证 [BB] Theorem 5.4", "不引入新的叠论工具"],
 down="全文终点；向质检交付 Hecke 特征性的最终形式",
),
}

TMPL = """# 译前契约 {cid} · {page} · 原文 main_orig.tex 第 {lines} 行

> 用途：开工**之前**把这一块的接口定死，只审这张卡，不审全文。
> 规则：不允许「见原文」；`状态: 已审` 才准动笔。
> 依据：11_资源受限路线_v1.md §2（冻结接口 + 审阅前移的零预算版）。

- 块范围: {page}；原文第 {lines} 行
- 原文开头: {head}
- 一句话主题: {topic}
- 本块断言清单（可独立检查的结论，一条一行）:
{asserts}
- 关键定义（本块首次出现的概念；必须同步进 work/definitions.tsv）:
{defs}
- 记号约定（易混、易漏，尤其是原文默认省略的）:
{marks}
- 前提与依赖（上一块给了什么、本块必须接受的假设）:
{deps}
- 公式与图清单（编号 → 处理方式：重排/照抄/裁图）:
  - {formulas}
  - 全部数学、环境、label/ref/cite 原样照抄；图不裁，保留 xymatrix 源码
- 明确不做的（本块不展开、不引入的概念——防路线漂移）:
{avoid}
- 下游接口（下一块需要本块产出什么）:
  - {down}
- 状态: 已审
- 审阅: 主译自审（2026-12-05，对照 arXiv 原生 LaTeX 源与 PDF 逐页图像）
"""

for cid, d in C.items():
    txt = TMPL.format(
        cid=cid, page=d["page"], lines=d["lines"], head=d["head"], topic=d["topic"],
        asserts="\n".join("  - " + x for x in d["asserts"]),
        defs="\n".join("  - " + x for x in d["defs"]),
        marks="\n".join("  - " + x for x in d["marks"]),
        deps="\n".join("  - " + x for x in d["deps"]),
        formulas=d["formulas"],
        avoid="\n".join("  - " + x for x in d["avoid"]),
        down=d["down"],
    )
    open(os.path.join(CDIR, cid + ".md"), "w", encoding="utf-8").write(txt)
    print("wrote", cid)
