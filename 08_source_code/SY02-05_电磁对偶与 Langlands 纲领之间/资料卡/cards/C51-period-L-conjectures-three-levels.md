---
id: C51
title: "周期—L-函数猜想的三个层次：整体数值、整体几何、局部几何"
type: "猜想"
sources:
  - "PDF p.297，(17.132)–(17.140)"
  - "PDF pp.298–301，(17.141)–(17.163)，Conjectures 3–5"
  - "吸收自原料_R3 C10"
related: [C37, C47, C48, C49, C50]
status: "已核；原文 Conjecture 3/4/5 明确为猜想，不是定理"
---

# C51｜周期—$L$-函数猜想的三个层次：整体数值、整体几何、局部几何

## 一句话

对球簇 $G\curvearrowright X$ 与自守形式 $\varphi$（对应 Galois 参数 $\rho:\operatorname{Gal}\to G^\vee$），BZ–Sakellaridis–Venkatesh 纲领猜想：整体数值上 $|\mathcal P_X(\varphi)|^2=L(\rho,M^\vee)$；整体几何上 A 侧周期层 $\mathcal P_X=\pi_*k$ 与 B 侧 $L$-层 $\mathcal L_{M^\vee}$ 对应；局部几何上 $M^\vee$ 是 $X(K)/G(\mathcal O)$ 的 Plancherel 测度支撑的范畴化，$\operatorname{Shv}(X(K)/G(\mathcal O))\simeq\operatorname{QC}(M^\vee/G^\vee)$。这些是猜想，不是本书已证结论。

## 精确内容

- **周期侧**：$G\curvearrowright X$ 给 $\operatorname{Bun}_G^X=\prod' X(K)/G(\mathcal O)=\operatorname{Map}(C,X/G)$，投影 $\pi:\operatorname{Bun}_G^X\to\operatorname{Bun}_G$（(17.136)）。对自守形式 $\varphi$，
  $$\mathcal P_X(\varphi)=\langle\Theta_X,\varphi\rangle_{\operatorname{Bun}_G}=\int_{\operatorname{Bun}_G^X}\pi^*\varphi,\qquad \Theta_X=\pi_*k\ \text{（周期层/核）}\qquad (17.138)\text{–}(17.140).$$
  Abel 情形对应 $\operatorname{Pic}^{\mathbb A^1}$ 上线丛加截面、$\Theta=\pi_*k$，$\Theta_\Phi(L)=\#H^0(C,L)$（(17.132)–(17.135)）。收敛/解析性质由球性（spherical varieties）的有限性假设保证（p.298）。
- **微局部/量子化图景**：周期理论应理解为 $M=T^*X$（Hamiltonian $G$-空间）的“自守量子化”，而非仅 $X$；Tate 函数方程来自 $\mathbb A^1$ 上的 Fourier 变换，而 Fourier 是 $T^*\mathbb A^1$ 的对称性，这解释为何 $L$-函数依赖于 $T^*\mathbb A^1$ 而不仅是 $\mathbb A^1$（p.298）。Whittaker 周期来自扭余切丛，theta 对应来自非余切丛的辛表示。球性在 $M$ 侧类比为 $\mathcal O(M)^G$ 为 Poisson 交换（重数 $1$/超球性 Hamiltonian 空间）。
- B 侧由重构得到对偶 Hamiltonian $G^\vee$-空间 $M^\vee$（(17.141)）；周期与 $L$-函数由此对接。**Conjecture 3（整体数值/算术，p.298）**
  $$\boxed{|\mathcal P_X(\varphi)|^2=L(\rho,M^\vee)}\qquad (17.142)$$
  其中 $\varphi\leftrightarrow\rho$；平方来自秘密地是 $M=T^*X$ 而非 $X$（Remark 125）。
