# Hitchin 纤维化（fibration de Hitchin）

> `ngo08/concept/hitchin-fibration` · 轨道 §4.1–§4.3 · 状态 dev

> **先自测**：把 Higgs 对的特征多项式整体化，会得到什么样的纤维化？它的纤维为什么带群作用，截面又从哪里来？

## 一句话

Hitchin 纤维化 $f:\mathcal M\to\mathcal A$ 是 Hitchin 可积系统的模空间版本：$\mathcal M$ 的对象是 $(E,\varphi)$，$\varphi\in H^0(X\times S,\operatorname{ad}(E)\otimes D)$；Chevalley 特征映射给出 $a=\chi(\varphi)\in\mathcal A=H^0(X,\mathfrak c_D)$，纤维 $\mathcal M_a$ 在正则部分是以 $\mathcal P_a$ 为结构的 torsor。Kostant–Hitchin 截面 $\epsilon_{D'}$ 为每个 $a$ 给出一个典范对象。

## 定义

设 $D=D'^{\otimes2}$ 为 $X$ 上次数 $>2g$ 的除子。Hitchin 全空间是群胚纤维化 $\mathcal M$：$\mathcal M(S)$ 的对象为 $X\times S$ 上的 $G$-挠子 $E$ 与截面 $\varphi\in H^0(X\times S,\operatorname{ad}(E)\otimes D)$。Chevalley 映射 $\chi:\mathfrak g\to\mathfrak c$ 诱导 $a=\chi(\varphi)\in\mathcal A:=H^0(X,\mathfrak c_D)$，由此得特征态射 $f:\mathcal M\to\mathcal A$。给定 $D$ 的平方根 $D'$，Kostant 截面给出 $\epsilon_{D'}:\mathcal A\to\mathcal M$，称 Kostant–Hitchin 截面。

**记号**：$X$ 为 $k$ 上光滑射影曲线，$g$ 为其亏格，$D$ 为除子，$\mathfrak c_D=\mathfrak c\otimes_{\mathcal O_X}D$，$\mathcal A=H^0(X,\mathfrak c_D)$，$\mathfrak c=\mathfrak g/\!/G$，$\mathcal P_a$ 为 $\mathcal M_a$ 的对称群（$J_a$-torsor 的 Picard 群胚）。

## 要点

1. $\mathcal M$ 是叠（群胚纤维化），$\mathcal A$ 是仿射空间：引理 4.4.1 给出 $\dim\mathcal A=\sharp\Phi\deg(D)/2+r(1-g+\deg D)$。
2. 纤维 $\mathcal M_a$：$a\in\mathcal A^\heartsuit$ 时其正则部分 $\mathcal M^{reg}_a$ 是以 $\mathcal P_a$ 为群的 torsor（4.3.3）；一般纤维是 $J_a$-gerbe 型对象。
3. 命题 4.3.3：$\mathcal M^{reg}$ 是 $\mathcal M$ 的开集，在 $\mathcal A$ 上纤维非空，且是 $\mathcal P$-torsor。
4. Kostant–Hitchin 截面 $\epsilon_{D'}$ 经由 $\mathcal M^{reg}$ 分解（4.3.4），因为 Kostant 截面 $\epsilon:\mathfrak c\to\mathfrak g$ 落在 $\mathfrak g^{reg}$ 中。
5. 这是整体对象；局部模型是 §3 的 $\mathcal M_v(a)$，二者由乘积公式 4.13.1 连接。

## 核心公式

\mathcal M(S)=\{(E,\varphi)\mid E\to X\times S\ \text{$G$-torseur},\ \varphi\in H^0(X\times S,\operatorname{ad}(E)\otimes D)\}

a=\chi(\varphi)\in\mathcal A=H^0(X,\mathfrak c_D),\qquad f:\mathcal M\to\mathcal A

\dim\mathcal A=\sharp\Phi\deg(D)/2+r(1-g+\deg D)

## 定理与证明（或缺口）

### 命题 4.3.3（正则部分的 torsor 结构）

$\mathcal M^{reg}$ 是 $\mathcal M$ 的开集，在 $\mathcal A$ 上的纤维非空，并且是 $\mathcal P$-torsor。

> 证明状态：**sketch**。原文用 2.2.5 的构造与引理 2.2.1；卡不复述下降细节。

出处：`§4.3，原书 p.64`

### 引理 4.4.1（$\mathcal A$ 的维数）

若 $D>2g-2$，则 $\mathcal A$ 是 $k$ 上的仿射空间，且 $\dim\mathcal A=\sharp\Phi\deg(D)/2+r(1-g+\deg(D))$。

> 证明状态：**cited**。由 Riemann–Roch 计算 $\mathfrak c_D$ 的上同调得出，原文未展开。

出处：`§4.4，原书 p.64`

## 常见误解

- $\mathcal M$ 是叠不是概形，$\mathcal A$ 是向量空间；说「$f$ 是纤维化」指群胚纤维化（stack-theoretic），不是每根纤维都同构。
- 纤维 $\mathcal M_a$ 不是单个概形而是带 $\mathcal P_a$-作用的叠；只有 $\mathcal M^{reg}_a$ 是 torsor，「$\mathcal M_a$ 是 $\mathcal P_a$-torsor」是错误简化。
- $\deg D>2g$ 与 $D=D'^{\otimes2}$ 是第 4 章的整体假设（$D'$ 用于 Kostant–Hitchin 截面）；局部 §3 不需要这些假设。

## 相关卡

- [cameral 覆盖（revêtement caméral）](../concepts/cameral-cover.md)
- [Néron 模型（modèle de Néron）](../concepts/neron-model.md)

## 出处（印刷页）

- §4.2 Hitchin 全空间的定义 / p.62（`工程文件/work/pages/p062.txt:L42-L45`）
  > Définition 4.2.1. — L’espace total de Hitchin est le groupoı̈de fibré M qui associe à tout k-schéma S le groupoı̈de M(S) des couples (E, φ) constitué d’un G-torseur E sur X × S et d’une section φ ∈ H0 (X × S, ad(E) ⊗OX D)
- §4.2 Kostant–Hitchin 截面 / p.63（`工程文件/work/pages/p063.txt:L22-L26`）
  > Étant donnée une racine carré D ′ de D, on obtient une section ǫD′ : A → M du morphisme f : M → A en utilisant 2.2.5. Cette section est essentiellement la même que les sections qu’a construites Hitchin de façon plus explicite dans le cas des groupes classiques. On l’appellera la section de Kostant-Hitchin.

> 说明：依据工程 pages/p062.txt–p064.txt（BOOK PAGE 62–64）与 §4.1–§4.4 译文；页码取 pages 文件的 BOOK PAGE，SCHEMA §3 B 表所列 48–52 属不同版次编页。
