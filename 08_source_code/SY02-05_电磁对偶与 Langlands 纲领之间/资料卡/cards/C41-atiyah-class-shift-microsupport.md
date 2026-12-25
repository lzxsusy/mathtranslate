---
id: C41
title: "Atiyah 类与微局部化：向量场的正确移位是 T_X[-1]"
type: "易错点"
sources:
  - "PDF p.260，(15.46)–(15.49)；p.261，(15.50)–(15.56)"
  - "吸收自原料_R3 C05；原印 (15.51)、(15.55)、(15.56) 移位号见 review_R3 A08/N15-1"
related: [C40, C43, C46, C48]
status: "已核；终稿对齐：(15.51)/(15.55)/(15.56)正文已改 [-1]、旧注重写、R3 N15-1 可见"
---

# C41｜Atiyah 类与微局部化：向量场的正确移位是 $T_X[-1]$

## 一句话

HKR 给 $\mathrm{HH}^\bullet(X)\simeq\operatorname{Sym}T_X[-1]$，故向量场生成元在次数 $+1$；对凝聚层 $\mathcal F$ 和向量场 $\xi$，Atiyah 类给扩张类 $\xi_{\mathcal F}\in\operatorname{Ext}^1(\mathcal F,\mathcal F)$，于是正确映射是 $T_X[-1]\to\operatorname{Ext}^\bullet(\mathcal F,\mathcal F)$，并延拓成 $\operatorname{Sym}T_X[-1]=\mathrm{HH}^\bullet(X)$ 对 $\operatorname{Ext}^\bullet(\mathcal F,\mathcal F)$ 的模作用。原书 (15.51)、(15.55)、(15.56) 的 $[1]$ 是移位号笔误。

## 精确内容

- 对光滑 $X$，$\mathrm{HH}^\bullet(X)=\operatorname{Sym}T_X[-1]\simeq\wedge^\bullet T_X$（(15.46)）；$T_X[-1]$ 的生成元在次数 $+1$，故其对称代数给 $\operatorname{Ext}^j$ 的正次数生成。
- 对 $\mathcal F\in D^b\mathrm{Coh}(X)$，沿向量场 $\xi$ 流的一阶变形/等变障碍由 Atiyah 扩张
  $$0\to\mathcal F\to\xi_{\mathcal F}\to\mathcal F\to0,\qquad \xi_{\mathcal F}\in\operatorname{Ext}^1(\mathcal F,\mathcal F)\qquad (15.52)\text{–}(15.53)$$
  给出；等价地 $\xi_{\mathcal F}$ 是沿 $\xi$ 的 $1$-jets。线性映射 $\xi\mapsto\xi_{\mathcal F}$ 是 $T_X[-1]\to\operatorname{Ext}^\bullet(\mathcal F,\mathcal F)$（把 $T_X$ 的次数 0 生成元移为 $+1$），取对称代数得
  $$\operatorname{Sym}T_X[-1]=\operatorname{HH}^\bullet(X)\longrightarrow\operatorname{Ext}^\bullet(\mathcal F,\mathcal F)\qquad\text{（校正后的 (15.55)–(15.56)）}.$$
  这就是 $\mathcal F$ 的微局部化/奇异支撑代数，类比亚于 Wigner 分布。
- **原书校正**：原印 (15.51) $\operatorname{Sym}T_X[1]\to\operatorname{Ext}(\mathcal F,\mathcal F)$、(15.55) $T_X[1]\to\operatorname{Ext}^1$、(15.56) $\operatorname{Sym}T_X[1]$，生成元在次数 $-1$，既不能映到正次数 $\operatorname{Ext}^{>0}$，也与同页 (15.46) 的 $[-1]$ 冲突；R3 A08 已决定按 $[-1]$ 校正。**终稿对齐：R3 已把 (15.51)、(15.55)、(15.56) 三式正文全部直接改为 $[-1]$（R3 最终 PDF p.254 目检），旧注已重写，并紧邻 (15.56) 附 N15-1 可见注说明原印 $[1]$ 与理由（review_R3_stage2 §2、§3.2）。** 注意符号 $T^*[1]$ 是移位余切丛（真空空间），而此处 $T_X[-1]$ 是切丛的复形移位，两者不是同一个对象。

## 为何重要

它把“为什么相干层在 $T^*X[1]$ 上有奇异支撑”从口号变成可算的代数作用：局部算子 $\mathrm{HH}^\bullet$ 通过 Atiyah 类作用在 $\operatorname{Ext}^\bullet(\mathcal F,\mathcal F)$ 上，后者的支撑给出 $\operatorname{SingSupp}(\mathcal F)$。没有正确的移位，就看不到正次数的扩张类，也无法解释节点处多出的偶方向对称多项式（C43）。

## 前置

C40 的 HKR 与移位约定；相干层、导出 $\operatorname{Ext}$ 与向量场作用；若只求直观，可记“向量场给一阶变形，故落在 Ext¹”。

## 常见混淆

- **把 Atiyah 类当普通向量丛 Chern 类。** 这里是层的（等变）一阶形变/扩张类 $\operatorname{Ext}^1(\mathcal F,\mathcal F)$，依赖 $\mathcal F$；对线丛退化为通常的联络/Chern 类类似物。
- **把 $\mathrm{HH}^\bullet$（上同调）与 $\mathrm{HH}_\bullet$（同调）的 HKR 混。** 同调版是 $\wedge^\bullet\Omega_X^\bullet$ 型微分形式；上同调版是 $\wedge^\bullet T_X$ 型多向量场。两者的移位与括号次数不同。
- **写 $T_X[1]$ 只当小排版。** 会翻转整个分次并破坏 Atiyah 映射；讨论时明确说明校正，不要照搬原印。

## 讨论题

对 $X$ 光滑曲线与 $\mathcal F=\mathcal O_X$，$\operatorname{Ext}^1(\mathcal O_X,\mathcal O_X)\simeq H^1(X,\mathcal O_X)$ 中 $\xi_{\mathcal O}$ 对应什么？对向量丛 $E$，Atiyah 类测什么？对节点 $X=\{xy=0\}$ 的 $\mathcal O_0$，偶 $\operatorname{Ext}$ 的 $k[t]$ 是由 $T_X[-1]$ 的哪个对称部分产生的（接 C43）？

相关卡：C40、C43、C46、C48。
