# Kostant 截面

> `ngo08/concept/kostant-section` · 轨道 §1.2, §2.1 · 状态 dev

> **先自测**：给定 $\mathfrak{c}$ 中一点 $a$（一个稳定共轭类），如何在 $\mathfrak{g}$ 中典范地选出一个代表元，并使这一选择与 $\mathrm{Out}(G)$、$\mathbb{G}_m$、内窥转移都相容？

## 一句话

Kostant 截面 $\varepsilon:\mathfrak{c}\to\mathfrak{g}$ 是 Chevalley 态射的整体截面：它为每个特征多项式典范地选出一个正则半单代表元。沿它拉回中心化子群概形得到的 $J=\varepsilon^{*}I$ 是全文的「正则中心化子」，把 $\mathfrak{c}$ 上的每一点变成一个交换群。

## 定义

固定 $G$ 的钉住（épinglage）$(T,B,U,x_+)$，其中 $x_+=\sum_{\alpha\in\Delta}x_\alpha\neq 0\in\operatorname{Lie}(U)_\alpha$。存在唯一的 $\mathfrak{sl}_2$-三元组 $(h,x_+,x_-)$，满足 $h\in\mathfrak{t}\cap\operatorname{Lie}(G_{\mathrm{der}})$。Kostant 证明 $\chi$ 限制到仿射子空间 $x_-+\mathfrak{g}^{x_+}$ 是同构（引理 1.2.1），其逆与嵌入复合给出 $\varepsilon:\mathfrak{c}\to x_-+\mathfrak{g}^{x_+}\subset\mathfrak{g}$，称为 Kostant 截面；按 $\rho_G$ 扭变后得到 $\mathrm{Out}(G)$-等变的 $\varepsilon:\mathfrak{c}\to\mathfrak{g}$（1.3.4），仍称 Kostant 截面。$a\in\mathfrak{c}$ 的像记 $\varepsilon(a)$。§2.1 用 $J:=\varepsilon^{*}I$ 定义正则中心化子。

**记号**：$x_+=\sum_{\alpha\in\Delta}x_\alpha$：正则幂零元；$(h,x_+,x_-)$：对应的 $\mathfrak{sl}_2$-三元组；$\varepsilon:\mathfrak{c}\to\mathfrak{g}$：Kostant 截面；$I\to\mathfrak{g}$：中心化子群概形；$J=\varepsilon^{*}I\to\mathfrak{c}$：正则中心化子。

## 要点

1. $x_+$ 是正则幂零元，$\dim\mathfrak{g}^{x_+}=r$；这是引理 1.2.1 的前提（Kostant [35, théorème 0.10]）。
2. 引理 1.2.1：$\chi$ 在 $x_-+\mathfrak{g}^{x_+}$ 上的限制是同构，故 $\varepsilon(a)$ 是满足 $\chi(\varepsilon(a))=a$ 的唯一正则半单元，且 $\chi\circ\varepsilon=\mathrm{id}_{\mathfrak{c}}$。
3. $\varepsilon$ 与 $\mathbb{G}_m$-作用相容：$\varepsilon(ta)=t\cdot\varepsilon(a)$；这正是 $\chi$ 的齐次性的反映。
4. $\mathrm{Out}(G)$ 固定钉住与 $\mathfrak{sl}_2$-三元组，故 $\varepsilon$ 是 $\mathrm{Out}(G)$-等变的；没有这一点，1.9 的转移无法逐点定义。
5. §2.1：$J:=\varepsilon^{*}I$ 是 $\mathfrak{c}$ 上光滑交换群概形，几何纤维 $J_a$ 是极大环面，且 $J_a\cong I_x$（$x\in\chi^{-1}(a)$）。
6. 经典群有显式的「广义友矩阵」截面；Kostant 构造了整族截面，$\varepsilon$ 只是其中与钉住相容的那一个（p.11）。

## 核心公式

$$
\chi\circ\varepsilon=\mathrm{id}_{\mathfrak{c}}
$$

$$
x_++x_-+h\ \text{是}\ \mathfrak{sl}_2\text{-三元组},\qquad h\in\mathfrak{t}\cap\operatorname{Lie}(G_{\mathrm{der}})
$$

$$
J:=\varepsilon^{*}I\ \longrightarrow\ \mathfrak{c}
$$

## 定理与证明（或缺口）

### Lemme 1.2.1

$\chi$ 限制到仿射子空间 $x_-+\mathfrak{g}^{x_+}$ 是同构。

> 证明状态：**cited**。原书引 Kostant [35, théorème 0.10]（p.10–11），未重证。

出处：`§1.2 / 原书 p.10–11`

### §2.1 定义（原文未编号）

令 $J:=\varepsilon^{*}I$。则 $J\to\mathfrak{c}$ 是光滑交换群概形，其几何纤维 $J_a$ 是极大环面，且与任意 $x\in\chi^{-1}(a)$ 的中心化子 $I_x$ 同构。

> 证明状态：**cited**。光滑性、交换性与纤维的同构见 §2.2 及引理 1.4.3；§2.1 只取定义并指出 $J$ 是正则中心化子。

出处：`§2.1 / 原书 p.32`

## 常见误解

- 截面依赖钉住 $(T,B,U,x_+)$：换 Borel 会得到差一个 $G(k)$-共轭的另一个截面；无条件的只有 $\mathrm{Out}(G)$-等变性。
- $\varepsilon$ 在整个 $\mathfrak{c}$ 上有定义，但 $\varepsilon(a)$ 只在 $a\in\mathfrak{c}^{\mathrm{rs}}$ 时正则半单；$a$ 落在判别式除子上时 $\varepsilon(a)$ 可能奇异。
- 不要把 $J$ 与 $I$ 混同：$I$ 是 $\mathfrak{g}$ 上的中心化子群概形，$J=\varepsilon^{*}I$ 是它沿截面的拉回，只住在 $\mathfrak{c}$ 上。
- p.10 只说「Kostant 构造了一个整体截面」，p.11 的具体公式在原 PDF 中因字形缺失（$\mathfrak{c}$、$\mathfrak{g}$ 显示为空白）不可直接引用，须回 PDF 核对。

## 相关卡

- [Chevalley 态射](../concepts/chevalley-morphism.md)
- [正则中心化子（centralisateur régulier $J$）](../concepts/regular-centralizer.md)

## 出处（印刷页）

- §1.2 La section de Kostant / p.10（`工程文件/work/pages/p010.txt:L27-L28`）
  > En fait, Kostant a construit une section globale qu’on va maintenant rappeler.
- §2.1 Le centralisateur régulier / p.32（`工程文件/work/pages/p032.txt:L41-L42`）
  > Nous appelons J le centralisateur régulier. On peut en fait prendre comme définition J := ǫ∗ I où ǫ est la section de Kostant de 1.2.

> 说明：据原书 §1.2（p.10–12）与 §2.1（p.32） 重写；术语按工程 glossary.tsv；引文由 pages/p010.txt 逐字抽取（NFC 规范化、换行压平）。
