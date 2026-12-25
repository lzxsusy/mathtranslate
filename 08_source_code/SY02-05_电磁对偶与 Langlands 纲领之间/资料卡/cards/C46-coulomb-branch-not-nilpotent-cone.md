---
id: C46
title: "易错：Coulomb 分支 ℳ⁰=𝔥ᵛ*[2]/W 不是幂零锥"
type: "易错点"
sources:
  - "PDF p.271，(16.51)–(16.54)"
  - "PDF p.273，(16.64)–(16.67)；p.262–263 节点例子"
  - "吸收自原料_R3 C06；旧概括误标见 review_R3 A18"
related: [C30, C43, C44, C48, C49]
status: "已核；终稿对齐：Coulomb 旧概括已直接改正、旧注重写、R3 N16-2 可见；AG 等价本身仍带问号/未证"
---

# C46｜易错：Coulomb 分支 $\mathcal M^0=\mathfrak h^{\vee*}[2]/W$ 不是幂零锥

## 一句话

$\mathcal M^0=\mathfrak h^{\vee*}[2]/W$ 是 Cartan 子代数的 Weyl 商（即 $\mathcal N=4$ 理论的 Coulomb 分支），不是幂零锥；特征多项式映射
$$\mathcal M^1=\mathfrak g^{\vee*}[2]/G^\vee\longrightarrow\mathcal M^0=\mathfrak h^{\vee*}[2]/W$$
的靶是整个 Cartan 商，而幂零锥只是 $\chi^{-1}(0)$。Arinkin–Gaitsgory 的“幂零奇异支撑”限制的是 $T^*[1]\operatorname{Loc}_{G^\vee}\to\mathcal M^0$ 的 $0$-纤维，而不是把 $\mathcal M^0$ 本身叫幂零锥。

## 精确内容

- 局部算子：$\operatorname{End}_{\operatorname{QC}(\mathrm{pt}/G^\vee)}(\mathrm{triv})$ / 导出版。由 Chevalley 限制
  $$(\operatorname{Sym}\mathfrak g^\vee[−2])^{G^\vee}=\operatorname{Sym}(\mathfrak h^\vee)^{W}=\mathcal O(\mathfrak h^{\vee*}[2]/W)$$
  （原书 p.271 (16.51) 左边带括号提醒等变；Cartan 的 $H$ 在别处用，这里记 $\mathfrak h$）。故
  $$\mathcal M^0:=\operatorname{Spec}\,\mathcal O(\mathcal M^1)^{G^\vee?}\simeq\mathfrak h^{\vee*}[2]/W\quad\text{（通常称 Coulomb 分支）}\qquad (16.52)\text{–}(16.53)$$
  更准确说 $\mathcal M^0$ 是由 $\mathcal M^1$ 的 $G^\vee$-不变函数/GIT 商给出；原书 (16.52) 写 $\mathcal M^1=\mathfrak g^{\vee*}[2]/G^\vee$，$\mathcal M^0=\mathfrak h^{\vee*}[2]/W$，映射为特征多项式
  $$\chi:\mathcal M^1\to\mathcal M^0.\qquad (16.54)$$
- 将移位暂忘，$\chi:\mathfrak g^{\vee*}\to\mathfrak h^{\vee*}/W$ 是多项式不变式映射；其零纤维
  $$\mathcal N=\{\xi\in\mathfrak g^{\vee*}:\chi(\xi)=0\}$$
  是幂零锥，只是 $\mathcal M^0$ 里点 $0$ 的原像，并非整个靶。加入次数 $[2]$ 后相应陈述在分次/导出意义下理解。
- 奇异支撑匹配：$\operatorname{Loc}_{G^\vee}(C)$ 是 lci 且 $T^*[1]\operatorname{Loc}_{G^\vee}$ 上有 $\mathcal M^0$ 值的特征多项式映射（C43、p.273 (16.64)）。$B$-侧局部算子 $\mathcal O(\mathfrak h^{\vee*}[2]/W)$ 通过测量奇异支撑作用在 $\operatorname{QC}^!(\operatorname{Loc})$ 上；A 侧 $\operatorname{Shv}(\operatorname{Bun}_G)$ 由 $H^*_G(\mathrm{pt})$ 挠，生活在 $0\in\mathcal M^0$（(16.66)），于是 AG 建议限制到零纤维：
  $$\operatorname{Shv}(\operatorname{Bun}_G)\overset{?}{\simeq}\operatorname{QC}^!_{\mathcal N}(\operatorname{Loc}_{G^\vee}),\qquad (16.65)\text{–}(16.67)$$
  即带幂零奇异支撑的 ind-coherent sheaves，而非整个 $\operatorname{QC}^!$。光滑点对应 cuspidal Langlands 参数，非尖点由奇异支撑组织（Remark 116）。

## 为何重要

这一区分直连“朴素几何 Langlands 为何失败”（C30）与修正版本：Coulomb 分支是整个不变式商，平凡/可约参数对应非零不变式值或奇异方向；只有 $0$-纤维上的层才与 A 侧挠模/尖点对应。若把 $\mathcal M^0$ 叫幂零锥，会同时算错参数空间、支撑条件与谱侧范畴。

## 前置

C43、C44；有限维复约化群的 Chevalley 限制、根/权、特征多项式映射；invariant functions 与 GIT 商。无需先学完整 Coulomb 分支物理。

## 常见混淆

- **“Coulomb 分支是幂零锥”**。错：$\mathcal M^0$ 是整个 Cartan 商 $\mathfrak h^{\vee*}[2]/W$；幂零锥 $\mathcal N=\chi^{-1}(0)$ 是它的特殊纤维（在 $\mathfrak g^{\vee*}$ 中）。旧 keytakeaways 的误标已被 R3 A18 确认。
- **把 $\mathcal M^1$ 叫 Coulomb 分支。** $\mathcal M^1$ 是线算子真空/余伴随商，带 3-移位辛结构；$\mathcal M^0$ 是局部算子真空/仿射 Poisson GIT 商。
- **把“幂零奇异支撑”理解为 $\operatorname{Loc}$ 上所有层。** 它是 $T^*[1]\operatorname{Loc}$ 上奇异支撑落在 $\chi$ 的 $0$-纤维的条件；一般层/非零特征值对应非尖点/Eisenstein 方向。
- **把 $G^\vee$ 的等变取商与 Weyl 商混。** $\operatorname{Sym}\mathfrak g^{\vee\,G^\vee}=\operatorname{Sym}\mathfrak h^{\vee W}$ 是 Chevalley 定理；$\mathcal M^1=\mathfrak g^{\vee*}/G^\vee$ 与 $\mathcal M^0=\mathfrak h^{\vee*}/W$ 是不同维数空间的商。

## 讨论题

对 $G^\vee=GL_2$，写出 $\mathcal M^1$ 与 $\mathcal M^0$ 的维数（移位忽略）及 $\chi$ 的显式公式（特征多项式系数），指出幂零锥是哪条纤维。为什么 $A$ 侧的挠模条件对应 $B$ 侧的零纤维条件？非零特征值与“一般位置/非尖点”有什么几何对应？

相关卡：C30、C43、C44、C48、C49。
