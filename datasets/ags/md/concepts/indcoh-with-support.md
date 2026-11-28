---
id: ags/concept/indcoh-with-support
type: concept
track: C
---

# 带支撑的归纳凝聚层 $\mathrm{IndCoh}_Y(Z)$

> 取 $\mathrm{IndCoh}(Z)$ 中奇异支撑落在给定锥形闭子集 $Y$ 内的对象，得到满子范畴 $\mathrm{IndCoh}_Y(Z)$，它是奇异支撑理论的基本对象。

**问题**：如何把「奇异支撑含于 $Y$」这一条件变成一个范畴，并让它具有函子性？

## 定义

设 $Z$ 拟光滑，$Y\subset\mathrm{Sing}(Z)$ 是锥形 Zariski 闭子集。令
$$\mathrm{IndCoh}_Y(Z)\subset\mathrm{IndCoh}(Z)$$
为由奇异支撑含于 $Y$ 的对象张成的满子范畴（定义 4.1.5）。

*记号*：$Y$ 必须是锥形（$\mathbb{G}_m$-不变的）Zariski 闭子集，否则对 $\mathcal{O}_{\mathrm{Sing}(Z)}$ 的分次结构不封闭。

## 要点

- $\mathrm{IndCoh}_Y(Z)$ 是满子范畴，包含函子 $\mathrm{IndCoh}_Y(Z)\hookrightarrow\mathrm{IndCoh}(Z)$；它不是商，也不先验地有左伴随。
- 两端退化：$\mathrm{IndCoh}_{\mathrm{Sing}(Z)}(Z)=\mathrm{IndCoh}(Z)$，而 $\mathrm{IndCoh}_{\{0\}}(Z)=\mathrm{QCoh}(Z)$（定理 4.2.6，亦即 1.3.9(a)）。
- $Y\mapsto\mathrm{IndCoh}_Y(Z)$ 是 Zariski 局部的（推论 4.5.7），因此可对非仿射 DG 概形定义，并进一步在叠上定义。
- 函子性由定理 1.3.11 给出：若 $Y_2\times_{Z_2}Z_1\subset\mathrm{Sing}(f)^{-1}(Y_1)$，则 $f^{!}$ 把 $\mathrm{IndCoh}_{Y_2}(Z_2)$ 映入 $\mathrm{IndCoh}_{Y_1}(Z_1)$。

## 关键公式

- $\mathrm{IndCoh}_Y(Z)\subset\mathrm{IndCoh}(Z)$
- $\mathrm{IndCoh}_{\{0\}}(Z)=\mathrm{QCoh}(Z)$
- $f^{!}:\mathrm{IndCoh}_{Y_2}(Z_2)\to\mathrm{IndCoh}_{Y_1}(Z_1)$

## 定理与证明

### 定理 4.2.6（拟凝聚层的刻画）（引用）

对 $\mathcal{F}\in\mathrm{IndCoh}(Z)$，$\mathcal{F}\in\mathrm{QCoh}(Z)$ 当且仅当 $\mathrm{SingSupp}(\mathcal{F})=\{0\}$。


> 缺口：原文在 §4.2 证明，依赖 §3.5 的抽象支撑理论与 $\mathrm{Sym}(T(Z)[-1])$ 的作用；此处只引结论。

*出处*：arXiv:1201.6343v4, Theorem 4.2.6（p.35）


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），4.1，p.34，`源码/sections/s04-indcoherent.tex:L54-L60`
  > Let Y be a conical Zariski-closed subset of Sing(Z). We let IndCoh_Y(Z) ⊂ IndCoh(Z) denote the full subcategory spanned by objects whose singular supports are contained in Y.

## 制作说明

定义取自 p.34 定义 4.1.5；函子性与局部性引自 §1.3.10、推论 4.5.7，指向的证明分别在 §7.1 与 §4.5。

## 关联

- `ags/concept/singular-support`
