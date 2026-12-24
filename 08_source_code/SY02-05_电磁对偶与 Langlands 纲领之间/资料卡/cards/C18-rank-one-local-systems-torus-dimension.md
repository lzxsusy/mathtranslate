---
id: C18
title: "易错：亏格 g 曲面的秩 1 局部系统空间是 (C^×)^{2g}，不是 (C^×)^g"
type: "易错点"
sources:
  - "PDF p.112，(8.137)、(8.140)；(8.146)–(8.147)"
  - "PDF p.113，式(8.147)后两行（原印错误）；吸收自原料_R2 C04"
related: [C04, C15, C17, C26, C34]
status: "已核并纠正；终稿对齐：p113 两处正文已改 2g、旧注重写、R2 N04 可见"
---

# C18｜易错：亏格 $g$ 曲面的秩 1 局部系统空间是 $(\mathbb C^\times)^{2g}$，不是 $(\mathbb C^\times)^g$

## 一句话

对亏格 $g$ 的紧 Riemann 面 $C$，
$$\operatorname{Loc}_1(C)\simeq H^1(C,\mathbb Z)\otimes_\mathbb Z\mathbb C^\times\simeq(\mathbb C^\times)^{2g},$$
复维数 $2g$；原书在 (8.147) 后两次写成 $(\mathbb C^\times)^g$，是可核验的算术笔误。旧译与旧注曾照录；**终稿已把这两处正文直接改为 $(\mathbb C^\times)^{2g}$、重写错误旧注，并在原位附 R2 N04 可见注说明原印与理由（R2 §7.1）。**

## 精确内容

- $\operatorname{Loc}_1(C)=\operatorname{Hom}(\pi_1(C),\mathbb C^\times)=H^1(C,\mathbb Z)\otimes_\mathbb Z\mathbb C^\times$（p.112 (8.140)）；而 $H^1(C,\mathbb Z)\simeq H_1(C,\mathbb Z)\simeq\mathbb Z^{2g}$（(8.137)），故每个 $A$-周期、$B$-周期各给一个 $\mathbb C^\times$ 单值性，共 $2g$ 个因子。
- **de Rham 侧核对**：$\operatorname{Conn}_1^\flat(C)\to\operatorname{Jac}(C)$ 是仿射丛，底 $\operatorname{Jac}\simeq (S^1)^{2g}$ 复维数 $g$，纤维 $H^0(C,\Omega^1_C)\simeq\mathbb C^g$（$\dim\Gamma(\operatorname{Jac},\Omega^1)=\dim H^0(C,\Omega)=g$，(8.147)）；总维数 $g+g=2g$，与 Betti 侧一致。但总空间不同：$\operatorname{Conn}_1^\flat$ 是仿射丛，$\operatorname{Loc}_1(C)$ 是代数环面。
- 因此同一几何 CFT 有两种线性化（p.112 (8.136)）：Betti 侧 $\operatorname{Loc}(\operatorname{Pic}(C))\simeq\operatorname{QC}(\operatorname{Loc}_1C)$（C12/C15 的范畴版）；de Rham 侧 $D_{\operatorname{Pic}}\text{-}\mathbf{mod}\simeq\operatorname{QC}(\operatorname{Conn}_1^\flat C)$（(8.142)）。二者总维数相同并不使它们同构。

## 为何重要

这是一个最适合用来校准“相信计算而不相信摘要”的例子：原文/旧稿概括可能同时在正文与注释里重复同一错误，但同章前面的定义足以查出。它也说明“Betti 的紧环面”与“de Rham 的仿射丛”只在共同小对象/适当对应下比较，不能因纤维维数照抄 $g$。

## 前置

亏格 $g$ 曲面的 $H_1\simeq\mathbb Z^{2g}$；Riemann–Roch 的意义；C17–C18 语境。

## 常见混淆

- **“de Rham 纤维只有 $g$ 维，所以 Betti 对偶也 $g$ 维”。** 错在把纤维维数当总空间维数；底 $\operatorname{Jac}$ 还有 $g$ 个复方向。
- **把 $(\mathbb C^\times)^{2g}$ 写成 $\mathbb C^{2g}$。** Betti 空间是代数环面（乘法群），其复维数 $2g$ 不等于同构于向量空间；$\operatorname{Conn}_1^\flat$ 的纤维是加性向量空间，二者代数结构不同。
- **只数 $g$ 个独立 holomorphic 1-形式。** 局部系统的秩 1 单值性由整个 $H^1$（实维 $2g$）决定；只数全纯微分或 $d\log$ 的 $g$ 维子空间会漏掉反全纯方向。

## 讨论题

为什么 holonomy 表示的空间是 $(\mathbb C^\times)^{2g}$ 而周期向量在 $\mathbb C^g$ 中？写出 $g=1$ 时 $\operatorname{Loc}_1(E)$ 与 $\operatorname{Jac}(E)$ 的复维数作核对：总维数各是多少？两者的代数群结构差别在哪里？

相关卡：C04、C15、C17、C26、C34。
