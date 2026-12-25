---
id: C31
title: "TFT 的维数与迹：乘 S¹、映射环面，以及范畴化的迹"
type: "结果"
sources:
  - "PDF pp.207–208，(12.2)、(12.10)–(12.16)"
  - "PDF pp.211–214，(12.40)–(12.46)、(12.52)–(12.53)"
related: [C17, C18, C23, C32, C33, C42]
status: "已核；终稿对齐：TFT 维数/迹公式无悬置更正，R2 stage2 未改相关公式"
---

# C31｜TFT 的维数与迹：乘 $S^1$、映射环面，以及范畴化的迹

## 一句话

对保持对偶的对称幺半 TFT $Z$，有 $Z(M\times S^1)=\dim Z(M)$ 与 $Z(\operatorname{Tr}(f))=\operatorname{Tr}Z(f)$；在配边范畴中 $\dim(M)=M\times S^1$，$f:M\to M$ 的迹是其映射环面 $M\times I/((0,x)\sim(1,f(x)))$。这把“取维数/取迹”从数值操作提升为几何操作。

## 精确内容

- 一维 TFT：正点给 $V$、负点给 $V^*$，余求值 $\mathbb C\to V\otimes V^*$ 与求值 $V\otimes V^*\to\mathbb C$ 的复合（Zorro 闭合）给数 $Z(S^1)=\dim V$（(12.3)–(12.10)）。对一般 $n$ 维 TFT 和目标对称幺半范畴 $\mathcal C$，$Z(M\times S^1)\in\operatorname{End}(\mathbf 1_{\mathcal C})$ 被定义为 $\dim Z(M)$：$\mathbf1\to Z(M)\otimes Z(M)^*\to\mathbf1$（(12.13)–(12.16)）。
- 抽象对偶性：$V$ 对偶于 $V^*$ 若有 $\mathrm{coev}:\mathbf1\to V\otimes V^*$、$\mathrm{ev}:V^*\otimes V\to\mathbf1$ 满足 zig-zag $( \mathrm{ev}\otimes\mathrm{id})\circ(\mathrm{id}\otimes\mathrm{coev})=\mathrm{id}$（(12.17)–(12.19)，Mark of Zorro）；则 $\dim(V)=\mathrm{ev}\circ\mathrm{coev}\in\operatorname{End}(\mathbf1)$，且 $\operatorname{Tr}:\operatorname{End}V\to\mathbf1$ 由 $V\simeq V\otimes V^*$ 的求值给出（(12.20)–(12.21)）。
- 在配边范畴：任意定向 $M$ 对偶于反向定向 $\bar M$；其 dim 为 $M\times S^1$（(12.43)）；若 $f:M\to M$ 是自配边，则
  $$\operatorname{Tr}(f)=M\times I/\bigl((0,x)\sim(1,f(x))\bigr),\qquad (12.45)$$
  且对称幺半函子保对偶给出 $Z(\dim M)=\dim Z(M)$（(12.41)、(12.44)）与 $Z(\operatorname{Tr}f)=\operatorname{Tr}Z(f)$（(12.46)）。
- 几何/对应版本：对有限集 $X$（或合适空间），导出环路 $LX=X\times_{X\times X}X$ 是 $\dim(X)$（(12.52)–(12.53)）；自映射 $f$ 的迹是不动点 $X^f=\Delta\cap\Gamma_f$（(12.61)）。这是下面 Lefschetz/函数-层对应的几何源头。

## 为何重要

它使“范畴化/去范畴化”有了严格载体：把数提升为向量空间/范畴，对应把 $S^1$ 乘上去；把迹看作映射环面，对应几何中的不动点/自由圈。第13章的 $|\operatorname{Rep}(G^\vee)|=\dim\operatorname{Rep}(G^\vee)$（C33）、第16章线算子的 trace/因子化同调（C49）都继承此约定。

## 前置

对称幺半范畴、对偶对象、迹（C23 的有限维例子）；若只学计算，记“乘圆=维数，映射环面=迹”。

## 常见混淆

- **把 $\dim Z(M)$ 当普通线性维数。** 在目标范畴中它是 $\operatorname{End}(\mathbf1)$ 的元素；对 $\mathrm{Vect}$ 才化为数，对复形化 Euler 特征，对更富范畴可为时空/范畴对象。
- **忘掉对偶性与定向。** 配边中 $M$ 的对偶是反向定向；无定向/无框时需切向结构/Calabi–Yau，不能随意把它当自对偶对象。
- **把 $\operatorname{Tr}(f)$ 的映射环面与 $M\times S^1$ 混。** $f=\mathrm{id}$ 时才退回 $M\times S^1$；一般扭曲由 $f$ 决定，几何上对应不动点而非整个 $M$。

## 讨论题

取 $M=S^1$、$f$ 为旋转/反射，写出映射环面的拓扑（环面/Klein 瓶）并对照 $Z$ 的迹。若目标范畴是链复形，$\dim V$ 为何变成 Euler 特征而可能为负？在第12章的 $2g$ 维修正（C18）中，是否也能用“与 $S^1$ 乘积”解释复维数增加？

相关卡：C17、C18、C23、C32、C33、C42。
