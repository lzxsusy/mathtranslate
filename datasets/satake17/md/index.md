# Sandvik BunG 讲义（satake17）资料卡索引

共 38 张：概念卡 29 张、推导卡 4 张。


## 轨道 A · 经典 Satake 与 Bruhat–Tits 树


**概念卡**

- [Bruhat–Tits 树](concepts/bruhat-tits-tree.md) —— 顶点是 $K^2$ 中格的相似类，两顶点按指数差 $1$ 连边，所得图是 $(q+1)$-正则树；$SL_2$ 在其上作用，距离 $n$ 的平均算子 $T_n$ 给出经典 Satake 定理。
- [Hecke 算子与经典 Satake 定理](concepts/hecke-operator.md) —— 在 Bruhat–Tits 树的顶点函数上，$T_n$ 取距离 $n$ 处的平均；诸 $T_n$ 两两交换并生成同构于 $SL_2$ 表示环的代数，这是经典 Satake 定理，也是几何 Satake 的去范畴化前身。
- [$K^2$ 中的格与主除子定理](concepts/lattice-in-k2.md) —— 格是满足满秩条件的 $O_K$-子模，等价于取 $K$-基生成的 $O_K$-span；主除子定理说任两格可用同一组基配上两个素元幂次相互过渡，这是 Bruhat–Tits 树加边与双陪集分类的线性代数基础。

## 轨道 B · 仿射 Grassmann 簇


**概念卡**

- [仿射 Grassmann 簇](concepts/affine-grassmannian.md) —— $Gr_G=LG/L^+G=G(K)/G(O)$ 是格的模空间：$GL_n$ 时就是 $K^n$ 中的满秩格，一般 $G$ 是圆盘上在穿孔处平凡化的 $G$-丛。它是 ind-射影 ind-概形，按支配余权分层为 Schubert 胞腔。
- [Beilinson–Drinfeld Grassmann 簇](concepts/bd-grassmannian.md) —— BD Grassmann 簇把一点的修改整体化：它参数化除子 $D$、$G$-丛 $F$ 与远离 $D$ 的平凡化 $\beta$；纤维在 $x\in X$ 处回到 $Gr_G$，除子空间 $\Sigma$ 的并运算给出整体卷积。
- [ind-射影 ind-概形](concepts/ind-projective.md) —— ind-概形是一族按闭浸入相容的概形之余极限；每个成员都射影时称 ind-射影。仿射 Grassmann 簇正是如此：$Gr_{GL_n}=\bigcup Gr^{\ell,a}$ 用 Grassmann 簇逼近，而 $Gr_{GL_1}\cong\mathbb Z$ 是最简例子。
- [Schubert 胞腔与维数公式 $\langle2\rho,\mu\rangle$](concepts/schubert-cell.md) —— 支配余权 $\mu$ 对应的 $Gr_\mu=G(O)\cdot t^\mu$ 是光滑局部闭子簇，维数 $\langle2\rho,\mu\rangle$，闭包为射影的 $Gr_{\le\mu}$；胞腔奇偶由 $2\rho$ 配对给出，对应 $\pi_0(Gr_G)=\pi_1(G)$。
- [一致化定理（Beauville–Laszlo）](concepts/uniformization.md) —— $L_XG\backslash LG/L^+G\cong\mathrm{Bun}_G(X)$：曲线上的 $G$-丛由远离一点的平凡化与该点附近的修改唯一决定。它把局部数据 $Gr_G$ 与整体模叠接起来，是几何 Satake 作用于几何 Langlands 的通道。

## 轨道 C · 反常层、导出范畴与分解定理


**概念卡**

- [反常分解定理](concepts/decomposition-theorem.md) —— 紧合映射的相交复形直像在导出范畴中分裂成反常上同调复形的直和，且每项按目标的分层分解为相交复形的直和；它是「几何起源的层都半单」的 no-go 定理，也是几何 Satake 中卷积直和分解的来源。
- [相交上同调与相交复形](concepts/intersection-cohomology.md) —— 分层伪流形上按「允许链」定义的（上）同调：$p$-允许链构成相交复形 $I^pC_ullet$，其（超）上同调即相交上同调；层论上由相交复形 $IC(Y,L)$ 给出，修正 Poincaré 对偶并分类 $P(X)$ 的单对象。
- [反常层](concepts/perverse-sheaf.md) —— 奇异空间上取代局部系统的对象：分层上各记一个局部系统、层间延拓由反常度控制；它是 $D^b(X)$ 上反常 t-结构的心，有限长度且单对象是相交复形，Verdier 对偶保持它。
- [半小映射](concepts/semismall.md) —— 满足 $\dim X\times_Y X=\dim X$ 的紧合映射：纤维「不够胖」，使常值层直像移位后成为反常层，分解定理简化为相关层的直和。Springer 消解与爆破都是其例。
- [Springer 消解与 Steinberg 簇](concepts/springer-resolution.md) —— 把余切丛 $T^*G/B$ 投影到幂零锥 $\mathcal N$ 的紧合消解；其直像（Springer 层）按 $W$ 的不可约表示分解，$\mathrm{End}\cong\mathbb Q[W]$，把 Weyl 群的表示实现为消解纤维的上同调。
- [t-结构与心](concepts/t-structure.md) —— 三角范畴的一对全子范畴，把「复形的正/负部分」形式化；其交是 abelian 的心。反常 t-结构把标准 t-结构逐层平移 $-d_\lambda$，心即反常层，使奇异簇上的导出范畴重获同调代数。

