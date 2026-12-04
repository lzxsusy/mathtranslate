# 非标准基本引理

> `ngo08/concept/nonstandard-fundamental-lemma` · 轨道 §1.12 · 状态 dev

> **先自测**：当两个群并不互为内窥、只是根数据在 $\mathbb{Q}$ 上同源时，它们的稳定轨道积分之间还有什么关系？

## 一句话

非标准基本引理断言：若两个分裂约化群的根数据在 $\mathbb{Q}$ 上同源（配对群），则在好素数处它们单位球特征函数的稳定轨道积分相等。Waldspurger 猜想它，并证明「普通基本引理 $+$ 非标准引理 $\Rightarrow$ 扭基本引理」。

## 定义

设 $G_1,G_2$ 为 $k$ 上分裂约化群，带钉住与根数据 $(X^{*}(T_i),X_{*}(T_i),\Phi_i,\Phi_i^{\vee},\Delta_i)$。若存在互相对偶的同构 $\psi^{*}:X^{*}(T_2)\otimes\mathbb{Q}\to X^{*}(T_1)\otimes\mathbb{Q}$ 与 $\psi_{*}:X_{*}(T_1)\otimes\mathbb{Q}\to X_{*}(T_2)\otimes\mathbb{Q}$，把 $\mathbb{Q}\alpha_2$ 的直线集双射到 $\mathbb{Q}\alpha_1$ 的直线集、单根直线到单根直线，且 $\psi_{*}$ 对余根有同样性质，则称根数据同源；此时 $\psi$ 诱导 $W_1\cong W_2$。取 $\mathrm{Out}_{12}$-主丛 $\rho_{12}$ 扭出拟分裂形式 $G_1,G_2$，称配对群。对好素数 $p$，有典范同构 $\mathfrak{t}_1\cong\mathfrak{t}_2$ 与相容的 $\nu:\mathfrak{c}_{G_1}\cong\mathfrak{c}_{G_2}$（引理 1.12.6）；Théorème 1.12.7 断言 $SO_{a_1}(1_{G_1},dt_v)=SO_{a_2}(1_{G_2},dt_v)$。

**记号**：$G_1,G_2$：配对群；$\psi^{*},\psi_{*}$：根数据同源；$a_i\in\mathfrak{c}_{G_i}(\mathcal{O}_v)$：对应的稳定类；$1_{G_i}$：$\mathfrak{g}_i(\mathcal{O}_v)$ 在 $\mathfrak{g}_i(F_v)$ 中的特征函数。

## 要点

1. 「同源」只要求 $\mathbb{Q}$-直线层面的一致，不要求根与余根的长度相同：$B_n$ 与 $C_n$、$G_2$、$F_4$ 都是例子（例 1.12.3，Langlands 对偶群）。
2. 例 1.12.2：有同一伴随群的两个半单群的根数据同源（它们互相同源）。
3. 好素数条件（p.26）保证 $\nu$ 与测度的搬运不引入额外因子；坏素数处 1.12.7 未必成立。
4. 1.12.7 的两个积分都取单位球特征函数，且测度经 $\nu$ 搬运后相同；不是对任意 $f$ 的陈述。
5. Waldspurger 在 [79] 证明：普通基本引理 1.11.1 与非标准引理合起来蕴含扭基本引理——这是它被称为「非标准」的原因。
6. 本文在 §8.8（p.186–187）用支撑定理 7.6.6 比较两族的 Hitchin 纤维化，推出 1.12.7。

## 核心公式

$$
SO_{a_1}(1_{G_1},dt_v)=SO_{a_2}(1_{G_2},dt_v)
$$

$$
\psi^{*}:X^{*}(T_2)\otimes\mathbb{Q}\xrightarrow{\ \sim\ }X^{*}(T_1)\otimes\mathbb{Q},\qquad \mathbb{Q}\alpha_2\mapsto\mathbb{Q}\alpha_1
$$

$$
\nu:\mathfrak{c}_{G_1}\xrightarrow{\ \sim\ }\mathfrak{c}_{G_2}\quad(\text{好素数 }p)
$$

## 定理与证明（或缺口）

### Définition 1.12.1

根数据的同源是互相对偶的 $\psi^{*},\psi_{*}$，在 $\mathbb{Q}$ 上把根（余根）直线集与单根（单余根）直线集对应起来。

> 证明状态：**none**。这是定义，无证明。

出处：`§1.12 / 原书 p.25`

### Théorème 1.12.7

对配对群 $G_1,G_2$ 与对应的稳定类 $a_1,a_2$，有 $SO_{a_1}(1_{G_1},dt_v)=SO_{a_2}(1_{G_2},dt_v)$。


出处：`§1.12 / 原书 p.27，证明见 p.186–187`

## 常见误解

- 「非标准」不是「非交换」或「非 Archimedes」：它指不经过内窥数据的另一种比较——根数据同源而非内窥对应。
- 同源是 $\mathbb{Q}$-系数层面的，不是整系数同构；因此两群的整结构需要 $\rho_{12}$ 扭变后才能比较。
- 1.12.7 两边的 $SO$ 分别住 $G_1$、$G_2$ 上，不是同一个群上的两个测度；不要把它读成 $1.11.1$ 的 $H=G$ 特例。
- 好素数的条件针对 $\psi^{*}$ 的指数（如 $|X_{*}(T_1)/(X_{*}(T_1)\cap X_{*}(T_2))|$ 的素因子），不同配对群的条件不同，不能一律取 $p>h$。

## 相关卡

- [Langlands–Shelstad 猜想](../concepts/langlands-shelstad-conjecture.md)

## 出处（印刷页）

- §1.12 Le lemme fondamental non standard / p.27（`工程文件/work/pages/p027.txt:L9-L12`）
  > Cet égalité a été conjecturée par Waldspurger qui l’appelle le lemme fondamental non standard. Dans [79], il a démontré que la conjonction du lemme fondamental ordinaire 1.11.1 et du lemme non standard ci-dessus implique le lemme fondamental tordu.

> 说明：据原书 §1.12（p.24–27），证明见 §8.8（p.186–187） 重写；术语按工程 glossary.tsv；引文由 pages/p027.txt 逐字抽取（NFC 规范化、换行压平）。
