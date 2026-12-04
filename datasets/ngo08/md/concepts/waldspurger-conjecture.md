# Waldspurger 猜想

> `ngo08/concept/waldspurger-conjecture` · 轨道 §8.8 · 状态 dev

> **先自测**：两个配对群 $G_1$、$G_2$ 的稳定轨道积分在对应点处是否相等？这是猜想还是已证结论？

## 一句话

Waldspurger 的非标准基本引理（原文编号 1.12.7）：配对群 $G_1$、$G_2$ 在对应点 $a_1$、$a_2$ 处的稳定轨道积分相等。这是 Waldspurger 提出的猜想。本文在 §8.8 中由“两个分次反常层的简化在 $\mathcal A^{\mathrm{ani}}$ 上同构”（定理 8.8.2）把它作为推论导出（8.8.7）；卡片仍按猜想处理，推导路径与条件见 theorems 的 gap_note。

## 定义

设 $(G_1,G_2)$ 为 1.12.5 意义下的配对群，$a_i\in\mathfrak c(F_v)$ 为对应的正则半单点，$1_{G_i}$ 为 $\mathfrak g_i(\mathcal O_v)$ 的特征函数，$dt_v$ 为 $J_{a_i}(F_v)$ 的 Haar 测度。Waldspurger 猜想（原文写作 Théorème 1.12.7）断言 $SO_{a_1}(1_{G_1},dt_v)=SO_{a_2}(1_{G_2},dt_v)$。原文紧接着说明：此等式由 Waldspurger 猜想，他称之为“非标准基本引理”。

**记号**：$SO_{a_i}$：稳定轨道积分；$1_{G_i}$：$\mathfrak g_i(\mathcal O_v)$ 的特征函数；$\mathcal A^{\mathrm{ani}}$：各向异性开集；$\mathcal K_i$：$\bigoplus_n{}^pH^n(f_{i,*}^{\mathrm{ani}}\overline{\mathbb Q}_\ell)_{\mathrm{st}}$ 的分次反常层

## 要点

