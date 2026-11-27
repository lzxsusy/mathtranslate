# 融合积

> `satake17/concept/fusion-product` · 轨道 E · 卷积与对称幺半 · 状态 dev

> **先自测**：为什么融合积的交换性能够反过来证明 §10 的卷积 $\star$ 是对称幺半的？

## 一句话

把 $X^I$ 上「坐标两两不同」处的外积沿对角线中间延拓、再拉回并移位 $[-k+1]$ 得到的 $I$ 重积；定理 11.6 给结合与交换约束，故 $\mathrm{Sat}_X$ 对称幺半。

## 定义

对 $\mathcal{A}_{X,i}\in\mathrm{Sat}_X$（$i\in I$，$k=|I|$），$I$ 重融合积定义为 $\star_{i\in I}\mathcal{A}_{X,i}:=i_I^*[-k+1]\,(j_I)_{!*}\bigl((\boxtimes_{i\in I}\mathcal{A}_{X,i})|_{U^I}\bigr)$，其中 $U^I\subset X^I$ 是坐标两两不同的开集，$j_I\colon(\mathcal{G}r_{X^I})|_{U^I}\hookrightarrow\mathcal{G}r_{X^I}$ 为开浸入、$i_I$ 为对角线的闭浸入。

**记号**：$\star_{i\in I}$ 记 $I$ 重融合积，$k=|I|$；$\otimes$ 记由外卷积取对角线得到的内卷积。

## 要点（为什么需要它）

1. 三步：先在 $U^I$ 上取外积 $\boxtimes_i\mathcal{A}_{X,i}$（此时各点分离、不会碰撞），再中间延拓 $(j_I)_{!*}$，最后沿对角线 $i_I^*$ 拉回并移位 $[-k+1]$。
2. 移位是 $[-k+1]$：$k$ 个点在对角线 $X\hookrightarrow X^I$ 中的余维是 $k-1$，故中间延拓后要按余维平移，才能在对角线上仍得反常层。
3. 合法性靠命题 11.4：外积相对 $\mathcal{G}r_{X^I}\to X^I$ 是 ULA，且限制到 $U^I$ 上反常，于是中间延拓后整体反常。
4. 定理 11.6（结合+交换）给出 $\star_{i\in I}\simeq\star_{j\in J}(\star_{i\in I_j})$，$I_j=\Phi^{-1}(j)$；这就是 $\mathrm{Sat}_X$ 的对称幺半结构。
5. 与 $\star$ 的关系：取 $X$ 上一点处的纤维（等价于让诸点相撞），融合积退化为 §10 的卷积，于是交换性从分解版本传回 $\mathrm{Sat}_G$——这正是 §11 的目的。
6. 内卷积 $\otimes$ 由外卷积取对角线得到；$\mathcal{A}\mapsto\mathcal{A}_X=\overline{\mathbb{Q}}_l\,\widetilde{\boxtimes}\,\mathcal{A}[1]$ 是尊重幺半结构的函子 $\mathrm{Sat}_G\to\mathrm{Sat}_X$。

## 核心公式

$$
\star_{i\in I}\mathcal{A}_{X,i}=i_I^*[-k+1]\,(j_I)_{!*}\bigl((\boxtimes_{i\in I}\mathcal{A}_{X,i})|_{U^I}\bigr),\qquad k=|I|\star_{i\in I}\mathcal{A}_{X,i}\simeq\star_{j\in J}\Bigl(\star_{i\in I_j}\mathcal{A}_{X,i}\Bigr)(\mathcal{A}_1\star\cdots\star\mathcal{A}_n)_X\simeq(\mathcal{A}_1)_X\otimes\cdots\otimes(\mathcal{A}_n)_X
$$

$$
\star_{i\in I}\mathcal{A}_{X,i}\simeq\star_{j\in J}\Bigl(\star_{i\in I_j}\mathcal{A}_{X,i}\Bigr)
$$

$$
(\mathcal{A}_1\star\cdots\star\mathcal{A}_n)_X\simeq(\mathcal{A}_1)_X\otimes\cdots\otimes(\mathcal{A}_n)_X
$$

## 定理与证明（或缺口）

### 融合积的结合与交换约束（定理 11.6）

融合积带有结合约束与交换约束，故有典范同构 $\star_{i\in I}\mathcal{A}_{X,i}\simeq\star_{j\in J}(\star_{i\in I_j}\mathcal{A}_{X,i})$；即 $\mathrm{Sat}_X$ 对称幺半。

> 证明状态：**cited**。原文只陈述、未给证明；来源是 Richarz 讲义 §2.3（§11 末：Now we compare the two products I guess? We now consider §2.3 of Richarz）。

出处：`A p.32`

## 常见误解

- 移位是 $[-k+1]$ 不是 $[-k]$：$k=|I|$ 个点在对角线中的余维为 $k-1$；写成 $[-k]$ 会让单位情形（$k=1$）多移一位。
- $i_I^*$ 与 $(j_I)_{!*}$ 的次序不能颠倒：先中间延拓、再沿对角线拉回；反过来先拉回再延拓会丢掉沿对角线的信息。
- 底本 p.31 注 for an arbitrary surjections 是笔误（应为单数），引原文照录，译作「对任意满射」。
- 外卷积与内卷积都容易记成 $\star$：本节外卷积是 $\star_{i\in I}$（多因子），内卷积 $\otimes$ 才是 $\mathrm{Sat}_X$ 上的二元运算。

## 相关卡

[分解空间](../concepts/factorization-space.md) · [泛局部无环（ULA）层](../concepts/ula.md) · [反常层的卷积 $\star$](../concepts/convolution.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md)

## 出处（印刷页）

- A p.31–32（A p.32）

> 说明：据底本 §11 定义 11.5、定理 11.6 与命题 11.4 改写；「为什么退化为 $\star$」的说明（§11 末取 $j=2$、在点处工作）来自底本 p.30 末句，为本卡组织成一条机制（B 级）。
