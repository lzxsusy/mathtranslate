---
id: C21
title: "易错：Bruhat–Tits 树上相邻格的包含方向"
type: "易错点"
sources:
  - "PDF p.130，(9.121)–(9.125)"
  - "PDF pp.131–132，图9.1（树）；吸收自原料_R2 C05"
related: [C19, C20, C27, C28]
status: "已核；终稿对齐：(9.122)–(9.123)及紧邻文字已校正、R2 N05 可见；(9.124)/等价关系句原式保留仅标未决；V 复核回修讨论题"
---

# C21｜易错：Bruhat–Tits 树上相邻格的包含方向

## 一句话

对 $\Lambda_0=\mathbb Z_p e_1\oplus\mathbb Z_p e_2$，相邻格应夹在 $p\Lambda_0$ 与 $\Lambda_0$ 之间：$p\Lambda_0\subset\langle e_1,pe_2\rangle\subset\Lambda_0$；中间格对应 $\Lambda_0/p\Lambda_0\simeq\mathbb F_p^2$ 的一维子空间，共 $p+1$ 个，因此 $\mathrm{PGL}_2(\mathbb Q_p)$ 的 Bruhat–Tits 树是 $(p+1)$-正则的。

## 精确内容

- $p\Lambda_0$ 是“缩小 $p$ 倍”，所以 $p\Lambda_0\subsetneq\Lambda_0$。原文 p.130 (9.122) 却印 $\Lambda_0\subset\langle e_1,pe_2\rangle\subset p\Lambda_0$：$e_1\in\langle e_1,pe_2\rangle$ 而 $e_1\notin p\Lambda_0$，故不可能。R2 已看原图确认是原印反向。
- **严格**中间格（不含端点 $p\Lambda_0,\Lambda_0$）对应 $\Lambda_0/p\Lambda_0\simeq\mathbb F_p^2$ 的一维子空间（直线）的原像：$\mathbb F_pe_1,\mathbb F_pe_2,\ldots$ 给 $\langle e_1,pe_2\rangle,\langle pe_1,e_2\rangle,\ldots$。总数为 $|\mathbb P^1(\mathbb F_p)|=p+1$；p.130 随后问“夹在中间有多少”的答案正是 $p+1$。$p=2$ 时三条直线给三个中间格 $\langle e_1,2e_2\rangle$、$\langle 2e_1,e_2\rangle$、$\langle e_1+e_2,2e_1\rangle$（最后一个也 $=\langle e_1+e_2,2e_2\rangle$，对应直线 $\mathbb F_2(e_1+e_2)$），故为 $3$-正则树（图9.1，pp.131–132）。端点 $2\Lambda_0$ 与 $\Lambda_0$ 在缩放同伦下代表同一顶点，不是 $\Lambda_0$ 的三个邻居之一；$2^{-1}\Lambda_0$ 也代表同一顶点。
- 相邻关系正确写法（选好伸缩代表后）为 $p\Lambda\subset\Lambda'\subset\Lambda$，等价于 $\Lambda\subset\Lambda'\subset p^{-1}\Lambda$（注意保持嵌套方向）。**终稿已直接校正 (9.122)、(9.123) 及紧邻的夹层解释文字，并附 R2 N05 可见注记录原印反向及理由（R2 §7.1）。** 但 (9.124) 试图证“等价关系”的链按字面仍不成立；**终稿对 (9.124) 及“等价关系”句保留原式原文，仅在 N05 紧邻注标未决**，R2 未替作者定稿其原意。讨论时把已校正的 (9.122)/(9.123) 与未决的 (9.124) 分开。

## 为何重要

这是 $\mathrm{Gr}_{GL_2}=GL_2(K)/GL_2(\mathcal O)$ 的格模型：它不是群、是树上顶点；Hecke 算子的球平均对应树的径向平均。若方向反了，既得不到 $p+1$ 个邻居，也无法解释“$p=2$ 的 3-正则树”。同时提醒局部域的 Bruhat–Tits building 与第11章复仿射 Grassmann 形 $\mathrm{Gr}_G$ 是相关但不同的对象。

## 前置

$\mathbb Z_p$-格与同伦缩放、有限域射影直线；C19 的局部商。矩阵对角化 $p$ 的几何直观。

## 常见混淆

- **把 $p\Lambda_0$ 当放大格。** 它由 $pe_1,pe_2$ 张成，是更小的子格；$\Lambda_0/p\Lambda_0$ 是 $2$ 维而非 $p^2$ 维向量空间（基 $e_1,e_2$）。
- **把 Bruhat–Tits 树等同于 $\operatorname{Gr}_G$。** 树的顶点集是 $p$-进集合 $G(K)/G(\mathcal O)$；第11章的 $\mathrm{Gr}_G$ 是域上代数 ind-概形，二者有类似对称性但范畴不同（R2 S04）。
- **把原印 (9.124) 的链当作已修正公式。** R2 只判方向错误，作者原本想写的“等价关系”及 (9.124) 的精确形式未定；讨论时可指出应重写，但不要把猜测当原文。

## 讨论题

直接列出 $p=2$、$\Lambda_0=\mathbb Z_2^2$ 的三个相邻格：$\langle e_1,2e_2\rangle$、$\langle 2e_1,e_2\rangle$、$\langle e_1+e_2,2e_1\rangle$，并分别指出它们是 $\Lambda_0/2\Lambda_0\simeq\mathbb F_2^2$ 中哪条直线的原像。为什么 $2\Lambda_0$、$2^{-1}\Lambda_0$ 与 $\Lambda_0$ 同属一个顶点、不能计入三个邻居？为什么模 $p$ 后是直线而不是任意子空间？若换成 $\mathbb Q_p^n$，邻居数应是多少？

相关卡：C19、C20、C27、C28。
