# Chevalley 态射

> `ngo08/concept/chevalley-morphism` · 轨道 §1.1 · 状态 dev

> **先自测**：$\mathfrak{g}$ 上 $G$-不变的多项式函数构成什么代数？它们在 $\mathfrak{g}$ 上定义了什么商空间，纤维长什么样？

## 一句话

Chevalley 态射 $\chi:\mathfrak{g}\to\mathfrak{c}$ 把每个李代数元素送到其不变多项式（特征多项式系数）的取值。它把 $G$-轨道、进而把稳定共轭类压成 $\mathfrak{c}$ 的点，是全文几何化的起点。

## 定义

设 $k$ 为域，$G$ 为 $k$ 上光滑连通分裂约化群，$T\subset B$ 为极大环面与 Borel 子群，$W=N_G(T)/T$，且 $\operatorname{char}k\nmid|W|$。记 $\mathfrak{g}=\operatorname{Lie}G$，$\mathfrak{t}=\operatorname{Lie}T$，$r=\dim T$。Chevalley 限制定理说，限制映射 $k[\mathfrak{g}]^G\to k[\mathfrak{t}]^W$ 是同构；而 $k[\mathfrak{t}]^W$ 是 $r$ 元多项式代数 $k[a_1,\dots,a_r]$。于是令 $\mathfrak{c}:=\operatorname{Spec}(k[\mathfrak{t}]^W)=\operatorname{Spec}(k[\mathfrak{g}]^G)$，它是 $r$ 维仿射空间，坐标可取 $a_i$；复合 $\chi:\mathfrak{g}\to\mathfrak{c}$ 称为 Chevalley 态射（原文亦称 morphisme caractéristique），$\chi(x)=(a_1(x),\dots,a_r(x))$ 就是 $x$ 的「特征多项式」。

**记号**：$\mathfrak{g}$：$G$ 的李代数；$\mathfrak{t}$：$T$ 的李代数；$W$：Weyl 群；$\mathfrak{c}=\operatorname{Spec}(k[\mathfrak{t}]^W)$：基空间，维数 $r=\dim T$；$\chi:\mathfrak{g}\to\mathfrak{c}$：Chevalley 态射；$e_i=\deg a_i$；$\mathfrak{g}^{\mathrm{reg}}$：$\dim I_x=r$ 的开集。

## 要点

1. 限制 $k[\mathfrak{g}]^G\to k[\mathfrak{t}]^W$ 是同构（Théorème 1.1.1），故 $\mathfrak{c}$ 是 $r$ 维仿射空间，$G$-不变量由 $r$ 个 $a_i$ 生成。
2. $a_i$ 可取齐次，$\deg a_i=e_i$，其中 $e_i-1$ 恰是根系 $\Phi$ 的指数（原书引 Kostant [35]，p.9）。
3. $\pi_{\mathfrak{t}}:\mathfrak{t}\to\mathfrak{c}$ 是 $W$ 的有限平坦商；在非空开集 $\mathfrak{c}^{\mathrm{rs}}$ 上它是 $W$-主有限 étale 覆盖（p.10）。
4. $\chi$ 与 $\mathbb{G}_m$-作用相容（$t\cdot a_i=t^{e_i}a_i$）、$G$-不变，因此诱导 $[\chi]:[\mathfrak{g}/G]\to\mathfrak{c}$ 与 $[\chi/\mathbb{G}_m]:[\mathfrak{g}/(G\times\mathbb{G}_m)]\to[\mathfrak{c}/\mathbb{G}_m]$。
5. 引理 1.1.2（Kostant）：$\chi|_{\mathfrak{g}^{\mathrm{reg}}}$ 光滑，几何纤维是 $G$ 的齐性空间；一般纤维维数为 $r$。
6. $\mathfrak{c}$ 的坐标 $a_i$ 是「特征多项式」的系数，$\chi(x)$ 只依赖 $x$ 的 $G$-轨道，这就是把共轭问题代数化的入口。

## 核心公式

$$
\mathfrak{c}=\operatorname{Spec}(k[\mathfrak{t}]^W)=\operatorname{Spec}(k[\mathfrak{g}]^G)
$$

$$
k[\mathfrak{g}]^G=k[a_1,\dots,a_r],\qquad \deg a_i=e_i
$$

$$
\chi:\mathfrak{g}\to\mathfrak{c},\qquad \chi(x)=(a_1(x),\dots,a_r(x))
$$

$$
t\cdot a_i=t^{e_i}a_i\quad(t\in\mathbb{G}_m)
$$

## 定理与证明（或缺口）

### Théorème 1.1.1

限制映射 $k[\mathfrak{g}]^G\to k[\mathfrak{t}]^W$ 是同构；且存在齐次元 $a_1,\dots,a_r\in k[\mathfrak{g}]$，$\deg a_i=e_i$，使 $k[\mathfrak{g}]^G=k[a_1,\dots,a_r]$。

> 证明状态：**cited**。原书只陈述并引 Chevalley 与 Shephard–Todd 的定理（p.9–10），未重证。

出处：`§1.1 / 原书 p.9`

### Lemme 1.1.2

$\chi$ 在正则半单开集 $\mathfrak{g}^{\mathrm{reg}}$ 上的限制是光滑态射，其几何纤维是 $G$ 的齐性空间。

> 证明状态：**cited**。原书归于 Kostant [35]（p.10），本节未重证。

出处：`§1.1 / 原书 p.10`

## 常见误解

- 常见误读：把 $\mathfrak{c}$ 当成 $\mathfrak{t}$。$\mathfrak{c}=\mathfrak{t}/\!/W$，$\pi_{\mathfrak{t}}$ 在判别式除子上分歧，只在 $\mathfrak{c}^{\mathrm{rs}}$ 上才是 $W$-主丛（依据：原书 p.9–10）。
- 原书 p.9 有一处记号笔误：「$t=\operatorname{Spec}(k[t])$ l'algèbre de Lie de $T$」，按同页前文应读作 $\mathfrak{t}=\operatorname{Lie}T$；不要据此把 $\mathfrak{t}$ 当成环。
- $\dim\mathfrak{c}=r$ 而 $\dim\mathfrak{g}$ 一般大得多，$\chi$ 不是有限态射，纤维维数为 $r$；把它当有限覆盖会误算次数。
- $\operatorname{char}k\nmid|W|$ 是全文前提；正特征下不变环未必是多项式环，$a_i$ 的存在性不能默认。

## 相关卡

- [Kostant 截面](../concepts/kostant-section.md)

## 出处（印刷页）

- §1.1 Algèbre de Lie et morphisme de Chevalley / p.9（`工程文件/work/pages/p009.txt:L18-L20`）
  > Le groupe G agit sur son algèbre de Lie par l’action adjointe. L’algèbre des fonctions G-invariantes sur g s’identifie par la restriction de g à t à l’algèbre des fonctions W-invariantes sur t.

> 说明：据原书 §1.1（p.9–10） 重写；术语按工程 glossary.tsv；引文由 pages/p009.txt 逐字抽取（NFC 规范化、换行压平）。
