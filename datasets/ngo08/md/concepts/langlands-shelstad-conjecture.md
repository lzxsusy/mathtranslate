# Langlands–Shelstad 猜想

> `ngo08/concept/langlands-shelstad-conjecture` · 轨道 §1.11 · 状态 dev

> **先自测**：内窥群 $H$ 的稳定轨道积分与 $G$ 的 $\kappa$-轨道积分之间究竟有怎样的等式？为什么它被称为「基本引理」？

## 一句话

Langlands–Shelstad 猜想（李代数版基本引理）断言：对匹配的稳定类 $a\leftrightarrow a_H$，$G$ 上的 $\kappa$-轨道积分等于 $H$ 上的稳定轨道积分乘以 $q^{\deg_v(a_H^{*}R^G_H)}$。Ngô 在本文中证明它，这是文章的主定理之一。

## 定义

设 $F_v$ 非 Archimedes、剩余域 $\mathbb{F}_q$，$G$ 为 $X_v=\operatorname{Spec}(\mathcal{O}_v)$ 上拟分裂约化群，$H$ 为内窥群，$a_H\in\mathfrak{c}_H(\mathcal{O}_v)$ 与 $a=\nu(a_H)\in\mathfrak{c}(\mathcal{O}_v)\cap\mathfrak{c}^{\mathrm{rs}}(F_v)$ 对应。Théorème 1.11.1：$O^{\kappa}_a(1_{\mathfrak{g}_v},dt_v)=q^{r^G_{H,v}(a_H)}SO_{a_H}(1_{\mathfrak{h}_v},dt_v)$，其中 $1_{\mathfrak{g}_v}$、$1_{\mathfrak{h}_v}$ 分别是 $\mathfrak{g}(\mathcal{O}_v)$、$\mathfrak{h}(\mathcal{O}_v)$ 的特征函数，$r^G_{H,v}(a_H)=\deg_v(a_H^{*}R^G_H)$。等价地（1.11.3）：$\Delta_G(a)O^{\kappa}_a(1_{\mathfrak{g}_v},dt_v)=\Delta_H(a_H)SO_{a_H}(1_{\mathfrak{h}_v},dt_v)$。

**记号**：$1_{\mathfrak{g}_v}$：$\mathfrak{g}(\mathcal{O}_v)$ 在 $\mathfrak{g}(F_v)$ 中的特征函数；$r^G_{H,v}(a_H)=\deg_v(a_H^{*}R^G_H)$；$SO_{a_H}$：$H$ 上的稳定轨道积分（对稳定类整体取，定义见 §8）。

## 要点

1. 这是 Langlands–Shelstad 原猜想（局部域上 Lie 群）的李代数变体；Waldspurger 证明它蕴含原猜想，故称「基本引理」。
2. 两边的试验函数都取单位球的特征函数 $1_{\mathfrak{g}(\mathcal{O}_v)}$、$1_{\mathfrak{h}(\mathcal{O}_v)}$，不是任意 $f$：这正是「基本」之处——单位球足以控制一切。
3. 指数 $r^G_{H,v}(a_H)$ 就是分歧除子 $R^G_H$ 的次数；把它吸收进 $\Delta$ 即得引言 Théorème 1 的形式。
4. 1.11.2：当 $a_H\notin\mathfrak{c}_H(\mathcal{O}_v)$（等价 $a\notin\mathfrak{c}(\mathcal{O}_v)$）时两边都是 $0$。
5. 本文在 §8 证明它：p.185 明言「Ceci termine la démonstration de la conjecture de Langlands-Sheldstad 1.11.1」，工具是 Hitchin 纤维化的几何稳定化与点数计数。
6. Kottwitz [44] 把 LS 转移因子与 Kostant 截面联系起来，是本文能采用这个无符号简化形式的先决条件（p.23）。

## 核心公式

$$
O^{\kappa}_a(1_{\mathfrak{g}_v},dt_v)=q^{r^{G}_{H,v}(a_H)}\,SO_{a_H}(1_{\mathfrak{h}_v},dt_v)
$$

$$
\Delta_G(a)\,O^{\kappa}_a(1_{\mathfrak{g}_v},dt_v)=\Delta_H(a_H)\,SO_{a_H}(1_{\mathfrak{h}_v},dt_v)
$$

$$
r^{G}_{H,v}(a_H)=\deg_v(a_H^{*}R^{G}_{H})
$$

## 定理与证明（或缺口）

### Théorème 1.11.1

$O^{\kappa}_a(1_{\mathfrak{g}_v},dt_v)=q^{r^G_{H,v}(a_H)}SO_{a_H}(1_{\mathfrak{h}_v},dt_v)$。


出处：`§1.11 / 原书 p.23，证明见 p.185`

### 1.11.2（原文未编号）

若 $a_H\notin\mathfrak{c}_H(\mathcal{O}_v)$，则 $a\notin\mathfrak{c}(\mathcal{O}_v)$，1.11.1 两边同时为 $0$。


出处：`§1.11 / 原书 p.23`

## 常见误解

- 原文一律作 lemme fondamental（基本引理），Ngô 证明后仍称引理；不要把「引理」升格为「定理」（依据：p.1 标题、p.22 §1.11）。
- 等式右边是 $H$ 的稳定轨道积分，不是 $H$ 的 $\kappa$-轨道积分：$H$ 上没有 $\kappa$。
- 前提 $\operatorname{char}k\nmid|W|$（$\mathcal{O}$ 上群概形、Weyl 群阶不被剩余特征整除）不能省；正特征情形由 Waldspurger [78] 的论证另行处理。
- 1.11.1 与 1.12.7（非标准基本引理）不可混同：前者比较 $G$ 与内窥群 $H$，后者比较两个根数据同源的配对群。
- 1.11.1 的 $\kappa$ 与内窥数据中的 $\kappa$ 必须是同一个；换 $\kappa$ 会同时改变左边加权与右边 $H$。

## 相关卡

- [κ-轨道积分](../concepts/kappa-orbital-integral.md)
- [非标准基本引理](../concepts/nonstandard-fundamental-lemma.md)

## 出处（印刷页）

- §1.11 Le lemme fondamental pour les algèbres de Lie / p.22（`工程文件/work/pages/p022.txt:L39-L41`）
  > On est maintenant en position d’énoncer le lemme fondamental pour les algèbres de Lie, conjecturé par Langlands et Shelstad et Waldspurger.
- §1.11 Le lemme fondamental pour les algèbres de Lie / p.23（`工程文件/work/pages/p023.txt:L28-L30`）
  > Ce théorème est la variante pour les algèbres de Lie de la conjecture originale de Langlands et Shelstad qui porte sur les groupes de Lie sur un corps local non-archimédien.

> 说明：据原书 §1.11（p.22–24），证明见 §8（p.185） 重写；术语按工程 glossary.tsv；引文由 pages/p023.txt 逐字抽取（NFC 规范化、换行压平）。
