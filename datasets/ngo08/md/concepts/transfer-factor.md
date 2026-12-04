# 转移因子

> `ngo08/concept/transfer-factor` · 轨道 §1.9–§1.11 · 状态 dev

> **先自测**：基本引理左右两边差的那个因子是什么？为什么它恰好由判别式除子与 $R^G_H$ 给出，而不是一个独立假设的对象？

## 一句话

转移因子是基本引理两边的比例因子 $\Delta_G(a)$、$\Delta_H(a_H)$：它们由判别式除子 $D_G,D_H$ 与分歧除子 $R^G_H$ 的次数定义，使 $\kappa$-轨道积分与稳定轨道积分在整模型上恰好相等。

## 定义

设 $F_v$ 非 Archimedes、剩余域 $\mathbb{F}_q$，$a\in\mathfrak{c}(\mathcal{O}_v)\cap\mathfrak{c}^{\mathrm{rs}}(F_v)$，$a_H\in\mathfrak{c}_H(\mathcal{O}_v)$ 满足 $\nu(a_H)=a$。定义 $\Delta_G(a)=q^{-\deg(a^{*}D_G)/2}$、$\Delta_H(a_H)=q^{-\deg(a_H^{*}D_H)/2}$，其中 $\deg$ 是除子在 $X_v$ 上的次数（即 $v$ 的赋值）。由 1.10.3 的等式 $a^{*}D_G=a_H^{*}D_H+2a_H^{*}R^G_H$ 得 $\Delta_H(a_H)\Delta_G(a)^{-1}=q^{\deg_v(a_H^{*}R^G_H)}$。

**记号**：$D_G$：$\mathfrak{c}$ 上判别式除子；$D_H$：$\mathfrak{c}_H$ 上判别式除子；$R^G_H$：由 $\nu^{*}D_G=D_H+2R^G_H$ 定义的分歧除子；$\Delta_G(a)=q^{-\deg(a^{*}D_G)/2}$。

## 要点

1. 转移因子不是独立假设的对象：它由 1.10.2/1.10.3 的除子等式完全确定。
2. 1.11.1 中的 $q^{r^G_{H,v}(a_H)}$ 正是 $\Delta_H(a_H)\Delta_G(a)^{-1}$；把 $\Delta$ 吸收后即得引言 Théorème 1 的形式。
3. $\deg(a^{*}D_G)$ 恒为偶数（$\Phi$ 对 $\alpha\mapsto-\alpha$ 稳定且 $d\alpha=d(-\alpha)$），所以 $\Delta_G$ 是 $q$ 的整数幂，平方根不必取。
4. Langlands–Shelstad 原猜想的转移因子含符号、更复杂（p.23）；Kottwitz [44] 把它与 Kostant 截面联系起来，才有 Ngô 采用的这个无符号简化形式。
5. $a\notin\mathfrak{c}(\mathcal{O}_v)$ 时两边同时为 $0$（1.11.2），$\Delta$ 不必定义。
6. $\Delta$ 只依赖 $a$ 与 $X_v$ 上的整结构，不依赖试验函数 $f$ 或测度 $dt_v$。

## 核心公式

$$
\Delta_G(a)=q^{-\deg(a^{*}D_G)/2},\qquad \Delta_H(a_H)=q^{-\deg(a_H^{*}D_H)/2}
$$

$$
\Delta_H(a_H)\Delta_G(a)^{-1}=q^{\deg_v(a_H^{*}R^G_H)}
$$

$$
\Delta_G(a)\,O^{\kappa}_a(1_{\mathfrak{g}_v},dt_v)=\Delta_H(a_H)\,SO_{a_H}(1_{\mathfrak{h}_v},dt_v)
$$

## 定理与证明（或缺口）

### 1.11.3（原文未编号）

由 $a^{*}D_G=a_H^{*}D_H+2a_H^{*}R^G_H$ 得 $\Delta_H(a_H)\Delta_G(a)^{-1}=q^{\deg_v(a_H^{*}R^G_H)}$，于是 1.11.1 可改写为 $\Delta_G(a)O^{\kappa}_a(1_{\mathfrak{g}_v},dt_v)=\Delta_H(a_H)SO_{a_H}(1_{\mathfrak{h}_v},dt_v)$。


出处：`§1.11 / 原书 p.24`

## 常见误解

- $\Delta_G$ 中的 $\deg$ 是 $X_v$ 上除子的次数（赋值），不是 $\mathfrak{c}$ 上的次数；混用会差一个 $q$ 的幂。
- $D_G$ 的次数本身可以是奇数，但 $a^{*}D_G$ 对 $a\in\mathfrak{c}(\mathcal{O}_v)\cap\mathfrak{c}^{\mathrm{rs}}(F_v)$ 必为偶数；这正是 $\Delta$ 写成 $q^{-\deg/2}$ 的原因，不要误以为总能取整数指数。
- 转移因子（数）与 1.9 的「转移」（稳定类的对应 $\nu$）是两个东西，中文都译作「转移」容易混。
- p.23 明说 LS 原猜想的转移因子含符号；不要把这里的 $\Delta$ 当作 Langlands–Shelstad 的原始转移因子。

## 相关卡

- [判别式](../concepts/discriminant.md)
- [内窥数据](../concepts/endoscopic-data.md)
- [内窥群](../concepts/endoscopic-group.md)

## 出处（印刷页）

- §1.11 Le lemme fondamental pour les algèbres de Lie / p.23（`工程文件/work/pages/p023.txt:L39-L41`）
  > Dans [44], Kottwitz a établi le lien entre le facteur de transfert de Langlands-Shelstad et la section de Kostant qui nous permet d’énoncer la conjecture de Langlands et Shelstad sous cette forme plus simple.
- §1.11 Le lemme fondamental pour les algèbres de Lie / p.24（`工程文件/work/pages/p024.txt:L18-L18`）
  > avec ∆H (aH ) = q −deg(aH DH )/2 et ∆G (a) = q −deg(a DG )/2 .

> 说明：据原书 §1.10–§1.11（p.22–24） 重写；术语按工程 glossary.tsv；引文由 pages/p023.txt 逐字抽取（NFC 规范化、换行压平）。