## 轨道 D · Tannakian 重构


**概念卡**

- [代数包络](concepts/algebraic-envelope.md) —— 拓扑群 $\Gamma$ 的连续表示范畴是中性 Tannakian 范畴，故等价于某个代数群的表示范畴；这个代数群称 $\Gamma$ 的代数包络，是各表示像的 Zariski 闭包沿所有表示取极限的产物。
- [约化 $\iff$ 表示范畴半单](concepts/reductive-iff-semisimple.md) —— 特征 $0$ 上连通的仿射群概形 $G$ 约化当且仅当 $\Rep_k(G)$ 半单。正方向靠环面乘半单导群的分解，反方向用单能根与 Lie–Kolchin；它是几何 Satake 收尾时判定 $\widetilde G$ 约化的依据。
- [中性 Tannakian 范畴](concepts/tannakian-category.md) —— 带纤维函子的刚性 abelian 张量范畴：Tannaka 重构断言它等价于某个代数群的有限维表示范畴，且该群就是纤维函子的张量自同构群。这是几何 Satake 中 $G^\vee$ 的「来源」。

**推导卡**

- [用 Tannaka 重构认出 $G^\vee$](derivations/tannaka-recover-g.md) —— 从 $\mathrm{Sat}_G$ 的中性 Tannakian 结构与纤维函子 $\omega=H^\bullet$ 出发，经 Tannaka 重构得 $\widetilde G=\mathrm{Aut}^\otimes(\omega)$，再用半单性、张量生成元、Borel–环面塔与 MV 定理把它逐条认成 Langlands 对偶 $G^\vee$。

## 轨道 E · 卷积与对称幺半


**概念卡**

- [反常层的卷积 $\star$](concepts/convolution.md) —— 仿射 Grassmann 簇上两个 $L^+G$-等变复形沿图 (10.4) 先取外积、再沿 $L^+G$-torsor 下降、最后紧支前推所得的双线性运算；它给 $\mathrm{Sat}_G$ 一个幺半结构，单位是 $IC_{e_0}$，而定理 10.7 保证反常性在 $\star$ 下保持。
- [分解空间](concepts/factorization-space.md) —— 曲线 $X$ 上一族定义在 $X^I$ 上的 ind-概形，配以对满射 $J\twoheadrightarrow I$ 的典范同构，公理地表达「重复一点只算一次」与「无交并等于逐点乘积」；Beilinson–Drinfeld Grassmann 簇是基本例子。
- [融合积](concepts/fusion-product.md) —— 把 $X^I$ 上「坐标两两不同」处的外积沿对角线中间延拓、再拉回并移位 $[-k+1]$ 得到的 $I$ 重积；定理 11.6 给结合与交换约束，故 $\mathrm{Sat}_X$ 对称幺半。
- [泛局部无环（ULA）层](concepts/ula.md) —— 相对 $f\colon T\to S$ 的泛局部无环复形，是对任意基变换都保持「局部无环」的层论条件；命题 11.4 用它把「开集上反常」升级为「整体反常且为中间延拓」。

## 轨道 O · 总览与主定理


**概念卡**

- [几何 Satake 定理](concepts/geometric-satake.md) —— 约化群 $G$ 的仿射 Grassmann 簇上 $G(O)$-等变反常层范畴，在卷积下对称幺半，并经纤维函子 $H^\bullet$ 等价于对偶群 $G^\vee$ 的有限维表示范畴。
- [Langlands 对偶群](concepts/langlands-dual-group.md) —— 对偶群先由环面与根系数据对偶地定义，$G$ 与 $G^\vee$ 通常不同构；几何 Satake 把它变成可构造的对象：$\mathrm{Sat}_G$ 的纤维函子自同构群就是 $G^\vee$，对偶两次回到 $G$。
- [Satake 范畴 $\mathrm{Sat}_G$](concepts/satake-category.md) —— $G(O)$-等变反常层构成的阿贝尔范畴 $\mathrm{Sat}_G$ 在卷积下对称幺半，经纤维函子 $H^\bullet$ 等价于 $G^\vee$ 的有限维表示；卷积由 Hecke 图定义，分解定理保证 $H^\bullet$ 是张量函子。
