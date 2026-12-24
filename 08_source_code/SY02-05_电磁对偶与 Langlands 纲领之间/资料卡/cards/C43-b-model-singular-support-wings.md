---
id: C43
title: "B 模型的移位余切真空与奇异层的“翅膀”：奇异支撑"
type: "论证桥"
sources:
  - "PDF pp.260–263，(15.42)–(15.66)"
  - "R3 C05 对 Atiyah 移位的校订（C41）"
related: [C41, C44, C46, C48, C49]
status: "已核；HKR/奇异支撑例子与 lci 陈述"
---

# C43｜B 模型的移位余切真空与奇异层的“翅膀”：奇异支撑

## 一句话

二维 B 模型 $B_X$ 给点相干层范畴 $D^b\mathrm{Coh}(X)$，局部算子为 $\mathrm{HH}^\bullet(X)=\operatorname{Sym}T_X[-1]$，其真空谱为 $T^*X[1]$；光滑时它只是 $X$ 的无穷小增厚，奇异时（如 $X=\{xy=0\}$）会在奇点上长出偶方向的“翅膀”，有非平凡自同态 $k[t]=|\operatorname{Ext}^*(\mathcal O_0,\mathcal O_0)|$，由奇异支撑 $\operatorname{SingSupp}(\mathcal F)\subset T^*X[1]$ 记录。

## 精确内容

- $B_X(\mathrm{pt})=D^b\mathrm{Coh}(X)$（(15.42)），局部算子 $Z(S^1)=\mathrm{HH}^\bullet(R)=\operatorname{End}(\mathrm{id})$（(15.44)/(15.50)）；经典真空 $\operatorname{Spec}\mathrm{HH}^\bullet(X)\sim T^*X[1]$（(15.46)–(15.49) 前后）。Atiyah 类给 $\mathrm{HH}^\bullet(X)\to\operatorname{Ext}^\bullet(\mathcal F,\mathcal F)$ 的模作用（C41），这是微局部化。
- 对 $G_m$ 函数局部算子，光滑时 $T^*X[1]$ 集合上同 $X$，只是幂零增厚；对奇异的 lci $X=\{xy=0\}$，每层无穷小邻域给额外偶方向。具体：
  $$\operatorname{Ext}^{\mathrm{even}}(\mathcal O_0,\mathcal O_0)\simeq k[t],\quad |t|=2,\qquad k[t]=\mathcal O(\mathbb A^1);\qquad \operatorname{SingSupp}(\mathcal O_0)=\mathbb A^1.\qquad (15.60)\text{–}(15.62)$$
  一般相干层给锥形子集 $\operatorname{SingSupp}(\mathcal F)\subset T^*X[1]$（(15.63)）；$\mathcal F$ 是完美复形（如向量丛）当且仅当 $\operatorname{SingSupp}(\mathcal F)=X$ 为零截面（(15.64)）。
- 对曲线 $C$ 与 $G^\vee$，$\operatorname{Loc}_{G^\vee}(C)=\{\pi_1(C)\to G^\vee\}/G^\vee$ 是映射空间纤维 $\{(\pi_1\to G^\vee)\to G^\vee^{\,2g}\xrightarrow{\prod[,]}G^\vee\}$ 再模共轭，是 lci（(15.65)–(15.66)），故其相干层有奇异支撑理论可用。作者将 B 侧四维理论的曲面输出等同于 $B_{\operatorname{Loc}_{G^\vee}(C)}$ 的 B 模型（p.263）。

## 为何重要

它把“为什么 $T^*[1]\operatorname{Loc}_{G^\vee}$ 的奇异支撑/幂零锥在几何 Langlands 中自然出现”落到最小可算例子（节点 $\{xy=0\}$）。第16章进一步：非导出 B 侧线算子是 $\operatorname{Rep}(G^\vee)\simeq\operatorname{QC}(\mathrm{pt}/G^\vee)$，导出版本把真空变成余伴随叠 $\mathfrak g^{\vee*}[2]/G^\vee$，局部算子（特征多项式/Coulomb）正是探测这个奇异支撑的（C44–C46）。若没有“奇点→偶方向翅膀”，就会误以为谱侧只要取约化/集合点。

## 前置

C41；HKR 与导出 $\operatorname{Ext}/\mathrm{HH}$；局部完全交（lci）的直观定义；对节点 $k[x,y]/(xy)$ 的极小自由分解可手算 $\operatorname{Ext}$。

## 常见混淆

- **把 $T^*X[1]$ 与普通余切丛 $T^*X$ 混。** 上标 $[1]$ 是导出/上同调移位；光滑时它只是 $X$ 的幂零增厚（集合上仍是 $X$），不是复辛相空间 $T^*X$ 作为普通簇。奇异性下“偶方向”是导出结构的现象。
- **把 $\operatorname{SingSupp}(\mathcal O_0)=\mathbb A^1$ 当支撑在底空间 $X$ 上的普通支集。** 它位于移位余切丛 $T^*X[1]$ 上；点层 $\mathcal O_0$ 在普通空间支撑是点，在微局部世界却长出整个 $\mathbb A^1$ 方向。
- **把任意 $X$ 的 $\mathrm{HH}^\bullet$ 都当光滑多向量场。** HKR 的 $\operatorname{Sym}T[-1]$ 光滑形式直接；lci 奇异需导出修正，正是额外对称因子（“翅膀”）出现处。原书 p.262 说 $\operatorname{Ext}^{\mathrm{even}}$，旧译/旧注曾写 automorphisms 其实是 endomorphisms（R3 P05）。

## 讨论题

手算 $X=\{xy=0\}\subset\mathbb A^2$、$\mathcal F=\mathcal O_0$ 的导出 $\operatorname{Ext}$，验证偶部分为 $k[t]$（$|t|=2$）。为什么向量丛的奇异支撑只有零截面，而点层有额外方向？对 $\operatorname{Loc}_{G^\vee}(C)$ 的 lci 表示，奇点对应哪些可约/带自同构的局部系统？若 $X$ 光滑，$\operatorname{SingSupp}(\mathcal F)$ 还能区分非完美复形吗？

相关卡：C41、C44、C46、C48、C49。
