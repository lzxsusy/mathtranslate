---
id: C44
title: "导出 B 侧的线算子真空：𝔤ᵛ*[2]/Gᵛ 是 3-移位辛，不是 2-移位辛"
type: "结果"
sources:
  - "PDF pp.265–267，(16.3)–(16.18)"
  - "PDF p.271，(16.49)–(16.50)"
  - "吸收自原料_R3 C02；旧注指标误读见 review_R3 A17"
related: [C26, C27, C40, C45, C46, C47]
status: "已核；终稿对齐：Theorem16/3-移位正确，旧注 2-移位误读已重写、R3 N16-1 可见"
---

# C44｜导出 B 侧的线算子真空：$\mathfrak g^{\vee*}[2]/G^\vee$ 是 3-移位辛，不是 2-移位辛

## 一句话

非导出时四维几何 Langlands 的 B 侧线算子范畴是 $\operatorname{Rep}(G^\vee)$、单位线算子的自同态只有 $k$，看不到非平凡局部算子；导出版本中真空模空间变成
$$\mathcal M^1_{B_{G^\vee}}\simeq\mathfrak g^{\vee*}[2]/G^\vee\simeq T^*[3](\mathrm{pt}/G^\vee),$$
它是 3-移位辛叠（函数为 $\mathbb P_4$-代数，在线算子意义下 $E_4$），其中 $[2]$ 只是 $\mathfrak g^{\vee*}$ 的向量空间上同调移位，不是辛移位量。

## 精确内容

- 四维 TFT 对链环：局部算子 $\mathcal Z(S^3)$ 是 $E_4$-代数，线算子 $\mathcal Z(S^2)$ 是 $E_3$-（范畴）代数，且 $\mathcal Z(S^3)=\operatorname{End}(\mathbf 1_{\mathcal Z(S^2)})$（(16.5)–(16.7)）。非导出几何 Satake 给 $\mathcal Z(S^2)=\operatorname{Rep}(G^\vee)=\operatorname{QC}(\mathrm{pt}/G^\vee)$（(16.1)–(16.2)），故 $\mathcal M^1=\mathrm{pt}/G^\vee$、$\operatorname{End}_{\operatorname{Rep}(G^\vee)}(\mathrm{triv})=k$（(16.3)–(16.4)）。
- **Theorem 16（p.267）**：导出版本 $\mathcal M^1_{B_{G^\vee}}=\mathfrak g^{\vee*}[2]/G^\vee$（(16.15)/(16.50)）。结构层作为 $G^\vee$-表示为
  $$\mathcal O_{\mathcal M^1_B}=\operatorname{Sym}\mathfrak g^\vee[-2]\qquad (16.15)$$
  （去掉次数移位就是余伴随表示；带 Kostant–Kirillov Poisson 几何的导出/分次版本）。
- 切空间 $T(\mathrm{pt}/G^\vee)=\mathfrak g^\vee[1]$（(16.17)），故余切 $T^*(\mathrm{pt}/G^\vee)=\mathfrak g^\vee[-1]$（(16.18)），再取 $3$-移位余切 $T^*[3](\mathrm{pt}/G^\vee)$ 给 $\mathfrak g^{\vee*}[2]$（(16.16)）。作者明说 “This is 3-shifted symplectic, i.e. a $\mathbb P_4/\mathbb E_4$ stack.”
- 来源（pp.267–271）：$\operatorname{Loc}_{G^\vee}(S^2)=\Omega G^\vee/G^\vee$ 由粘两个圆盘沿 $S^1$ 得；将 $G^\vee$ 换到 Lie 代数邻域，导出自交给 Koszul 外代数 $\wedge^\bullet\mathfrak g^\vee{}^*$，其对偶/自同态产生对称代数 $S=\operatorname{Sym}(\mathfrak g^\vee[-2])$，即 (16.15)/(16.49)–(16.50)（Koszul 对偶细节见 C45）。

## 为何重要

这是“为什么导出几何 Langlands 不能只停在 $\operatorname{QC}(\mathrm{Loc})$”的局部代数核心：非导出版本把局部算子都变成平凡，丢失了特征多项式/Coulomb 分支/幂零奇异支撑；导出版本把 $G^\vee$ 的余伴随几何带回来（C46）。同时它是第17章线算子/相对谱（C47）与 $L$-可观测层的共同真空底空间。最易踩的坑是把上同调 $[2]$ 读成“2-移位辛”；正确辛移位是 3，故 $\mathbb P_4/E_4$。

## 前置

C27、C39、C40；对偶群余伴随表示与 $T^*[3]$ 的移位辛定义可先接受；C45 给代数推导。不要先依赖未证的全局几何 Langlands。

## 常见混淆

- **把 $[2]$ 当作辛移位。** 正确是 $T^*[3]$ 的 $3$-移位；$[2]$ 只在 $\mathfrak g^{\vee*}$ 的 cohomological grading。若称“2-移位辛”，会与原文 p.267 的 $\mathbb P_4/E_4$ 自相矛盾（R3 A17）。
- **把导出的 $\mathcal M^1$ 与 Coulomb 分支 $\mathcal M^0=\mathfrak h^{\vee*}[2]/W$ 混。** 前者是余伴随/线算子真空，后者是 Cartan 商/局部算子真空与特征多项式映射的靶（C46）。
- **把 $\operatorname{Sym}\mathfrak g^\vee[-2]$ 当普通多项式环在次数 0。** 它是分次/导出对象；负移位使对称生成元落在次数 $+2$，因此出现非平凡高阶局部算子，不再只是常数/平凡自同态。
- **把 Theorem 16 当全局 Langlands 定理。** 它只识别 B 侧真空/线算子局部结构，依赖几何 Satake 与 Koszul 计算。

## 讨论题

为何 $\operatorname{End}_{\operatorname{Rep}(G^\vee)}(\mathrm{triv})=k$ 在非导出情形堵住了局部算子，而导出对称代数会给出非平凡元素？用 $T(\mathrm{pt}/G^\vee)=\mathfrak g^\vee[1]$ 直接算 $T^*[3]$ 的度数与 (16.16) 核对。若 $G=T$ 阿贝尔，$\mathcal M^1$ 退化为什么，是否仍有非平凡局部算子？

相关卡：C26、C27、C40、C45、C46、C47。