- **Conjecture 4（整体几何，p.299）**：B 侧 $L$-层 $\mathcal L_{M^\vee}\in\operatorname{QC}^!(\operatorname{Loc}_{G^\vee})=\mathcal B_{G^\vee}(C)$ 沿 $\operatorname{Loc}^{X^\vee}_{G^\vee}\to\operatorname{Loc}_{G^\vee}$ 前推（(17.143)–(17.144)）；A 侧 $\mathcal A_G(C)=\operatorname{Shv}(\operatorname{Bun}_G(C))$ 内周期层 $\mathcal P_X=\pi_*k$（(17.145)–(17.147)）。两个对象应通过几何 Langlands 对应。
- **Conjecture 5（局部几何，p.300–301）**：在局部域，球面函数/Plancherel 测度一侧的范畴化对象 $A_X=\operatorname{End}_{\mathcal H}(\Phi)$ 给对偶 $M^\vee$；基本猜想为
  $$\operatorname{Shv}(X(K)/G(\mathcal O))\simeq\operatorname{QC}(M^\vee/G^\vee),\qquad (17.162)$$
  与 $\mathcal H\simeq|\operatorname{Rep}(G^\vee)|\simeq\operatorname{QC}(\mathfrak g^{\vee*}/G^\vee)$（Satake，R3 校记原印 $\operatorname{Rep}(T),\Lambda$ 等）的 Hecke 作用相容（(17.149)–(17.163)）。$M^\vee$ 是 Plancherel 测度支撑的几何版本；线算子匹配是局部几何版本的核心。
- 文中还给出局部数值影子：$\mathcal H\simeq|\operatorname{Rep}(G^\vee)|$ 作用在 $L^2(X(K)/G(\mathcal O))$，球函数 $\Phi=\mathbf 1_{X(\mathcal O)}$ 的矩 $\langle H_v\cdot\Phi,H_w\cdot\Phi\rangle$ 决定 Plancherel 测度（(17.148)–(17.153)）；这些是启发/背景，不把 Conjecture 3–5 的“猜想”状态抹去。

## 为何重要

它是全课程的终点与最集中的开放问题清单：把 Langlands 对偶、自守周期、$L$-函数、Plancherel 测度、因子化同调、微局部/奇异支撑全部放进“边界条件对偶”一个框架。讨论班用它区分三类工作：已证的结构（$\mathcal H$ Satake、$L$-可观测层构造、因子化同调形式陈述）、物理启发的猜测量化（$M^\vee$ 来自边界条件），以及尚待证明的数值/几何等价（Conjectures 3–5）。

## 前置

C37、C47–C50；自守形式、周期积分、$L$-函数、Plancherel 测度的基本概念；球簇定义可只记“$G(\mathcal O)$ 在 $X(K)$ 上开轨道有限/重数自由”的直观。严格陈述需 BZ–Sakellaridis–Venkatesh 的工作，原文只给纲要。

## 常见混淆

- **把三个猜想当已证定理。** 原文标题明写 Conjecture 3/4/5；作者多次用“hope/we expect/this is a bit nebulous”。可讲其动机与可检验例子，但不能在答题中写“周期等于 $L$ 的平方已证”。
- **把 $|\mathcal P_X|^2$ 当普通复共轭的模平方只是分析需要。** 它来自 $M=T^*X$ 的微局部结构/自守量子化；在函数域几何版对应 $\mathcal L_{M^\vee}$ 的适当配对，不能只当取绝对值。
- **把 Conjecture 5 中的 $M^\vee/G^\vee$ 当 GIT 商。** 它是 Hamiltonian 约化的叠商，与相对谱/矩映射保持稳定自同构；GIT 商丢矩映射/稳定子，无法承载 Plancherel 的支撑。
- **把 $X(K)/G(\mathcal O)$ 与 $\operatorname{Bun}_G^X$ 混。** 前者是局部球面函数/局部几何猜想中的空间，后者是整体曲线上的丛模叠；整体与局部由 Satake/Hecke 与边界条件连接，不是同一对象。
- **用 $\mathcal O(X)$/普通函数替代 $\operatorname{Shv}$ 或 $\operatorname{QC}^!$。** 层范畴与（ind-）相干层保留奇点、稳定自同构与高阶结构；只取普通函数或 $L^2$ 会看不到 $M^\vee$ 的范畴化对象。

## 讨论题

在 $G=GL_1$、$X=\mathbb A^1$ 的 Tate 情形，周期 $\mathcal P_X(\varphi)$ 与 $\zeta$-因子的函数方程如何由 $T^*\mathbb A^1$ 的 Fourier 变换解释（p.298）？为什么猜想说“周期范数平方”对应 $L(\rho,M^\vee)$ 而不是单个局部因子？若把 $X$ 从球簇换成非球簇，积分收敛与有限性在哪一步失败？Conjecture 5 若只在 $K$-点集合上而不在层范畴上陈述，会丢掉哪些 Plancherel/稳定子信息？

相关卡：C37、C47、C48、C49、C50。
