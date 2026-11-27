# Springer 消解与 Steinberg 簇

> `satake17/concept/springer-resolution` · 轨道 C · 反常层、导出范畴与分解定理 · 状态 dev

> **先自测**：为什么 Springer 消解的直像能同时「消解奇点」并把 Weyl 群的不可约表示编码进纤维的上同调？

## 一句话

把余切丛 $T^*G/B$ 投影到幂零锥 $\mathcal N$ 的紧合消解；其直像（Springer 层）按 $W$ 的不可约表示分解，$\mathrm{End}\cong\mathbb Q[W]$，把 Weyl 群的表示实现为消解纤维的上同调。

## 定义

设 $G$ 是约化群、$B$ 是 Borel 子群、$\mathcal N\subset\mathfrak g^*$ 是幂零锥。$T^*G/B$ 可等同于 $\{(B',x)\mid B'\ \text{Borel},\ x\in\mathcal N\}$，投影 $\pi:T^*G/B\to\mathcal N$（忘掉 $B'$）称 Springer 消解；在辛几何里它就是矩映射。其直像 $\mathcal S:=\pi_*\mathbb Q[\dim T^*G/B]$ 称 Springer 层，$St:=T^*G/B\times_{\mathcal N}T^*G/B$ 称 Steinberg 簇。

**记号**：$W$ 为 Weyl 群；$\mathrm{Irr}W$ 为不可约表示集；$V_\rho$ 为 $\rho$ 的表示空间；$S_\rho$ 为对应的层；$SL_n$ 情形轨道按分拆 $P\vdash n$ 记作 $\mathcal O_P$。

## 要点（为什么需要它）

1. 消解的意义：$T^*G/B$ 光滑、$\pi$ 紧合，而 $\mathcal N$ 奇异；$\pi$ 把奇点「展开」，使分解定理可以直接作用在 $\pi_*\mathbb Q$ 上。
2. 分解：$\mathcal S\cong\bigoplus_{\rho\in\mathrm{Irr}W}IC_{S_\rho}(\mathbb C)\otimes V_\rho$（例 8.12），即每个 $W$ 的不可约表示对应一个相交复形直和项——这就是「$W$ 的表示实现在 Springer 消解纤维上同调里」的精确含义。
3. 端omorphism：$\mathrm{End}_{\mathrm{Perv}(\mathcal N)}(\mathcal S)\cong\mathbb Q[W]$；$SL_2$ 情形退化为 $\mathbb Q[\mathbb Z/2]$，可由两个 stalk 直接验算 $\mathcal S\cong IC_{\mathcal N}\oplus IC_{\{0\}}$。
4. $SL_n$ 情形可数：$\mathcal N$ 按分拆 $P\vdash n$ 分成单连通的轨道 $\mathcal O_P$，$\mathrm{Hom}(IC(\mathcal O_P),\mathcal S)\cong V_P$；这说明分解的指标就是分拆。
5. 与半小的关系：$\pi$ 是半小映射（例 8.10），故 $X\times_Y X$ 的分支给出直和项指标——Steinberg 簇正是这个纤维积。

## 核心公式

$$
\pi:T^*G/B\longrightarrow\mathcal N,\qquad T^*G/B\cong\{(B',x)\mid B'\ \text{Borel},\ x\in\mathcal N\}\mathcal S:=\pi_*\mathbb Q[\dim T^*G/B]\ \cong\ \bigoplus_{\rho\in\mathrm{Irr}W}IC_{S_\rho}(\mathbb C)\otimes V_\rho\mathrm{End}_{\mathrm{Perv}(\mathcal N)}(\mathcal S)\cong\mathbb Q[W],\qquad \mathrm{Hom}(IC(\mathcal O_P),\mathcal S)\cong V_P\ \ (G=SL_n)
$$

$$
\mathcal S:=\pi_*\mathbb Q[\dim T^*G/B]\ \cong\ \bigoplus_{\rho\in\mathrm{Irr}W}IC_{S_\rho}(\mathbb C)\otimes V_\rho
$$

$$
\mathrm{End}_{\mathrm{Perv}(\mathcal N)}(\mathcal S)\cong\mathbb Q[W],\qquad \mathrm{Hom}(IC(\mathcal O_P),\mathcal S)\cong V_P\ \ (G=SL_n)
$$

## 定理与证明（或缺口）

### Springer 层的分解（例 8.12）

$\mathcal S=\pi_*\mathbb Q[\dim T^*G/B]$ 满足 $\mathrm{End}(\mathcal S)\cong\mathbb Q[W]$，且 $\mathcal S\cong\bigoplus_{\rho\in\mathrm{Irr}W}IC_{S_\rho}(\mathbb C)\otimes V_\rho$。

> 证明状态：**cited**。原文作为分解定理的最早应用陈述，只给 $SL_2$ 的逐步验算（$f_*\mathbb Q[-2]\cong IC_{\mathcal N}\oplus IC_{\{0\}}$、$\mathrm{End}\cong\mathbb Q[\mathbb Z/2]$），一般 $G$ 的证明未展开。

出处：`A p.25`

## 常见误解

- $SL_2$ 情形底本把消解写成 $T^*\mathbb P^1\to\mathbb P^1$（例 8.10、8.12），按 Springer 理论目标应是幂零锥 $\mathcal N=\{x\in\mathfrak{sl}_2\mid\det x=0\}$：$T^*\mathbb P^1\cong\mathcal O(-2)$ 正是 $\mathcal N$ 的极小消解，只有把 $\mathbb P^1$ 读成 $\mathcal N$，$\mathcal S\cong IC_{\mathcal N}\oplus IC_{\{0\}}$ 才成立。
- 移位是 $\dim T^*G/B$（$SL_2$ 时为 2），不是 $\dim\mathcal N$；漏掉移位会让 $\mathcal S$ 落在反常次数之外。
- $\mathbb Q[W]$ 半单依赖特征 $0$（更准确地说 $|W|$ 可逆）；模特征下要用奇偶层（parity sheaves）替代 $IC$（脚注 28）。
- $T^*G/B$ 的两种刻画（余切丛 / $(\text{Borel},x)$ 对）只用到一个 Borel 的选取；换 Borel 得到同构的消解，但 $St$ 的分支指标不变，不要把「选 $B$」误当成依赖。

## 相关卡

[反常分解定理](../concepts/decomposition-theorem.md) · [半小映射](../concepts/semismall.md) · [相交上同调与相交复形](../concepts/intersection-cohomology.md)

## 出处（印刷页）

- A p.25（A p.25）
- A p.25（A p.25）
- A p.25（A p.25）

> 说明：据底本 pp.24–25（§8 例 8.10、例 8.12）改写；$SL_2$ 目标的写法问题在 pitfalls 中点明，未另立勘误卡（勘误卡属 CORR 角色）。
