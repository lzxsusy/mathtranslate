# 乘积公式（formule produit）

> `ngo08/concept/product-formula` · 轨道 §4.13 · 状态 dev

> **先自测**：$\mathcal M_a$ 是整体对象，$\mathcal M_v(a)$ 是圆盘上的局部对象；能否用「局部解 $+$ 整体 torsor」精确重建 $\mathcal M_a$，并把整体的非紧性全部收进 $\mathcal P_a$？

## 一句话

乘积公式把整体 Hitchin 纤维写成局部仿射 Springer 纤维的扭积：$\zeta:\prod_{v\notin U}\mathcal M_v(a)\wedge^{\prod_v\mathcal P_v(J_a)}\mathcal P_a\to\mathcal M_a$。据 [55, thm 4.6]，它在 $\bar k$-点范畴上是等价：局部 Higgs 对加上整体 $\mathcal P_a$-torsor（即胶合数据）拼出整体 Higgs 对。$a$ 各向异性时，商掉 $\prod_v\mathcal P_v^{\mathrm{red}}(J_a)$ 得到固有 Deligne–Mumford 叠，且 $\zeta$ 是同胚——这是第 7 章支撑定理把整体问题化到局部的桥。

## 定义

设 $a\in\mathcal A(\bar k)$，$U=a^{-1}(\mathfrak c_D^{rs})\subset\bar X$ 是 $a$ 正则的点集。扭积 $\prod_{v\notin U}\mathcal M_v(a)\wedge^{\prod_v\mathcal P_v(J_a)}\mathcal P_a$ 定义为 $\big(\prod_{v\notin U}\mathcal M_v(a)\big)\times\mathcal P_a$ 商去 $\prod_v\mathcal P_v(J_a)$ 的对角作用（$\mathcal P_v(J_a)$ 经 §3.3 的 $\theta$ 作用在 $\mathcal M_v(a)$ 上）。乘积公式断言存在态射 $\zeta$ 到 $\mathcal M_a$：把局部截面 $(E_v,\varphi_v)_{v\notin U}$ 与整体 $\mathcal P_a$-torsor（等价于一个整体 Higgs 对 $(E,\varphi)$ 的胶合数据）拼成 $(E,\varphi)$。

**记号**：$\mathcal M_v(a)$ 为仿射 Springer 纤维（§3.2）；$\mathcal P_v(J_a)=J_a(F_v)/J_a(\mathcal O_v)$；$\mathcal P_a$ 为 $J_a$-torsor 的 Picard 群胚（§4.3）；$\mathcal M_v^{\mathrm{red}}(a)$ 为约化；$\wedge$ 表示扭积。

## 要点

1. 构造的方向：局部数据 $(E_v,\varphi_v)$ 给出 $\prod_v\mathcal M_v(a)$ 的一点，整体胶合数据给出 $\mathcal P_a$-torsor；两者商去 $\prod_v\mathcal P_v(J_a)$ 后唯一确定整体 $(E,\varphi)$。
2. 等价性来自 [55, thm 4.6]，且只在 $\bar k$-点范畴上成立；它不是概形同构，也不是叠同构——这正是 4.13 需要小心陈述的原因。
3. $a$ 各向异性（$\pi_0(\mathcal P_a)$ 有限）时，$(\prod_v\mathcal M_v^{\mathrm{red}}(a)\times\mathcal P_a)/\prod_v\mathcal P_v^{\mathrm{red}}(J_a)$ 是固有 Deligne–Mumford 叠，且 $\zeta$ 诱导同胚（Prop 4.13.1）：固有性来自 $\mathcal P_a$ 的有限性。
4. $U$ 之外才出现局部因子：$v\in U$ 时 $a$ 在 $v$ 处正则，$\mathcal M_v(a)$ 是单点（Kostant 截面），故乘积只需对 $v\notin U$ 取。
5. 与 $\delta$ 的关系：扭积中被商掉的 $\prod_v\mathcal P_v(J_a)$ 的「仿射部分」维数正是 $\delta_a$（4.9），故乘积公式把 $\delta_a$ 解释为胶合的自由度。
6. 第 7 章支撑定理的证明把 $\mathcal M_a$ 的支集问题化到各向异性部分 $\mathcal A^{\mathrm{ani}}$；乘积公式是其中的「局部 $\to$ 整体」桥（第 7 章导言明言它隐含在支撑定理的证明中）。

