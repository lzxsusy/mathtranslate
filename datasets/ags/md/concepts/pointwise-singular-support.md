---
id: ags/concept/pointwise-singular-support
type: concept
track: E
---

# 奇异支撑的逐点刻画：增强纤维与$\mathrm{Sym}(H^1(T_z(Z)))$

> 命题 6.2.2 把$\mathcal{F}\in\mathrm{IndCoh}_Y(Z)$这件事化归为逐点计算：对每个几何点$z$，增强纤维$i_z^{\mathrm{enh},!}(\mathcal{F})$的上同调是分次$\mathrm{Sym}(H^1(T_z(Z)))$-模，$\mathcal{F}$属于$\mathrm{IndCoh}_Y(Z)$当且仅当这些模的支撑都落在$Y$在该点的纤维内。这给出了奇异支撑的「纤维方向」定义。

**问题**：能不能不借助$\mathrm{Sing}(Z)$上的整体几何、只用每个点的切空间上同调来判定$\mathcal{F}\in\mathrm{IndCoh}_Y(Z)$？需要保留多少信息才够？

## 定义

对几何点$i_z:\mathrm{Spec}(k')\to Z$，增强纤维函子$i_z^{\mathrm{enh},!}:\mathrm{IndCoh}(Z)\to T_z(Z)[-1]\text{-}\mathrm{mod}$把$\mathcal{F}$送到一个$T_z(Z)[-1]$-模，其上同调$H^{\bullet}\bigl(i_z^{\mathrm{enh},!}(\mathcal{F})\bigr)$是分次$\mathrm{Sym}(H^1(T_z(Z)))$-模（生成元在次数 2）。命题 6.2.2：$\mathcal{F}\in\mathrm{IndCoh}_Y(Z)$当且仅当对每个几何点$z$，$\mathrm{supp}_{\mathrm{Sym}(H^1(T_z(Z)))}\bigl(H^{\bullet}(i_z^{\mathrm{enh},!}(\mathcal{F}))\bigr)\subset Y_{\{z\}}$。

*记号*：$i_z^{\mathrm{enh},!}$（增强纤维）、$T_z(Z)[-1]\text{-}\mathrm{mod}$、$\mathrm{supp}_{\mathrm{Sym}(H^1(T_z(Z)))}$、$Y_{\{z\}}:=Y\times_Z\{z\}$、$\mathrm{Sing}(Z)_{\{z\}}\simeq\mathrm{Spec}(\mathrm{Sym}(H^1(T_z(Z))))$。

## 要点

- 逐点判据：$\mathcal{F}$属于$\mathrm{IndCoh}_Y(Z)$可以完全逐点检验——对每个几何点$z$，把增强纤维的上同调看成分次$\mathrm{Sym}(H^1(T_z(Z)))$-模，其支撑必须落在$Y_{\{z\}}$内。
- 上界与下界：引理 6.1.3 已经给出上界，即$\mathrm{SingSupp}(\mathcal{F})\cap\mathrm{Sing}(Z)_{\{z\}}$总包含$H^{\bullet}(i_z^{\mathrm{enh},!}(\mathcal{F}))$的支撑，且当$\mathcal{F}\in\mathrm{IndCoh}(Z)_{\{z\}}$时取等号；命题 6.2.2 补的是反方向。
- 证明手法：把$Y$化到由一个齐次元$a$截出（$\deg a=2n$），考察$\Xi\circ\Psi(\mathcal{F})\to\mathcal{F}$的锥$\mathrm{Loc}_a(\mathcal{F})$；若$a$在$\mathcal{F}$上诱导同构$\mathcal{F}\to\mathcal{F}[2n]$，锥的支撑就落在零点轨迹上——这是把「支撑包含」翻译成「算子可逆性」的标准操作。
- 凝聚情形：当$\mathcal{F}\in\mathrm{Coh}(Z)$且$z\in Z(k)$时包含是等号（命题 6.2.5）；一般情形只能得到$\mathrm{SingSupp}(\mathcal{F})=\overline{Y'}$（注 6.2.6），闭包不能去掉。
- 与 Koszul 对偶的配合：§6.3 把$i_z^{\mathrm{enh},!}$与$i_{z,\mathcal{V}}^!$比较（引理 6.3.3），把逐点计算搬进$\mathrm{Sym}(V[-2])\text{-}\mathrm{mod}$里做（(6.6) 与命题 6.3.5），从而把「逐点」与「整体完全交」两条路线接上。
- 引理 6.2.3：若对每个几何点都有$i_z^!(\mathcal{F})=0$，则$\mathcal{F}=0$——逐点判据在极端情形下也不丢失对象。

## 关键公式

- $$i_z^{\mathrm{enh},!}:\mathrm{IndCoh}(Z)\to T_z(Z)[-1]\text{-}\mathrm{mod}.$$
- $$\mathrm{supp}_{\mathrm{Sym}(H^1(T_z(Z)))}\Bigl(H^{\bullet}\bigl(i_z^{\mathrm{enh},!}(\mathcal{F})\bigr)\Bigr)\subset Y_{\{z\}}\subset\mathrm{Sing}(Z)_{\{z\}}.$$
- $$\mathrm{SingSupp}(\mathcal{F})\cap\mathrm{Sing}(Z)_{\{z\}}\supset\mathrm{supp}_{\mathrm{Sym}(H^1(T_z(Z)))}\bigl(H^{\bullet}(i_z^{\mathrm{enh},!}(\mathcal{F}))\bigr).$$

## 定理与证明

### 命题 6.2.2（引用）

设$Y\subset\mathrm{Sing}(Z)$是锥状 Zariski 闭子集。$\mathcal{F}\in\mathrm{IndCoh}_Y(Z)$当且仅当对每个几何点$i_z:\mathrm{Spec}(k')\to Z$，有$\mathrm{supp}_{\mathrm{Sym}(H^1(T_z(Z)))}\bigl(H^{\bullet}(i_z^{\mathrm{enh},!}(\mathcal{F}))\bigr)\subset Y_{\{z\}}$。


*出处*：命题 6.2.2，p.55–56

### 引理 6.1.3（引用）

(a) $\mathrm{SingSupp}(\mathcal{F})\cap\mathrm{Sing}(Z)_{\{z\}}\supset\mathrm{supp}\bigl(H^{\bullet}(i_z^{\mathrm{enh},!}(\mathcal{F}))\bigr)$；(b) 若$\mathcal{F}\in\mathrm{IndCoh}(Z)_{\{z\}}$则取等号。


*出处*：引理 6.1.3，p.54


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§6.2，p.55-56，`源码/sections/s06-pointwise.tex:L108-L122`
  > The next assertion describes the singular support of an arbitrary object F ∈ IndCoh(Z) in terms of its !-fibers.

## 制作说明

据底本§6.2（p.55–56）与译本 s06-pointwise.tex:L108-L175 改写；quote 中的「!-fibers」为底本连字「!-ﬁbers」的去连字写法；status=dev。

## 关联

- `ags/concept/singular-support`
- `ags/concept/t-structure-on-indcoh`
- `ags/concept/koszul-duality-gci`
- `ags/deriv/action-of-commutative-algebra`
