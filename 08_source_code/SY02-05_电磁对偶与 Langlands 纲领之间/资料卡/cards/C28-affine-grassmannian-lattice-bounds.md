---
id: C28
title: "易错：仿射 Grassmann 形中的格夹逼方向与 ind-概形结构"
type: "易错点"
sources:
  - "PDF p.181，(11.19)–(11.22)"
  - "吸收自原料_R2 C11；原印 (11.21) 反向见 review_R2 D08"
related: [C18, C21, C27, C29, C45]
status: "已核；终稿对齐：(11.21)正文已直接校正幂次、R2 N11 可见"
---

# C28｜易错：仿射 Grassmann 形中的格夹逼方向与 ind-概形结构

## 一句话

用极点阶 $N$ 约束 $GL_n(K)$ 中的 $\mathcal O$-格 $V(D)\subset K^n$ 时，正确的夹逼是
$$t^N\mathcal O^n\subset V(D)\subset t^{-N}\mathcal O^n\subset K^n\quad(N\ge0),$$
而不是原书 (11.21) 印的 $t^{-N}$ 在左、$t^N$ 在右。

## 精确内容

- 对 $G=GL_n$，$\mathrm{Gr}_{GL_n}=GL_n(K)/GL_n(\mathcal O)$ 是 $K^n$ 中的 $\mathcal O$-格（$K=\mathbb C((t))$ 或 $\mathbb F_q((t))$，$\mathcal O=\mathbb C[[t]]$ 等），即 $V(D)$ 满足 $V(D)\otimes_{\mathcal O}K\simeq K^n$（(11.19)–(11.20)）；等价的格只差 $GL_n(\mathcal O)$ 的换基。
- 因 $t$ 在 $\mathcal O$ 中，$t^N\mathcal O^n\subset\mathcal O^n\subset t^{-N}\mathcal O^n$。故若 $V(D)$ 的极点阶有界 $N$，下界必须是较小的 $t^N\mathcal O^n$，上界是较大的 $t^{-N}\mathcal O^n$。原印 $t^{-N}\mathcal O^n\subset V(D)\subset t^N\mathcal O^n$ 对 $N\ge0$ 不可能（除 $N=0$ 的退化端点），且与下句“两端商有限维”矛盾。R2 已看 p.181 原图确认。**终稿已把 (11.21) 正文直接改为 $t^N\mathcal O^n\subset V(D)\subset t^{-N}\mathcal O^n\subset K^n$，并附 R2 N11 可见注记录原文幂次颠倒及理由（R2 §7.1）。** 本卡开头即校正后的公式。
- 夹逼两端之差为有限维向量空间；$V(D)$ 给其中满足 $t$-稳定条件的子空间，故位于一个有限维 Grassmann 簇中。于是
  $$\mathrm{Gr}_n=\bigcup_{N\ge0}\{\text{有界格}\}\quad\text{是归纳极限的射影簇，即 ind-proper ind-概形}.\qquad (11.22)$$
  一般 $G$ 通过忠实表示嵌入 $GL_n$ 的 $\mathrm{Gr}$ 得到类似描述；对 $GL_n$，闭 $GL_n(\mathcal O)$-轨道由整数 $0\le k\le n$ 标号、同构于普通 Grassmann 簇（p.180 (11.17)–(11.18)）。

## 为何重要

夹逼方向决定了 $\mathrm{Gr}$ 的 ind-有限型拓扑/代数结构，是从无限维格空间过渡到有限维射影簇、再做等变/特征层（intersection cohomology 等）合法性的入口；若方向反，连“有限极点”都不能成立。它也是区分 p-进格模型（C21）与复表示论几何的关键细节。

## 前置

$\mathbb C[[t]]$ 与 Laurent 级数、$\mathcal O$-格与倒易；Grassmann 簇的基本概念；C27 前段。

## 常见混淆

- **把 $t^{-N}$ 当作“无穷小”或更小的格。** $t^{-N}$ 允许更多负次项，所以是更大的格；$t^N$ 才是更小。可在 $n=1$ 用 $t^{-1}\mathcal O\supsetneq\mathcal O\supsetneq t\mathcal O$ 检验。
- **把 $\mathrm{Gr}_{GL_n}$ 当作有限维射影簇。** 它只是可数个有限维子簇的并，每个有界 $N$ 部分才在有限维 Grassmann 中闭；$N$ 变动时无限并。
- **把 $GL_n(\mathcal O)$-轨道与 $GL_n(K)$-轨道混。** 闭球面轨道由 $k$（或一般 $G$ 的支配余权 $\lambda$）标号；这是几何 Satake 的 strata，非全部轨道。

## 讨论题

取 $n=1,N=1$，列出 $t\mathcal O\subset V\subset t^{-1}\mathcal O$ 的所有格（提示：一维 $K$-子空间都是 $K$，差一个标量；用 $t^j\mathcal O$ 的平移看）。为什么 $n=1$ 时 $\mathrm{Gr}_{GL_1}$ 只给整数？一般 $N$ 的夹逼里何时包含等号，是否影响 ind-概形描述？

相关卡：C18、C21、C27、C29、C45。
