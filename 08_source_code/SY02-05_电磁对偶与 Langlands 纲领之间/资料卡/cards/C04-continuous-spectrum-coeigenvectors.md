---
id: C04
title: "连续谱没有特征向量：余特征向量、商与分布"
type: "易错点"
sources:
  - "PDF pp.24–25，(2.24)–(2.30)"
  - "PDF p.25，Example 7"
related: [C03, C18, C46]
status: "已核；代数论证；终稿对齐：R1 N3 可见；有限开闭点处 Hom/纤维一致"
---

# C04｜连续谱没有特征向量：余特征向量、商与分布

## 一句话

对有限生成 $k[x]$-模，离散部分落在广义特征子空间 $\operatorname{Hom}(k_\lambda,V)$，连续部分却出现在商/纤维 $V\otimes k_\lambda$ 与对偶的分布里；不能把连续谱想象成“不可数多个特征向量的直和”。

## 精确内容

- $k[x]$ 是 PID，有限生成 $V$ 分解为挠部与自由部：
  $$V\simeq V_{\mathrm{tor}}\oplus V_{\mathrm{free}},\qquad V_{\mathrm{free}}\simeq k[x]^{\oplus r},\qquad (2.22)\text{–}(2.23)$$
  挠部按极大理想分解为 $\bigoplus_\lambda\bigoplus_i k[x]/(x-\lambda)^{e_i}$（(2.24)–(2.25)），即 Jordan 标准形。
- 真正的特征向量是 $\operatorname{Hom}_{k[x]}(k_\lambda,V)$（(2.26)）；它是子空间。有限集（点同时开闭）时子空间/商两种描述一致（p.24 (2.16) 后正文），一般点必须分开。纤维
  $$V\otimes_{k[x]}k_\lambda\qquad (2.27)$$
  是商，也是与对偶空间中的广义特征分布配对的对象。
- 取 $V=k[x]$ 为自由模：不存在 $\lambda$ 使 $(x-\lambda)^N=0$ 在整个 $V$ 上成立，所以没有特征向量；但每个 $\lambda$ 有满射 $V\twoheadrightarrow k_\lambda$，对应 $\delta_\lambda\in\operatorname{Hom}(V,k)$（(2.28)–(2.30)）。
- 分析原型：$L^2(\mathbb R)$ 上乘 $x$ 没有点支撑的 $L^2$ 特征函数；对偶算子里的 $e^{i\lambda x}$ 也不是 $L^2$。连续分解是直积分，不是直和；谱片以商而非子空间出现。

## 为何重要

这套区分在后面的量子化/层论中反复出现：连续谱对应非代数/非紧致方向，需要用分布、导出纤维或更大的函数范畴；只看点集特征值会把自由模误判为空谱。

## 前置

PID 上有限生成模分类、Jordan 型；$L^2(\mathbb R)$ 的基本分析；C03。

## 常见混淆

- “$\delta_\lambda$ 是 $V$ 的特征向量”：不是。它是 $V$ 上的线性泛函/分布，不活在原模里；本段正是用对偶的广义特征对象补足。
- “空特征值集意味着算子无谱”：自由部分的谱是连续统，点谱为空不等于谱为空。
- 把 (2.29) 的 $\operatorname{Hom}(V,k)$ 与线性代数里的普通对偶向量混为同一类；在拓扑情形需用连续/分布对偶。

## 讨论题

在 $k[x]/(x-\lambda)^2$ 中，$\operatorname{Hom}(k_\lambda,V)$ 与 $V\otimes k_\lambda$ 的维数各是多少？它们何时相等？把 $\lambda$ 看成“测量结果”时，哪一种对象对应投影到广义特征空间的算子，哪一种只对应读出常数项？

相关卡：C03、C18、C46。
