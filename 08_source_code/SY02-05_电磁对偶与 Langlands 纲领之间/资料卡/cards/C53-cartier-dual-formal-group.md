---
id: C53
title: "Cartier 对偶：加法群的对偶是形式完备化，不是另一条离散直线"
type: "概念"
sources:
  - "PDF pp.38–39，(3.77)–(3.89)"
  - "吸收自原料_R1 C04；原文 (3.80) 下标疑误见 review_R1-11/N4"
related: [C05, C12, C17, C38, C52]
status: "已核；终稿对齐：(3.80)原式保留并 R1 N4 审慎校记“原文如此、疑笔误”；本卡采用代数/全纯同态读法"
---

# C53｜Cartier 对偶：加法群的对偶是形式完备化，不是另一条离散直线

## 一句话

对交换仿射代数群 $G$，Cartier 对偶是 $G^\vee=\operatorname{Hom}_{\mathbf{GrpAlg}}(G,\mathbb G_m)$（(3.77)）；有限 Abel 群概形时 $G^\vee=\operatorname{Spec}\mathcal O(G)^*$（(3.82)）。到加法群 $\mathbb G_a$ 时，特征标 $x\mapsto e^{xt}=\sum_{n\ge0}(xt)^n/n!$ 在特征 $0$ 下只有 $t$ 幂零才是有限和，因此 $\mathbb G_a^\vee=\widehat{\mathbb G}_a$ 是沿幂零增厚的**形式完备化**，不是另一个普通有限型群；$V^\vee=\widehat{V^*}$ 记住的是对偶李代数的形式邻域。

## 精确内容

- **定义与离散例**：$G^\vee=\operatorname{Hom}_{\mathbf{GrpAlg}}(G,\mathbb G_m)$（(3.77)）。$(\mathbb Z/n)^\vee\simeq\mu_n$（(3.78)–(3.79)）；$\mathbb Z^\vee\simeq\mathbb G_m$（因 $1\in\mathbb Z$ 的像任意决定）；格 $\Lambda$ 的对偶是 $\Lambda^\vee\otimes_{\mathbb Z}\mathbb G_m$（(3.81)）。有限 Abel 群概形由有限维交换 Hopf 代数 $\mathcal O(G)$ 的对偶给 $G^\vee=\operatorname{Spec}\mathcal O(G)^*$（(3.82)）。
- **形式群例（char k=0）**：$\mathbb G_a=\operatorname{Spec}k[x]$，Cartier 对偶是 $\widehat{\mathbb G}_a=\varinjlim_N\operatorname{Spec}k[t]/(t^N)$（(3.84)–(3.85)），函子式地 $R\mapsto R_{\mathrm{nil}}$（幂零元集）；对偶回去 $(\widehat{\mathbb G}_a)^\vee=\mathbb G_a$（(3.89)）。线性版本 $V^\vee=\widehat{V^*}$ 是 $V^*$ 作为加法群的形式完备化（(3.86)）。
- **为何幂零**：群特征标在坐标上须满足 $e^{x t}=\sum (xt)^n/n!$（(3.88)）在 $x$ 上乘性，但 $k[t]$ 中该无穷级数不是多项式；只有 $t$ 在某个 $k[t]/(t^N)$ 中幂零时才截断为有限和、定义出合法正则函数。故对偶对象沿 $t$ 的无穷小邻域生活，是 ind-形式概形而非普通 finite type scheme。
- **$G_m$ 的哪种特征标？** 代数群同态 $\mathbb G_m\to\mathbb G_m$ 为 $z\mapsto z^n$，给 $\mathbb Z$。原书 (3.80) 印作 $\operatorname{Hom}_{\mathbf{TopGrp}}(\mathbb G_m,\mathbb G_m)\simeq\mathbb Z$：若把 $\mathbb C^\times$ 取通常拓扑，连续同态还有 $z\mapsto|z|^s$、$z^n|z|^{it}$ 等，远大于 $\mathbb Z$；只有代数/全纯群同态才给 $\mathbb Z$。故此处 TopGrp 下标按字面不成立，高置信应为 $\mathbf{GrpAlg}$（或复全纯同态）；R1-11/N4 列为原文疑误。**终稿对齐：原式 (3.80) 保留不改，仅在例17后附 R1 N4 审慎可见注“原文如此、疑为笔误，应改 GrpAlg/全纯同态才得到 $\mathbb Z$”（review_R1 §7.1）。** 本卡采用校正读法并标明，不声称正文公式已改。
- 有限群/一般代数群的表示范畴：$\operatorname{Rep}(G)\simeq\mathcal O(G)\text{-comod}\simeq\mathcal O(G^\vee)\text{-mod}\simeq\operatorname{QC}(G^\vee)$（(3.90)–(3.92)）；形式群情形需形式完备化/导出语言，不能把 $\widehat{\mathbb G}_a$ 当普通仿射概形。

## 为何重要

它区分了 Fourier 谱的三种层级：有限离散（角色到 $\mathbb C^\times$）、代数环面（角色 $z^n$，Lie 代数为格）、形式群（加性群，坐标环截断/幂零参数）。后文第8章的 1-移位 Cartier 对偶、第13章的环面与非分歧局部系统都依赖正确取对偶（如 $X^*(T^\vee)=X_*(T)$，C34）；把可加群的对偶当作另一个可加群会把李代数/Lie 群混淆。它也预警：拓扑对偶与代数对偶不是同一个函子，系数/正则性改变答案。

## 前置

仿射代数群、Hopf 代数/余模、形式完备化与归纳极限；char k=0。C05 为有限离散情形，C17 为范畴化/移位版本。

## 常见混淆

- **把 $\mathbb G_a^\vee$ 当 $\mathbb G_a$。** 对偶是 $\widehat{\mathbb G}_a$，坐标环是幂零参数的逆极限/归纳极限形式群；没有非平凡代数特征标 $\mathbb G_a\to\mathbb G_m$（$k[x]$ 到 $k[t,t^{-1}]$ 的余乘法兼容罕见）。
- **以为 $e^{xt}$ 当作普通无限幂级数就行。** 在有限型坐标环中它不是多项式；只有 $t$ 幂零才会截断，这就是为什么特征需要形式完备化/幂零基。
- **把拓扑连续特征与代数特征混。** (3.80) 的 TopGrp 下标如字面会给所有 $|z|^s$ 等，不是 $\mathbb Z$；应使用代数同态下标或全纯同态。$\mathbb C^\times$ 的拓扑 Pontryagin 对偶是 $\mathbb R$ 方向的连续角色，不同于这里的代数 Cartier 对偶。
- **有限情形公式 $G^\vee=\operatorname{Spec}\mathcal O(G)^*$ 套到无限维。** $\mathcal O(\mathbb G_a)=k[x]$ 无限维，代数对偶 $k[x]^*$ 不是有限生成坐标环；需形式/赋范/导出修正。不要把 $V^*$ 代数对偶误当有限维；原书 $V^\vee=\widehat{V^*}$ 是加性群版本。

## 讨论题

为什么 $\mathbb G_a$ 没有非平凡代数乘法特征标到 $\mathbb G_m$，但加上幂零参数 $t$ 后有 $e^{xt}$？在 $V=k^n$ 时 $\widehat{V^*}$ 的函子点是什么，维数/加厚方向如何？为什么 $\mathbb G_m$ 的代数特征标群是 $\mathbb Z$，而拓扑连续特征标远大于 $\mathbb Z$？若 char $k=p>0$，$e^{xt}$ 的分母 $n!$ 失效，会出现什么新现象（Witt 向量/形式群，选做）？

相关卡：C05、C12、C17、C38、C52。
