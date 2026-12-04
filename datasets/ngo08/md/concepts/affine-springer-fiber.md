# 仿射 Springer 纤维（fibre de Springer affine）

> `ngo08/concept/affine-springer-fiber` · 轨道 §3.2 · 状态 dev

> **先自测**：给定 $a$，圆盘上「以 $a$ 为特征多项式」的 Higgs 对 $(E,\varphi)$ 构成什么几何对象？它为什么是 Hitchin 纤维的局部版本？

## 一句话

仿射 Springer 纤维 $\mathcal M_v(a)$ 是 Hitchin 纤维在闭点 $v$ 处的局部模型：它参数化圆盘上的 $G$-挠子 $E$ 连同 $\operatorname{ad}(E)$ 的截面 $\varphi$，要求 $\varphi$ 的特征多项式等于给定的 $a\in\mathfrak c^\heartsuit(\mathcal O_v)$；遗忘 $E$ 把它闭浸入 $\mathcal G_v$，故仍是 ind-概形，其约化是局部有限型概形。

## 定义

设 $a\in\mathfrak c^\heartsuit(\mathcal O_v)=\mathfrak c(\mathcal O_v)\cap\mathfrak c^{rs}(F_v)$，对应 Kostant 点 $[\epsilon](a)\in[\mathfrak g^{reg}/G]$：平凡丛 $E_0$ 上特征多项式为 $a$ 的 $\gamma_0$。函子 $\mathcal M_v(a)$ 把 $k$-概形 $S$ 送到群胚：对象是 $X_v\times\hat S$ 上的 $G$-挠子 $E$ 与 $\operatorname{ad}(E)$ 的截面 $\varphi$，附加一个在 $X_v^\bullet\times\hat S$ 上与 $(E_0,\gamma_0)$ 的同构，并要求 $[\chi](E,\varphi)=a$。等价地，$k$-点是双陪集 $\{g\in G(F_v)/G(\mathcal O_v)\mid\operatorname{ad}(g)^{-1}\gamma_0\in\mathfrak g(\mathcal O_v)\}$。

**记号**：$\mathfrak c=\mathfrak g/\!/G$ 为 Chevalley 商，$\chi:\mathfrak g\to\mathfrak c$ 为特征映射；$\mathfrak c^\heartsuit(\mathcal O_v)$ 是「整值且正则半单」的特征多项式；$\gamma_0$ 为 Kostant 点，$[\chi]$ 为 $[\mathfrak g/G\times\mathbb G_m]$ 上的特征态射。

## 要点

1. 三种等价图像：群胚定义（挠子 $+$ 截面 $+$ 去心同构）、双陪集描述、以及 $GL_r$ 时的 $B$-格描述（$B=\mathcal O_v[t]/P(a,t)$，$\mathcal M_{\bar v}(a)$ 的 $\bar k$-点是 $E$ 中的 $B$-格）。
2. 命题 3.2.1：遗忘 $(E,\varphi)\mapsto E$ 是到 $\mathcal G_v$ 的闭浸入，故 $\mathcal M_v(a)$ 严格 ind-表示；约化 $\mathcal M_v^{red}(a)$ 是局部有限型概形（第一步显然，第二步归 Kazhdan–Lusztig [34]）。
3. 定义 3.2.2 改写作 $h_{E,\varphi}:X_v\times\hat S\to[\mathfrak g/G\times\mathbb G_m]$，使 $\mathcal M_v(a)$ 直接成为 Hitchin 特征态射 $[\chi]$ 的纤维，便于与整体情形对接。
4. $\bar k$ 上同样分解：$\mathcal M_v(a)\otimes_k\bar k=\bigsqcup_{\bar v:k_v\to\bar k}\mathcal M_{\bar v}(a)$。
5. 整体与局部的桥是乘积公式 4.13.1：$\mathcal M_a$ 由各 $\mathcal M_v(a)$ 与 $\mathcal P_a$ 扭积而成。

## 核心公式

\mathcal M_v(a,k)=\{g\in G(F_v)/G(\mathcal O_v)\mid \operatorname{ad}(g)^{-1}\gamma_0\in\mathfrak g(\mathcal O_v)\}

\mathcal M_v(a)\otimes_k\bar k=\bigsqcup_{\bar v:k_v\to\bar k}\mathcal M_{\bar v}(a)

B=\mathcal O_v[t]/P(a,t),\qquad \mathcal M_{\bar v}(a)(\bar k)=\{B\text{-格 }L\subset E\}\quad(GL_r)

## 定理与证明（或缺口）

### 命题 3.2.1（闭浸入与约化）

遗忘函子 $(E,\varphi)\mapsto E$ 定义 $\mathcal M_v(a)\to\mathcal G_v$ 的态射，且是闭浸入；因此 $\mathcal M_v(a)$ 被 ind-概形严格表示，其约化 $\mathcal M_v^{red}(a)$ 是局部有限型概形。

> 证明状态：**cited**。第一断言原文称「立即」，第二断言引 Kazhdan–Lusztig [34]；本文未给细节。

出处：`§3.2，原书 p.43–44`

## 常见误解

- $\mathcal M_v(a)$ 是 ind-概形而非概形；只有约化 $\mathcal M_v^{red}(a)$ 是局部有限型概形。二者维数相同（Kazhdan–Lusztig），但幂零结构不同——涉及相交上同调时必须用未约化者。
- $a$ 必须落在 $\mathfrak c^\heartsuit(\mathcal O_v)$：既要整值（$\mathfrak c(\mathcal O_v)$）又要正则半单（$\mathfrak c^{rs}(F_v)$），否则 Kostant 点不存在，定义失效。
- 不要把 $\mathcal M_v(a)$ 与整体 Hitchin 纤维 $\mathcal M_a$ 等同：前者只看到一个圆盘，后者还要把各 $v$ 的局部纤维与 $\mathcal P_a$ 扭起来（乘积公式）。

## 相关卡

- [仿射 Grassmann 形（grassmannienne affine）](../concepts/affine-grassmannian.md)
- [连通分支群](../concepts/component-group.md)
- [几何稳定化（stabilisation géométrique）](../concepts/geometric-stabilization.md)
- [正则中心化子（centralisateur régulier $J$）](../concepts/regular-centralizer.md)

## 出处（印刷页）

- §3.2 仿射 Springer 纤维的定义 / p.43（`工程文件/work/pages/p043.txt:L41-L43`）
  > Proposition 3.2.1. — Le foncteur d’oubli (E, φ) 7→ E définit un morphisme de la fibre de Springer affine Mv (a) dans la grassmannienne affine Gv qui est une immersion fermée.
- §3.2 $k$-点的双陪集描述 / p.44（`工程文件/work/pages/p044.txt:L13-L16`）
  > Les fibres génériques de E et de E0 étant identifiées, la donnée de E consiste en une classe g ∈ G(Fv )/G(Ov ). Puisque φ est identifiée à γ0 sur la fibre générique, pour que φ définisse une section sur Xv de ad(E) ⊗ D, il faut et il suffit que ad(g)−1 γ0 ∈ g(Ov ).

> 说明：依据工程 pages/p043.txt–p044.txt（BOOK PAGE 43–44）与 §3.2 译文；页码取 pages 文件的 BOOK PAGE，SCHEMA §3 B 表所列 34–36 属不同版次编页。
