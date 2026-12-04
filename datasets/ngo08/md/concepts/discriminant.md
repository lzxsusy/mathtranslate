# 判别式

> `ngo08/concept/discriminant` · 轨道 §1.10 · 状态 dev

> **先自测**：$\mathfrak{c}$ 上哪个除子刻画了「正则半单」这个开条件？$G$ 与内窥群 $H$ 的判别式之间又相差什么？

## 一句话

判别式 $D_G=\prod_{\alpha\in\Phi}d\alpha$ 是 $\mathfrak{c}$ 上既约的、$\mathrm{Out}(G)$-稳定的除子，其补集正是正则半单开集 $\mathfrak{c}^{\mathrm{rs}}$。两个群之间由 $\nu^{*}D_G=D_H+2R^G_H$ 定义分歧除子 $R^G_H$，转移因子与 1.11.1 的指数都来自它。

## 定义

设 $\Phi$ 为分裂群 $\mathbb{G}$ 的根系。对 $\alpha\in\Phi$，$d\alpha\in k[\mathfrak{t}]$ 是特征 $\alpha:T\to\mathbb{G}_m$ 的微分（作为 $\mathfrak{t}$ 上的多项式）。令 $D_G=\prod_{\alpha\in\Phi}d\alpha\in k[\mathfrak{t}]$，它 $W$-不变，故定义 $\mathfrak{c}=\operatorname{Spec}(k[\mathfrak{t}]^W)$ 上的一个除子，仍记 $D_G$。对 $a\in\mathfrak{c}$，$a\in\mathfrak{c}^{\mathrm{rs}}$ 当且仅当 $a\notin D_G$。对内窥数据，$D_H$ 是 $\mathfrak{c}_H$ 上的判别式；引理 1.10.2 断言存在唯一有效除子 $R^G_H$ 使 $\nu^{*}D_G=D_H+2R^G_H$。

**记号**：$D_G=\prod_{\alpha\in\Phi}d\alpha$：判别式除子；$R^G_H$：分歧除子；$\nu:\mathfrak{c}_H\to\mathfrak{c}$：转移；$\Phi_H\subset\Phi$：$H$ 的根系。

## 要点

1. $D_G$ 既约（réduit）：原像为根超平面除子，每个超平面的重数恰为 $2$，因为 $\alpha$ 与 $-\alpha$ 给出同一个 $d\alpha$（差一个符号）。
2. $D_G$ 是 $\mathrm{Out}(G)$-稳定的（1.10.1），这使扭变后的 1.10.3 仍有意义。
3. $\mathfrak{c}^{\mathrm{rs}}=\mathfrak{c}\smallsetminus D_G$：正则半单 $=$ 中心化子维数等于 $r$。
4. $W$ 在 $\mathfrak{t}\smallsetminus$（根超平面之并）上自由作用，故 $\pi_{\mathfrak{t}}$ 在补集上 étale；这是 1.10.1 证明的另一半。
5. $R^G_H$ 的系数来自 $\Phi\smallsetminus\Phi_H$ 中每对 $\pm\alpha$ 取一个代表元；$\nu^{*}d\alpha$ 的贡献或落入 $D_H$，或以偶重数落入 $2R^G_H$。
6. 1.10.3：扭变后在 $X$ 上的相对情形，同一除子等式仍成立，这是 1.11.3 的前提。

## 核心公式

$$
D_G=\prod_{\alpha\in\Phi}d\alpha\in k[\mathfrak{t}]^{W}
$$

$$
\mathfrak{c}^{\mathrm{rs}}=\mathfrak{c}\smallsetminus D_G
$$

$$
\nu^{*}D_G=D_H+2R^{G}_{H}
$$

## 定理与证明（或缺口）

### Lemme 1.10.1

$D_G$ 是 $\mathfrak{c}$ 上的既约除子，$\mathrm{Out}(G)$-稳定，且 $\mathfrak{c}^{\mathrm{rs}}=\mathfrak{c}\smallsetminus D_G$。

> 证明状态：**sketch**。原书 p.22 给出证明要点：原像为根超平面除子且重数为 $2$；$W$ 在补集上自由作用，故 $\pi_{\mathfrak{t}}$ 在补集上 étale；既约性再在稠密开集上验证后推出。完整细节原书从略。

出处：`§1.10 / 原书 p.22`

### Lemme 1.10.2

存在唯一有效除子 $R^G_H$ 使 $\nu^{*}D_G=D_H+2R^G_H$。

> 证明状态：**cited**。原书 p.22 用 $\Phi\smallsetminus\Phi_H$ 中每对 $\pm\alpha$ 的一个代表元的 $d\alpha$ 之积构造 $R^G_H$；唯一性的验证从略。

出处：`§1.10 / 原书 p.22`

## 常见误解

- $D_G$ 是 $\mathfrak{c}$ 上的除子，不是 $\mathfrak{g}$ 上的：不要与「$\mathfrak{g}$ 中奇异元」的超曲面混淆；两者通过 $\chi$ 拉回相关，但住在不同空间。
- $\nu^{*}D_G=D_H+2R^G_H$ 中的 $2$ 不能省：它正是 $q^{\deg R}$ 与转移因子平方根相容的来源。
- 原书在 p.21 同时用 $D_G$ 表示 $\mathfrak{t}$ 中的多项式与 $\mathfrak{c}$ 上的除子；引用时须按语境区分。
- 对非分裂 $G$，$D_G$ 需经扭变（1.10.3）定义，不能直接套根系公式。

## 相关卡

- [转移因子](../concepts/transfer-factor.md)

## 出处（印刷页）

- §1.10 Discriminant et résultat / p.22（`工程文件/work/pages/p022.txt:L5-L7`）
  > L’image inverse de DG est le diviseur des hyperplans de t définis par les racines, chaque hyperplan étant de multiplicité 2 car α et −α définissent le même hyperplan.

> 说明：据原书 §1.10（p.21–22） 重写；术语按工程 glossary.tsv；引文由 pages/p022.txt 逐字抽取（NFC 规范化、换行压平）。
