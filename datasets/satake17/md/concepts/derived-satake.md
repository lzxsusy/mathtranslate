# 导出几何 Satake

> `satake17/concept/derived-satake` · 轨道 G · 物理、Hecke 算子与导出 Satake · 状态 dev

> **先自测**：为什么必须离开 $\mathrm{Sat}_G$ 的导出范畴、改用等变导出范畴，才能看见 $\mathfrak{g}^{\vee*}$ 这一侧？

## 一句话

Bezrukavnikov–Finkelberg 的等价 $D^b_{L^+G}(\mathrm{Gr}_G)\simeq\mathrm{QCoh}(\mathfrak{g}^{\vee*}[2]/G^\vee)$ 及其 $\hbar$ 形变；它把几何 Satake 沿库仑分支整体形变。

## 定义

定理 13.4（导出几何 Satake，Bezrukavnikov–Finkelberg）：设 $G$ 是约化群，则存在导出范畴的等价 $D^b_{L^+G}(\mathrm{Gr}_G)\simeq\mathrm{QCoh}(\mathfrak{g}^{\vee*}[2]/G^\vee)$。定理 13.6：再作用 $\mathbb{C}^\times$（旋转 $t$）后，$D^b_{L^+G\rtimes\mathbb{C}^\times}(\mathrm{Gr}_G)\simeq\mathrm{Mod}^{G^\vee}_{\mathcal{U}_\hbar(\mathfrak{g}^\vee)}$，其中 $\mathcal{U}_\hbar(\mathfrak{g})$ 由 $xy-yx=\hbar[x,y]$ 定义。

**记号**：$[2]$ 是度数移位；$\hbar$ 是形变参数（物理记 $\varepsilon$）；$\mathrm{Mod}^{G^\vee}_{\mathcal{U}_\hbar(\mathfrak{g}^\vee)}$ 即伴随商叠上的层范畴（Harish-Chandra 双模）。

## 要点（为什么需要它）

1. 为什么是「导出」：$D^b_{L^+G}(\mathrm{Gr}_G)$ 不是 $\mathrm{P}_{L^+G}(\mathrm{Gr}_G)$ 的导出范畴；它多出支在基点的一块 $D^b(\bullet/L^+G)\cong\mathrm{Mod}_{H^*(BG)}$，内容就在这一块。
2. $[2]$ 的来历：$\mathcal{B}_{G^\vee}$-模型在 $S^2$ 上的计算给出 $\mathrm{Loc}_{G^\vee}S^2=\bullet\times_{G^\vee}\bullet$，故 $\mathrm{QCoh}(\bullet\times_{\mathfrak{g}^\vee}\bullet)=\mathrm{QCoh}(\mathfrak{g}^*[2])$。
3. 形变图景：整个几何 Satake 对应沿库仑分支 $\mathfrak{h}/W$ 形变；$0$ 处的纤维是几何 Satake 定理本身，一般纤维是等变故事。
4. 定理 13.6 的右边是 $G^\vee$-等变的 $\mathcal{U}_\hbar(\mathfrak{g}^\vee)$-模范畴，也就是伴随商叠上的层范畴（Harish-Chandra 双模）；$\hbar$ 来自 $\mathbb{C}^\times$ 旋转 $t$。
5. 意义：仿射 Grassmann 簇上看得见的圈作用，在对偶侧只有导出层面才显现——这正是讲者进入导出代数几何的动机。

## 核心公式

$$
D^b_{L^+G}(\mathrm{Gr}_G)\ \simeq\ \mathrm{QCoh}\bigl(\mathfrak{g}^{\vee*}[2]/G^\vee\bigr)D^b_{L^+G\rtimes\mathbb{C}^\times}(\mathrm{Gr}_G)\ \simeq\ \mathrm{Mod}^{G^\vee}_{\mathcal{U}_\hbar(\mathfrak{g}^\vee)}\mathrm{QCoh}(\bullet\times_{\mathfrak{g}^\vee}\bullet)=\mathrm{QCoh}(\mathfrak{g}^*[2])
$$

$$
D^b_{L^+G\rtimes\mathbb{C}^\times}(\mathrm{Gr}_G)\ \simeq\ \mathrm{Mod}^{G^\vee}_{\mathcal{U}_\hbar(\mathfrak{g}^\vee)}
$$

$$
\mathrm{QCoh}(\bullet\times_{\mathfrak{g}^\vee}\bullet)=\mathrm{QCoh}(\mathfrak{g}^*[2])
$$

## 定理与证明（或缺口）

### 导出几何 Satake（定理 13.4）

设 $G$ 是约化群，则 $D^b_{L^+G}(\mathrm{Gr}_G)\simeq\mathrm{QCoh}(\mathfrak{g}^{\vee*}[2]/G^\vee)$。

> 证明状态：**cited**。证明在 Bezrukavnikov–Finkelberg, arXiv:0801.2378；本讲只陈述定理与物理来源。

出处：`A p.37`

### 带 $\hbar$ 形变的导出 Satake（定理 13.6）

$D^b_{L^+G\rtimes\mathbb{C}^\times}(\mathrm{Gr}_G)\simeq\mathrm{Mod}^{G^\vee}_{\mathcal{U}_\hbar(\mathfrak{g}^\vee)}$。

> 证明状态：**cited**。同上（Bezrukavnikov–Finkelberg）；原文只在 p.38 陈述，未给证明。

出处：`A p.38`

## 常见误解

- $D^b_{L^+G}(\mathrm{Gr}_G)$ 不是 $\mathrm{Sat}_G$ 的导出范畴（底本明说）：等变导出范畴的 t-结构心不是 $\mathrm{Sat}_G$，两者不能互换。
- $[2]$ 移位不是笔误：来自 $S^2$ 的纤维积与 $\mathbb{C}^\times$ 的权重约定；底本提醒物理学家不在意移位、数学家很在意。
- 定理 13.6 右边是 $G^\vee$-等变的 $\mathcal{U}_\hbar(\mathfrak{g}^\vee)$-模，不是整个 $\mathrm{QCoh}$；丢掉等变性就退回错误的陈述。
- 底本 p.37 把 $\mathbb{C}[\mathfrak{g}^{\vee*}]^G\cong\mathbb{C}[\mathfrak{h}^{\vee*}/W]$ 的 $G^\vee$ 印成 $G$（$G$-不变量作用在 $\mathfrak{g}$ 上）；引用时按 $G^\vee$ 理解，属原文笔误。

## 相关卡

[等变上同调与库仑分支](../concepts/equivariant-cohomology.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md) · [几何 Satake 定理](../concepts/geometric-satake.md) · [Hecke 对应与几何 Langlands](../concepts/hecke-correspondence.md)

## 出处（印刷页）

- A p.37–38（A p.37）

> 说明：定理 13.4、13.6 与 $[2]$ 的来源据底本 pp.37–38 改写；「为什么不是 $\mathrm{Sat}_G$ 的导出范畴」按原文 D^b_{L^+G}(Gr_G) 不是 P_{L^+G}(Gr_G) 的导出范畴一句展开（B 级）。
