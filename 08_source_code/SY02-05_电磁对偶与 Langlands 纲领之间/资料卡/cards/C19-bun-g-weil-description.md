---
id: C19
title: "非交换的舞台：Bun_G、自守函数与 Weil 双商描述"
type: "概念"
sources:
  - "PDF pp.115–116，(9.1)–(9.11)，定理 5 (Weil)"
  - "PDF p.121–122，(9.52)–(9.61)"
related: [C09, C20, C27, C29, C34, C49]
status: "已核；定义与 Weil 描述（Beauville–Laszlo 用于粘合）"
---

# C19｜非交换的舞台：$\operatorname{Bun}_G$、自守函数与 Weil 双商描述

## 一句话

把交换的线丛模叠 $\operatorname{Pic}$ 换成主 $G$-丛模叠 $\operatorname{Bun}_G(C)$，就是非交换几何类域论的舞台；Weil 描述把它写成 $G(F)\backslash G(\mathbb A)/G(\mathcal O_{\mathbb A})$（或函数域的受限直积双商），从而显现出每一点处的局部 Hecke 对称。

## 精确内容

- 主 $G$-丛 $P\to C$ 局部平凡 $P|_U\simeq U\times G$（(9.1)–(9.2)）。模叠的 $R$-点为 $C\times\operatorname{Spec}R$ 上 $G$-丛的族模同构：$\operatorname{Bun}_G(C)(R)=\{P\to C\times\operatorname{Spec}R\}/\sim$（(9.3)）。$G=GL_n$ 给秩 $n$ 向量丛（Example 41）；$G=GL_1$ 给 Picard 叠 $\operatorname{Pic}(C)=|\operatorname{Pic}(C)|\times\mathrm{pt}/G_m$（(9.4)–(9.5)）。
- 有限域上忘掉叠自同构得到同构类集合；非分歧（限制增长型）自守函数是函数 $\operatorname{Bun}_G(C)(\mathbb F_q)$ 的（或 $|\operatorname{Bun}_G(C)(\mathbb F_q)|$ 上的）函数（(9.6)）。
- **Weil 描述（Theorem 5，p.115）**：$G$-丛在一般点处有理解、在每点形式平凡；过渡数据给受限直积元素，且 $\operatorname{Aut}$ 的模掉关系得到
  $$|\operatorname{Bun}_G(C)(k)|\simeq G(F_C)\backslash\prod\nolimits^{0}_{x\in C}G(K_x)/\prod_{x\in C}G(\mathcal O_x)=G(F)\backslash G(\mathbb A_G)/G(\mathcal O_{\mathbb A}),\qquad (9.8)\text{–}(9.9).$$
  数域版本对应 $G(\mathbb Q)\backslash G(\mathbb A_{\mathbb Q})/G(\mathcal O_{\mathbb A})$ 与实位处的局部条件（(9.12) 起）。Beauville–Laszlo 说明形式邻域补丁能粘出真正丛（p.116）。
- 交换情形 $K_x^\times/\mathcal O_x^\times\simeq\mathbb Z$ 给除子次数；非交换时局部商不是群而是仿射 Grassmann 形 $\mathrm{Gr}_G=G(K_x)/G(\mathcal O_x)$（(9.10)–(9.11)）——丛的模叠不再有群结构，但每个点有局部对称性。

## 为何重要

$\operatorname{Bun}_G$ 的（上）同调/层范畴 $\operatorname{Shv}(\operatorname{Bun}_G(C))$ 就是几何 Langlands 的 A 侧 $\mathcal A_G(C)$；Weil 双商使“局部陪集空间 + 全局粘合”分解可见，进而让局部 Hecke 代数作用其上。没有群结构是迫使作者转向 Hecke 范畴和非交换几何的原因。

## 前置

主丛/向量丛、局部域与整体 adele、模叠基本语言；C09 的 GL1 情形对照。Ben-Zvi 的 Weil 定理在此是对曲线/数域的经典限制直积描述。

## 常见混淆

- **把 $\operatorname{Bun}_G$ 当普通概形或同构类集合。** 它有自同构（尤其稳定自同构、$B G$ 因子），$\operatorname{Bun}_{GL_1}=\operatorname{Pic}$ 本身就是叠；丢掉叠结构会在 Hecke 对应与 $L$-函数几何中出错。
- **把 $G(\mathbb A)$ 当整个直积。** 定义为受限直积：除有限多个 $x$ 外都在 $G(\mathcal O_x)$ 内；否则整体对象/函数空间完全不对。
- **把 (9.11) 的 $\mathrm{Gr}_G=G(K)/G(\mathcal O)$ 当作群。** $G(\mathcal O)$ 非正规，商只是集合/ind-概形；当 $G=GL_n$ 它是格空间，当 $G$ 交换才是格本身。
- **把自同构模掉的程度忽略。** p.115 Definition 2 明确先用同构类的离散集合定义函数，后文层/叠版本要重新加回稳定自同构。

## 讨论题

为什么 $\operatorname{Bun}_{GL_1}=\operatorname{Pic}$ 有“度数 + Jacobian + $B\mathbb G_m$”三部分，而 $\operatorname{Bun}_G$ 对非交换 $G$ 没有群结构？Weil 描述中 $G(F)$ 相当于交换情形的哪个主子群？若 $C$ 换成数域，$K_x$ 换成 $\mathbb Q_p$ 与 $\mathbb R$ 后需要怎样修改 $G(\mathcal O_x)$？

相关卡：C09、C20、C27、C29、C34、C49。
