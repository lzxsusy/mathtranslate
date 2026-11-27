# Wilson 线与算子

> `satake17/concept/wilson-line` · 轨道 G · 物理、Hecke 算子与导出 Satake · 状态 dev

> **先自测**：同一条 Wilson 线为什么同时给出 QCoh 侧「容易的」算子与 D-模侧「难的」算子？

## 一句话

$\mathrm{Loc}_{G^\vee}C$ 上由「沿 $x$ 取纤维」把 $V\in\mathrm{Rep}\,G^\vee$ 拉回所得的向量丛；它给出 QCoh 侧「容易」的 $-\otimes W$ 算子，与几何 Satake 给出的 Hecke 算子相对。

## 定义

对 $x\in C$ 与 $V\in\mathrm{Rep}\,G^\vee$，Wilson 线是 $\mathrm{Loc}_{G^\vee}C$ 上的向量丛 $W$，其在 $E\in\mathrm{Loc}_{G^\vee}C$ 上的纤维为 $W_E:=E_x\times_{G^\vee}V$（每根纤维同构于 $V$，但非同构地）。等价地，取 $x$ 处纤维的函子 $\mathrm{Loc}_{G^\vee}C\to\bullet/G^\vee$ 把 $V\in\mathrm{Rep}\,G^\vee=\mathrm{Vect}(\bullet/G^\vee)$ 拉回即得 $W$。

**记号**：$W$（依赖 $x,V$）；Wilson 圈 $W_{V,x}(E)=\operatorname{tr}(\mathrm{Hol}(E_V))$ 是 $\mathrm{Loc}_{G^\vee}(C\times S^1)$ 上的函数。

## 要点（为什么需要它）

1. 两套算子：$(x,V)$ 给出「容易的」$-\otimes W$（$\mathrm{QCoh}(\mathrm{Loc}_{G^\vee}C)$ 上）与「难的」Hecke 算子（$D\text{-}\mathrm{Mod}(\mathrm{Bun}_G C)$ 上，靠几何 Satake）；几何 Langlands 要求两边在保这些算子的意义下等价。
2. 构造只用了取值函子：$\mathrm{Loc}_{G^\vee}C\to\bullet/G^\vee$，$E\mapsto E_x$；$V$ 是 $\bullet/G^\vee$ 上的向量丛，拉回就是 $W$。
3. 名字来源：Wilson 圈是沿 $\{x\}\times S^1$ 取 holonomy 的迹，比几何 Langlands 低一维、高一范畴层（层代替函数）。
4. 物理：Wilson 线是四维 $\mathcal{N}=4$ 超对称 Yang–Mills 的线算子，属 A-模型侧；’t Hooft 算子属 B-模型侧，S-对偶交换两者。
5. 局部算子对照：$\mathrm{Gr}_G$ 基点处 $D^b_{L^+G}(\bullet)\cong\mathrm{Mod}_{H^*(BG)}$，其上的模可读作平凡线算子的局部算子——这是 §13 导出 Satake 的入口。

## 核心公式

$$
W_E=E_x\times_{G^\vee}V,\qquad W\ \text{是}\ \mathrm{Loc}_{G^\vee}C\ \text{上的向量丛}\mathrm{Loc}_{G^\vee}C\longrightarrow\bullet/G^\vee,\qquad E\mapsto E_xW_{V,x}(E)=\operatorname{tr}\bigl(\mathrm{Hol}(E_V)\bigr)\quad\text{on}\ \{x\}\times S^1
$$

$$
\mathrm{Loc}_{G^\vee}C\longrightarrow\bullet/G^\vee,\qquad E\mapsto E_x
$$

$$
W_{V,x}(E)=\operatorname{tr}\bigl(\mathrm{Hol}(E_V)\bigr)\quad\text{on}\ \{x\}\times S^1
$$

## 常见误解

- Wilson 线是向量丛（算子），Wilson 圈是函数（holonomy 的迹）；底本两词并用，不能当同义词。
- $E_x\times_{G^\vee}V$ 里的 $E_x$ 是对偶侧 $G^\vee$-torsor 在 $x$ 处的纤维，不是 $G$-丛；整段都在 $G^\vee$ 侧。
- $-\otimes W$ 与 Hecke 算子是两边的算子，几何 Satake 只保证后者存在；不要以为定理已把它们等同——那正是几何 Langlands 的内容。

## 相关卡

[Hecke 对应与几何 Langlands](../concepts/hecke-correspondence.md) · [几何 Satake 定理](../concepts/geometric-satake.md) · [导出几何 Satake](../concepts/derived-satake.md) · [等变上同调与库仑分支](../concepts/equivariant-cohomology.md)

## 出处（印刷页）

- A p.35（A p.35）

> 说明：据底本 p.35 Wilson 线一段（含 Wilson 圈一句）改写；「两个算子」的对照与「拉回构造」的展开为本卡整理（B 级），物理对应只按原文点到 A/B-模型与 S-对偶，未另行引用文献。
