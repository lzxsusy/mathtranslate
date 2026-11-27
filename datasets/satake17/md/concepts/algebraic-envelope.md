# 代数包络

> `satake17/concept/algebraic-envelope` · 轨道 D · Tannakian 重构 · 状态 dev

> **先自测**：一个拓扑群的连续表示范畴，在什么意义下被一个代数群完全决定？

## 一句话

拓扑群 $\Gamma$ 的连续表示范畴是中性 Tannakian 范畴，故等价于某个代数群的表示范畴；这个代数群称 $\Gamma$ 的代数包络，是各表示像的 Zariski 闭包沿所有表示取极限的产物。

## 定义

设 $\Gamma$ 是拓扑群、$k$ 是域。连续表示范畴 $\Rep_k(\Gamma)$ 是中性 Tannakian 范畴，故（由 Tannaka 重构，定理 7.1）同构于某个代数群的 $k$-表示范畴；该代数群 $\Gamma^{\mathrm{alg}}$ 称 $\Gamma$ 的代数包络（原文亦作 algebraic hull，中文译「代数壳」）。它一般极大，只在 $\Gamma$ 是复约化 Lie 群的实形式等情形下才「好用」。

**记号**：$\Gamma^{\mathrm{alg}}$ 为代数包络；$\langle V\rangle_\otimes$ 为由 $V$ 生成的张量子范畴（$V^{\otimes r}\otimes(V^\vee)^{\otimes s}$ 的子商）；$\overline{\mathrm{im}\,\rho}$ 为 Zariski 闭包。

## 要点（为什么需要它）

1. 存在性来自例 9.3：$\Rep_k(\Gamma)$ 满足中性 Tannakian 的全部假设，故有代数群 $\Gamma^{\mathrm{alg}}$ 使 $\Rep_k(\Gamma)\simeq\Rep_k(\Gamma^{\mathrm{alg}})$；这是 Tannaka 重构最「无中生有」的应用。
2. 与 Zariski 闭包的关系（例 9.4）：对单个表示 $\rho:\Gamma\to GL(V)$，$\langle V\rangle_\otimes$ 上纤维函子的自同构群是 $\overline{\mathrm{im}\,\rho}$；代数包络是这些闭包沿所有表示取极限的结果。
3. 代价是尺寸：$\Gamma^{\mathrm{alg}}$ 通常大到无法操作（原文「usually large enough to be unwieldy」）；只有当 $\Gamma$ 是复约化 Lie 群的实形式时，它才回到熟悉的约化群。
4. 与几何 Satake 的关系：$\mathrm{Sat}_G\simeq\Rep(G^\vee)$ 可读作「$G(O)$-等变反常层范畴的代数包络是 $G^\vee$」，Tannaka 重构使这条类比成为定理。
5. 局部系统是最具体的例子（例 9.5）：$Loc_X\simeq\Rep(\pi_1(X,x))\simeq\Rep(\pi_1(X,x)^{\mathrm{alg}})$，且 $\pi_1^{\mathrm{Tan}}(\langle L\rangle_\otimes)$ 是单值表示的 Zariski 闭包。

## 核心公式

$$
\Rep_k(\Gamma)\ \text{中性 Tannakian}\ \Longrightarrow\ \Rep_k(\Gamma)\simeq\Rep_k(\Gamma^{\mathrm{alg}})\mathrm{Aut}^{\otimes}_{\langle V\rangle_\otimes}(\omega)\cong\overline{\mathrm{im}\,\rho},\qquad \rho:\Gamma\to GL(V)\mathrm{Loc}_X\simeq\Rep(\pi_1(X,x))\simeq\Rep\bigl(\pi_1(X,x)^{\mathrm{alg}}\bigr)
$$

$$
\mathrm{Aut}^{\otimes}_{\langle V\rangle_\otimes}(\omega)\cong\overline{\mathrm{im}\,\rho},\qquad \rho:\Gamma\to GL(V)
$$

$$
\mathrm{Loc}_X\simeq\Rep(\pi_1(X,x))\simeq\Rep\bigl(\pi_1(X,x)^{\mathrm{alg}}\bigr)
$$

## 定理与证明（或缺口）

### 代数包络的存在（例 9.3）

设 $\Gamma$ 是拓扑群、$k$ 是域，则连续表示范畴 $\Rep_k(\Gamma)$ 是中性 Tannakian 范畴，从而同构于某个代数群 $\Gamma^{\mathrm{alg}}$ 的 $k$-表示范畴。

> 证明状态：**cited**。原文以例子的形式给出，未证；它是定理 7.1 的直接应用（正合性来自 $\Vect_k$ 的半单性，忠实性由连续表示的定义给出）。

出处：`A p.26`

## 常见误解

- 代数包络不是 $\Gamma$ 的 Zariski 闭包：$\Gamma$ 未必是代数群，闭包只在「某个具体表示」的层面有定义；包络是沿所有表示取极限，一般比任何单个闭包都大。
- 包络依赖基域 $k$：$\Rep_k(\Gamma)$ 的等价只在 $k$ 上成立，换基域（如实数 vs 复数）会得到不同的 $\Gamma^{\mathrm{alg}}$；原文例 9.2 的 Hodge 结构就是 $k=\mathbb R$ 的实例。
- 原文例 9.3 印 $\Rep_k(G)$，而本段群记作 $\Gamma$，应为 $\Rep_k(\Gamma)$（译校报告已订正）；同页「netural Tannakian category」应为 neutral。
- 「algebraic hull」与「algebraic envelope」原文并用而指同一对象，中文「代数壳」与「代数包络」不必当作两个不同概念。

## 相关卡

[中性 Tannakian 范畴](../concepts/tannakian-category.md) · [约化 $\iff$ 表示范畴半单](../concepts/reductive-iff-semisimple.md)

## 出处（印刷页）

- A p.26（A p.26）
- A p.26（A p.26）
- A p.26（A p.26）

> 说明：据底本 p.26（§9 例 9.3–9.5）改写；术语照 `work/glossary.tsv`（algebraic envelope 代数包络）；例 9.3/9.4 的笔误按 `工程文件/reports/s09-s10-tannakian-convolution.md` ③-1/③-3 处理。
