---
id: C47
title: "相对谱：从边界条件恢复的不只是 GIT 商，而是带矩映射的哈密顿空间"
type: "概念"
sources:
  - "PDF pp.281–282，(17.4)–(17.11)"
  - "PDF pp.291–292，(17.85)–(17.90)；吸收自原料_R3 C07"
related: [C07, C41, C44, C48, C50, C51]
status: "已核；原文的四维 TFT 边界条件/相对谱构造与物理动机"
---

# C47｜相对谱：从边界条件恢复的不只是 GIT 商，而是带矩映射的哈密顿空间

## 一句话

给四维 TFT $\mathcal Z$ 的边界条件 $\mathcal T$，对象 $\mathcal T(S^2)\in\mathcal Z(S^2)$ 是线算子范畴中的 $E_3$（分次 Poisson）代数；取**相对谱**得到哈密顿 $G^\vee$-空间 $M^\vee$ 连同矩映射 $M^\vee/G^\vee\to\mathfrak g^{\vee*}/G^\vee$，而普通 $\operatorname{Spec}$ 只给仿射 GIT 商 $M^\vee//G^\vee=\operatorname{Spec}\mathcal O(M^\vee)^{G^\vee}$，丢掉等变/矩映射方向。

## 精确内容

- 边界条件视为从平凡理论到 $\mathcal Z$ 的态射 $\mathcal T\in\operatorname{Hom}(\mathbf 1,\mathcal Z)$（(17.4)），故对 $\dim N\le3$ 得 $\mathcal T(N)\in\mathcal Z(N)$（(17.5)–(17.6)）。取 $N=S^2\times I$ 且一端标 $\mathcal T$，得线算子范畴中的对象 $\mathcal T(S^2)\in\mathcal Z(S^2)$，它是 $E_3$（分次 Poisson）代数对象（p.282）。
- 对 $\mathcal Z=\mathcal B_{G^\vee}$，线算子为 $\mathcal B_{G^\vee}(S^2)=\operatorname{QC}(\mathfrak g^{\vee*}/G^\vee)$（(17.8)，省略次数移位 $2$；比较 C44 的 $T^*[3]$ 版本）。于是 $\mathcal T(S^2)$ 是 $\operatorname{QC}(\mathfrak g^{\vee*}/G^\vee)$ 中的 $E_3$-代数；取相对谱给
  $$\mu:M^\vee/G^\vee\longrightarrow\mathfrak g^{\vee*}/G^\vee,\qquad (17.9)$$
  即 $M^\vee$ 的哈密顿 $G^\vee$-作用矩映射。若只取非相对 $\operatorname{Spec}$：
  $$\operatorname{Spec}\mathcal O(M^\vee)^{G^\vee}\simeq M^\vee//G^\vee\qquad (17.10)$$
  是仿射 GIT 商，只记不变量函数，不含矩映射/稳定自同构方向。相对谱保留作用：$\operatorname{QC}(\mathfrak g^{\vee*}/G^\vee)\curvearrowright\operatorname{QC}(M^\vee)^{G^\vee}$ 由拉回给出（(17.11)），即体线算子作用于边界线算子。
- 物理类比：四维 $\mathcal N=4$ 规范理论边界条件给三维带 $G^\vee$-对称的理论；若来自 $G^\vee\curvearrowright M^\vee$ Hamiltonian，Rozansky–Witten 模型是其代表。作者称此构造像三维 Coulomb 分支构造（Braverman–Finkelberg–Nakajima）但这里是 4d→3d 边界（p.282）。对 $M^\vee=T^*X^\vee$ 的“最贪心希望”与 A 侧 $G\curvearrowright T^*X$ 匹配见 C50。

## 为何重要

它把物理的“边界条件=带对称的低维理论”提升为可做代数几何的构造，并解释第17章为什么最终的对象是 Hamiltonian $G^\vee$-空间 $M^\vee$（或 $M^\vee/G^\vee$ 的叠商，而不是 GIT 商）：$L$-函数的局部数据是 $\mathcal O(M^\vee/G^\vee)$ 在 $\operatorname{QC}(\mathfrak g^{\vee*}/G^\vee)$ 中的代数，而不是只看 $\mathcal O(M^\vee)^{G^\vee}$。周期侧的对偶 $M=T^*X$ 也来自同一词典（C51）。

## 前置

C07、C08、C44 的线算子/ $E_3$；Hamiltonian 作用、矩映射与 GIT 商的基本定义；$\operatorname{QC}$ 拉回的方向。C48–C51 是应用。

## 常见混淆

- **把相对谱等同于普通 $\operatorname{Spec}$。** 普通 $\operatorname{Spec}$ 只给 $\mathcal O(M^\vee)^{G^\vee}$ 的谱、即 GIT 商；相对谱还保留到 $\mathfrak g^{\vee*}/G^\vee$ 的矩映射，以及等变层/分次信息。
- **把叠商 $M^\vee/G^\vee$ 与 GIT 商 $M^\vee//G^\vee$ 混。** 前者保留轨道/稳定自同构，后者是仿射不变量环的谱；$L$-观察与局部化常需前者，但 $G$-不变函数环给后者。
- **把 $\mathcal T(S^2)$ 仅当普通交换结合代数。** 它是 $E_3$/分次 Poisson 代数对象；只记 $H^*$ 环或只取普通 $\operatorname{Spec}$ 会丢高阶括号/矩映射/移位。
- **把 (17.8) 的非导出 $\operatorname{QC}(\mathfrak g^{\vee*}/G^\vee)$ 与 C44 的导出 $T^*[3]$ 当冲突。** 原文明确说这里省略了 shift by 2；越往导出版本，靶应看成 $\mathfrak g^{\vee*}[2]/G^\vee$，但相对谱/矩映射的骨架已在此显现。

## 讨论题

对 $M^\vee=T^*X^\vee$，矩映射 $\mu:T^*X^\vee\to\mathfrak g^{\vee*}$ 如何由 $X^\vee$ 上的 $G^\vee$-作用与配对给出？为什么 $\mathcal O(M^\vee)^{G^\vee}$ 不能记录矩映射的纤维？如果只取 $M^\vee//G^\vee$，你会怎样误判 $L$-函数的参数依赖（接 C48）？相对谱的等变方向与 C44 的 $[2]$ 移位如何相容？

相关卡：C07、C41、C44、C48、C50、C51。
