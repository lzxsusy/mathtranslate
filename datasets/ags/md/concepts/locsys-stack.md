---
id: ags/concept/locsys-stack
type: concept
track: G
---

# 局部系统叠$\mathrm{LocSys}_G$

> 把$X$上带联络的$G$-丛的模空间实现为导出叠$\mathrm{LocSys}_G(X)=\mathrm{Maps}(X_{\mathrm{dR}},\mathrm{pt}/G)$：它是拟紧QCA代数叠、拟光滑但不光滑，其切复形与奇点叠可由de Rham上同调直接算出。

**问题**：为什么局部系统的模叠要用$X_{\mathrm{dR}}$而非$X$来定义？它作为叠的光滑性、切复形与奇点叠分别是什么？

## 定义

设$X$是连通光滑射影曲线，$G$是仿射代数群。对仿射DG概形$S$，置
$$\mathrm{LocSys}_G(X)(S):=\mathrm{Maps}(S\times X_{\mathrm{dR}},\mathrm{pt}/G),$$
即$S\times X_{\mathrm{dR}}$到分类叠$\mathrm{pt}/G$的映射空间；它参数化$X$上带联络的$G$-丛，即$G$-局部系统。自然投影$X\to X_{\mathrm{dR}}$给出遗忘映射
$$\mathrm{LocSys}_G(X)\to\mathrm{Bun}_G(X).$$
$X$为光滑射影曲线时，$\mathrm{LocSys}_G$是拟紧、QCA、局部几乎有限型的代数叠（10.4.3）。

*记号*：$\mathrm{pt}/G$是$G$的分类叠；$X_{\mathrm{dR}}$是$X$的de Rham预叠；$\mathfrak{g}_{\mathcal{P}}$、$\mathfrak{g}^*_{\mathcal{P}}$是$G$-丛$\mathcal{P}$的伴随丛及其对偶；$\mathrm{LocSys}_G^{\mathrm{R.S.}}$是$x$处至多一阶极点的局部系统叠；$\mathrm{Arth}_G:=\mathrm{Sing}(\mathrm{LocSys}_G)$。

## 要点

- 与$\mathrm{Bun}_G(X)=\mathrm{Maps}(S\times X,\mathrm{pt}/G)$不同，$\mathrm{LocSys}_G$用$X_{\mathrm{dR}}$替换$X$：多出的无穷小方向使切复形带一个$[1]$的平移，因此$\mathrm{LocSys}_G$只是拟光滑而非光滑，这正是需要$\mathrm{IndCoh}$与奇异支撑的几何根源。
- $\mathrm{LocSys}_G$是拟紧、QCA、局部几乎有限型的代数叠（10.4.3），但底本明确指出它不光滑；光滑性只对$\mathrm{Bun}_G$成立（引理10.4.2）。
- 拟光滑性由余切复形刻画：对任意$S$-点，$T^*(\mathrm{LocSys}_G)|_S=\Gamma(S\times X_{\mathrm{dR}},\mathfrak{g}^*_{\mathcal{P}})[1]$位于上同调次数$\geq -1$（命题10.4.5）；对偶地$T(\mathrm{LocSys}_G)|_S=\Gamma(S\times X_{\mathrm{dR}},\mathfrak{g}_{\mathcal{P}})[1]$（10.9）。
- 奇点叠有显式描述：$\mathrm{Maps}(S,\mathrm{Sing}(\mathrm{LocSys}_G))$是三元组$(\mathcal{P},\nabla,A)$，其中$(\mathcal{P},\nabla)$是$S$-点局部系统而$A\in H^0(\Gamma(S\times X_{\mathrm{dR}},\mathfrak{g}^*_{\mathcal{P}}))$（推论10.4.7）；AG把它记作$\mathrm{Arth}_G$（10.4.8）。
- 为使叠拟紧可控，AG引入$x$处至多一阶极点的局部系统叠$\mathrm{LocSys}_G^{\mathrm{R.S.}}=\mathrm{LocSys}_G(X;X-x)\times_{\mathrm{Polar}(G,x)}\mathrm{Polar}^{\leq 1}(G,x)$（10.6.2）；它一般非拟紧（$G$幂幺除外），但有$\iota(\mathrm{LocSys}_G)$的拟紧QCA Zariski邻域可用（10.6.4）。

## 关键公式

- $\mathrm{LocSys}_G(X)(S)=\mathrm{Maps}(S\times X_{\mathrm{dR}},\mathrm{pt}/G)$
- $\mathrm{LocSys}_G(X)\to\mathrm{Bun}_G(X)$
- $T^*(\mathrm{LocSys}_G)|_S=\Gamma(S\times X_{\mathrm{dR}},\mathfrak{g}^*_{\mathcal{P}})[1]$
- $T(\mathrm{LocSys}_G)|_S=\Gamma(S\times X_{\mathrm{dR}},\mathfrak{g}_{\mathcal{P}})[1]$
- $\mathrm{Maps}(S,\mathrm{Sing}(\mathrm{LocSys}_G))=\{(\mathcal{P},\nabla,A)\mid A\in H^0(\Gamma(S\times X_{\mathrm{dR}},\mathfrak{g}^*_{\mathcal{P}}))\}$

## 定理与证明

### 命题10.4.5（拟光滑性）（引用）

设$X$是光滑完全连通曲线。则叠$\mathrm{LocSys}_G$拟光滑。


> 缺口：底本由(10.3)的余切空间描述直接推出；完整计算需§10.3的pro-余切形式化，此处只引结论。

*出处*：arXiv:1201.6343v4, Proposition 10.4.5（p.96）

### 推论10.4.7（奇点叠的描述）（要点（有缺口））

对经典仿射概形$S$，$\mathrm{Maps}(S,\mathrm{Sing}(\mathrm{LocSys}_G))$等同于三元组$(\mathcal{P},\nabla,A)$，其中$(\mathcal{P},\nabla)\in\mathrm{Maps}(S,\mathrm{LocSys}_G)$，$A\in H^0(\Gamma(S\times X_{\mathrm{dR}},\mathfrak{g}^*_{\mathcal{P}}))$。


> 缺口：证明用$\mathrm{Sing}(\mathrm{LocSys}_G)=\mathrm{Spec}_{\mathrm{LocSys}_G}(\mathrm{Sym}(T(\mathrm{LocSys}_G[1])))$与Serre对偶；本卡不复述$\mathrm{Sym}$在导出叠上的构造细节。

*出处*：arXiv:1201.6343v4, Corollary 10.4.7（p.97）


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），10.4，p.96，`源码/sections/s10-locsys.tex:L246-L293`
  > We will show that BunG is a smooth classical stack. We will also show that LocSysG is quasi-smooth, and compute the corresponding classical stack Sing(LocSysG).

## 制作说明

定义取§10.1.1（p.92）；拟光滑与切复形取命题10.4.5（p.96–97）；奇点叠取推论10.4.7（p.97）；R.S.叠取10.6.2（p.101）。原书用$\check G$记对偶群，本卡按本集规范写作$G^\vee$（此卡未出现）。

## 关联

- `ags/concept/singular-support`
- `ags/concept/global-nilpotent-cone`
- `ags/concept/categorical-langlands-conjecture`
