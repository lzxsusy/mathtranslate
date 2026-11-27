# 反常层的卷积 $\star$

> `satake17/concept/convolution` · 轨道 E · 卷积与对称幺半 · 状态 dev

> **先自测**：为什么 $\star$ 不能直接取层的张量积，而必须先沿 $L^+G$-torsor 下降再紧支前推？

## 一句话

仿射 Grassmann 簇上两个 $L^+G$-等变复形沿图 (10.4) 先取外积、再沿 $L^+G$-torsor 下降、最后紧支前推所得的双线性运算；它给 $\mathrm{Sat}_G$ 一个幺半结构，单位是 $IC_{e_0}$，而定理 10.7 保证反常性在 $\star$ 下保持。

## 定义

设 $A_1,A_2$ 是 $\mathrm{Gr}_G$ 上的 $L^+G$-等变复形。取右 $L^+G$-torsor $p,q$ 与乘法 $m$ 组成的图 $\mathrm{Gr}_G\times\mathrm{Gr}_G\xleftarrow{p}LG\times\mathrm{Gr}_G\xrightarrow{q}LG\times^{L^+G}\mathrm{Gr}_G\xrightarrow{m}\mathrm{Gr}_G$：定理 10.5 断言存在唯一 $A_1\,\widetilde{\boxtimes}\,A_2\in D^b(LG\times^{L^+G}\mathrm{Gr}_G)$ 使 $p^*(A_1\boxtimes A_2)\cong q^*(A_1\widetilde{\boxtimes}A_2)$，其中 $\boxtimes$ 是外积 $\mathcal K\boxtimes\mathcal L=(\pi_X^*\mathcal K)\otimes^L(\pi_Y^*\mathcal L)$。卷积定义为 $A_1\star A_2:=m_!(A_1\widetilde{\boxtimes}A_2)$，它对 $L^+G$ 等变。

**记号**：$\star\colon D_{L^+G}(\mathrm{Gr}_G)\times D_{L^+G}(\mathrm{Gr}_G)\to D_{L^+G}(\mathrm{Gr}_G)$；在 $\mathrm{Sat}_G$ 上同一记号表示限制，单位对象 $1=IC_{e_0}$。

## 要点（为什么需要它）

1. 外积 $\boxtimes$ 只落在积 $\mathrm{Gr}_G\times\mathrm{Gr}_G$ 上；要沿 $p$（右 $L^+G$-torsor）下降才得到 $LG\times^{L^+G}\mathrm{Gr}_G$ 上的 $\widetilde{\boxtimes}$，定理 10.5 的唯一性断言就是全部技术内容。
2. 最后一步必须用紧支前推 $m_!$ 而不是 $m_*$：只有这样结果才仍是 $L^+G$-等变的；定理 10.7 进一步断言反常性在 $\star$ 下保持。
3. 这条卷积与双 coset 空间 $K\backslash G/K$ 上「总是存在」的卷积同源，先验只给结合性、不给交换性；交换性要留到 §11 用融合积证明。
4. 单位对象是 $IC_{e_0}$（最小余特征标处），$\omega(1)\cong\mathbb{C}$ 是 §12 把 $(\mathrm{Sat}_G,\star)$ 送进 Tannaka 重构的输入。
5. 分解定理给出非典范同构 $H^\bullet(A_1\star A_2)\cong H^\bullet(A_1)\otimes H^\bullet(A_2)$，这正是几何 Satake 中张量积一侧的来源。

## 核心公式

$$
A_1\star A_2:=m_!\bigl(A_1\,\widetilde{\boxtimes}\,A_2\bigr)\mathrm{Gr}_G\times\mathrm{Gr}_G\xleftarrow{\ p\ }LG\times\mathrm{Gr}_G\xrightarrow{\ q\ }LG\times^{L^+G}\mathrm{Gr}_G\xrightarrow{\ m\ }\mathrm{Gr}_GH^\bullet(A_1\star A_2)\cong H^\bullet(A_1)\otimes H^\bullet(A_2)
$$

$$
\mathrm{Gr}_G\times\mathrm{Gr}_G\xleftarrow{\ p\ }LG\times\mathrm{Gr}_G\xrightarrow{\ q\ }LG\times^{L^+G}\mathrm{Gr}_G\xrightarrow{\ m\ }\mathrm{Gr}_G
$$

$$
H^\bullet(A_1\star A_2)\cong H^\bullet(A_1)\otimes H^\bullet(A_2)
$$

## 定理与证明（或缺口）

### 反常性在卷积下保持（定理 10.7）

若 $A_1,A_2$ 反常，则 $A_1\star A_2$ 反常。

> 证明状态：**cited**。原文只陈述、不证明；来源是 Richarz 的讲义 §§1–2.2（§10 开篇即说明今天的材料取自此），本讲未展开。

出处：`A p.28`

## 常见误解

- $\star$ 不是层的张量积：缺了沿 $L^+G$-torsor 的下降就不再是 $L^+G$-等变的，只做外积得到的是 $\mathrm{Gr}_G\times\mathrm{Gr}_G$ 上的对象。
- 底本 p.28 定理 10.5 把目标范畴印作 $D^b(LG\times^{L^+G}\mathrm{Gr}_G$（括号残缺），按图 (10.4) 补全；引原文时照残缺排印，不要据此改写定义。
- 这里用 $m_!$ 而非 $m_*$：两者在有奇点时不相等，混用会破坏「卷积保持反常层」这条定理的前提。

## 相关卡

[Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md) · [几何 Satake 定理](../concepts/geometric-satake.md) · [融合积](../concepts/fusion-product.md) · [分解空间](../concepts/factorization-space.md)

## 出处（印刷页）

- A p.28–30（A p.28）

> 说明：据底本 §10（pp.28–30）定义 10.6、定理 10.5 与 10.7、图 (10.4) 改写；「下降—紧支前推」的解释与残缺记号的补全为本卡补证（B 级），原文未逐句展开。