1. 猜想的内容（1.12.7）：$SO_{a_1}(1_{G_1},dt_v)=SO_{a_2}(1_{G_2},dt_v)$，两边是不同群上的稳定轨道积分，无内窥数据参与；这是 Waldspurger 用来从普通基本引理推出扭基本引理的“非标准”补充。
2. 身份：这是猜想，不是定理。原文在 1.12.7 之后立即写明“Cet égalité a été conjecturée par Waldspurger qui l'appelle le lemme fondamental non standard”（p.27）；本文把它作为待证目标，最终在 §8.8 给出证明路线。
3. 定理 8.8.2（本文的定理，不是猜想）：$\mathcal K_1$ 与 $\mathcal K_2$ 的简化在 $\mathcal A^{\mathrm{ani}}$ 上同构；证明沿 6.4.3 的步骤：在 $\mathcal A^\diamondsuit$ 上用 Chebotarev 比较迹，再用支撑定理 7.6.6 延拓到 $\mathcal A^{\mathrm{good}}$。
4. 8.8.5：对 $a\in\mathcal A^\diamondsuit$，$[\mathcal M_{i,a}/\mathcal P_i]$ 是有限群 $A_i$ 的分类空间，故 $\mathrm{tr}(\sigma_{k'},\mathcal K_{i,a})=\sharp P_i^0(k)$；由 4.16.1 的 $\mathcal P^0_1\to\mathcal P^0_2$ 同源得 $\sharp P_1^0(k)=\sharp P_2^0(k)$，这是 8.8.2 的关键一步。
5. 8.8.7：由 8.8.2 与“整体-局部”原则推出非标准引理；8.8.8 逆向使用整体-局部原则，把 $\mathcal A^{\mathrm{good}}$ 上的同构延拓为 $\mathcal A^{\mathrm{ani}}$ 上的同构。

## 核心公式

$$
SO_{a_1}(1_{G_1},dt_v)=SO_{a_2}(1_{G_2},dt_v)
$$

$$
\mathcal K_i=\bigoplus_n{}^pH^n(f_{i,*}^{\mathrm{ani}}\overline{\mathbb Q}_\ell)_{\mathrm{st}}
$$

$$
\mathrm{tr}(\sigma_{k'},\mathcal K_{i,a})=\sharp P_i^0(k)\quad(a\in\mathcal A^\diamondsuit)
$$

## 定理与证明（或缺口）

### 1.12.7（Waldspurger 猜想；原文编号 Théorème 1.12.7）

（猜想，非本文已证的定理）设 $(G_1,G_2)$ 为配对群，$a_1,a_2$ 为对应的正则半单点。则 $SO_{a_1}(1_{G_1},dt_v)=SO_{a_2}(1_{G_2},dt_v)$。原文注明此等式由 Waldspurger 猜想并称为非标准基本引理（p.27）。

> 证明状态：**sketch**。本文 §8.8 给出证明路线：由定理 8.8.2（$\mathcal K_1,\mathcal K_2$ 的简化在 $\mathcal A^{\mathrm{ani}}$ 上同构）经 8.8.6–8.8.7 推出。8.8.2 的证明依赖支撑定理 7.6.6 与 6.4.3 的论证，文中只述要点，未逐条展开；卡片按猜想标记，不写成定理。

出处：`§1.12 / 原书 p.27；§8.8 / 原书 p.186–187`

### 8.8.2

存在 $\mathcal A^{\mathrm{ani}}$ 上分次反常层之间的同构 $\mathcal K_1^{\mathrm{ani}}\cong\mathcal K_2^{\mathrm{ani}}$（即 $\mathcal K_1$、$\mathcal K_2$ 的 simplifications 同构）。

> 证明状态：**sketch**。证明步骤见 8.8.3–8.8.8：$\mathcal A^\diamondsuit$ 上的迹比较（Chebotarev + 8.8.5）、支撑定理 7.6.6 延拓、整体-局部。作者说明与 6.4.3 的证明同构（“En procédant comme dans la démonstration du théorème 6.4.3”），细节未在 §8.8 重写。

出处：`§8.8 / 原书 p.186`

## 常见误解

- 这是猜想，不能当作本文默认的定理引用：原文虽把它编为「Théorème 1.12.7」，但紧接的一句明确说这是 Waldspurger 的猜想；本卡按猜想标记（p.27）。
- 不要与 Langlands–Shelstad 猜想（1.11.1，$\kappa$-轨道积分 vs 内窥群的稳定轨道积分）混同：1.12.7 是两个配对群的稳定轨道积分相等，没有内窥群 $H$、没有 $\kappa$、没有 $q^{r^G_H}$ 因子（p.23 vs p.27）。
- 等式两边是 $1_{G_i}$（$\mathfrak g_i(\mathcal O_v)$ 的特征函数），不是任意试验函数；对一般试验函数 $f_i$ 的版本需要另作转移；1.12.7 只处理 $\mathfrak g_i(\mathcal O_v)$ 的特征函数（p.27）。
- 8.8.2 的同构只在 $\mathcal A^{\mathrm{ani}}$ 上；若 $\mathcal A^{\mathrm{ani}}=\varnothing$（如 $\deg D\le 2g$）它不提供任何信息。非空性需 $\mathcal A^\diamondsuit\neq\varnothing$（中心不含分裂环面且 $\deg D>2g$，见 6.1 与 4.6.1），不能默认成立（p.111、p.186–187）。

## 相关卡

- [内窥群](../concepts/endoscopic-group.md)
- [配对群](../concepts/pairing-group.md)

## 出处（印刷页）

- §1.12 Le lemme fondamental non standard / p.27（`工程文件/work/pages/p027.txt:L5-L6`）
  > Théorème 1.12.7. — On a l'égalité suivante entre les intégrales orbitales stables
- §1.12 Le lemme fondamental non standard / p.27（`工程文件/work/pages/p027.txt:L9-L10`）
  > Cet égalité a été conjecturée par Waldspurger qui l'appelle le lemme fondamental non standard.
- §8.8 Conjecture de Waldspurger / p.186（`工程文件/work/pages/p186.txt:L20-L21`）
  > Il existe un isomorphisme entre les simplifications des faisceaux pervers gradués sur Aani
- §8.8 Conjecture de Waldspurger / p.187（`工程文件/work/pages/p187.txt:L18-L19`）
  > En procédant comme dans 8.6, on en déduit le lemme fondamental non standard conjecturé par Waldspurger 1.12.7.

> 说明：据原书 §1.12（p.24–27）与 §8.8（p.186–187）重写；Waldspurger 猜想的身份按原文 p.27 的说明标注，未写成无条件定理。术语按工程 glossary.tsv（lemme fondamental non standard→非标准基本引理，faisceau pervers gradué→分次反常层）。