## 核心公式

\zeta:\prod_{v\notin U}\mathcal M_v(a)\wedge^{\prod_v\mathcal P_v(J_a)}\mathcal P_a\longrightarrow\mathcal M_a

\Big(\prod_{v}\mathcal M_v^{\mathrm{red}}(a)\times\mathcal P_a\Big)\Big/\prod_{v}\mathcal P_v^{\mathrm{red}}(J_a)\ \text{是固有 DM 叠}

\mathcal P_v(J_a)=J_a(F_v)/J_a(\mathcal O_v),\qquad U=a^{-1}(\mathfrak c_D^{rs})

## 定理与证明（或缺口）

### [55, théorème 4.6]

$\zeta$ 在 $\bar k$-点范畴上是等价：整体 Higgs 对与「局部 Higgs 对族 $+$ 整体 $\mathcal P_a$-torsor」的扭积互为逆。

> 证明状态：**cited**。引自 [55, thm 4.6]；原书在 4.13 只引用并说明记号对应（[55] 的 $\mathcal M^{\bullet}_{v,a}$ 即本文 $\mathcal M_v(a)$）。

出处：`§4.13，原书 p.86`

### Proposition 4.13.1

设 $a\in\mathcal A^{\mathrm{ani}}(\bar k)$。则 $\big(\prod_v\mathcal M_v^{\mathrm{red}}(a)\times\mathcal P_a\big)\big/\prod_v\mathcal P_v^{\mathrm{red}}(J_a)$ 是固有 Deligne–Mumford 叠，且 $\zeta$ 诱导的态射到 $\mathcal M_a$ 是同胚。

> 证明状态：**sketch**。由 [55, thm 4.6] 的等价与各向异性时 $\pi_0(\mathcal P_a)$ 有限（Lemme 6.1.1 的前身）推出固有性；本卡只记陈述。

出处：`§4.13，原书 p.87`

## 常见误解

- $\wedge$ 是扭积（twisted product），不是纤维积：$\mathcal P_a$ 通过 $\theta$ 作用在局部因子上，写成 $\prod\mathcal M_v(a)\times_{\mathcal P_a}$ 会丢掉这个作用。
- 等价只在 $\bar k$-点范畴上；在 $k$-点上还要处理 Galois 作用与 $\mathcal P_a$ 的 torsor 结构，不能把 $\zeta$ 当成 $k$-态射的同构。
- 固有 DM 性需要 $a$ 各向异性（$\pi_0(\mathcal P_a)$ 有限）；对一般 $a$，扭积只是 ind-代数叠，$\mathcal M_v(a)$ 也还不是有限型。
- $\mathcal M_v(a)$ 是 ind-概形，必须取 $\mathrm{red}$ 才是有限型；$\mathcal P_v(J_a)$ 与其约化 $\mathcal P_v^{\mathrm{red}}(J_a)$ 作用不同，商错一个会改变 $\delta_a$ 的计数。

## 相关卡

- [点数计数](../concepts/point-counting.md)

## 出处（印刷页）

- §4.13 乘积公式 / p.86（`工程文件/work/pages/p086.txt:L12-L14`）
  > Nous allons à présent rappeler le lien entre les fibres de Hitchin et les fibres de Springer affines qui en sont des analogues locaux.
- §4.13 与 [55, th. 4.6] 的对照 / p.86（`工程文件/work/pages/p086.txt:L28-L29`）
  > D’après le théorème 4.6 de [55], ce morphisme induit une équivalence sur la catégorie des k̄-points.

> 说明：依据工程 pages/p086.txt–p087.txt（BOOK PAGE 86–87）与 §4.13 译文；页码取 pages 文件的 BOOK PAGE，与 SCHEMA §3 B 表所列 96–102 属不同版次编页。
