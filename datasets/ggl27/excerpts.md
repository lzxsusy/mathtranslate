# 27 · 关键段落精译（4 段）

> 说明：页码用 PDF 页序（`[p.4]` 对应 `txt/27/p004.txt`），与卡片 `sources.pages` 一致；括注的「印刷页」是页脚数字。
> 译文按原意重写，公式照抄；术语按仓库既有译名（纳姆极点、Nahm 极点边界条件、指数根）。

[p.4] 在 $\mathbb R^4_+$ 上取坐标 $x_1,x_2,x_3,y$（$y>0$），定向使 $\varepsilon_{1234}=1$，并令 $y=x_4$。Kapustin–Witten 方程是
$$F-\varphi\wedge\varphi+\star d_A\varphi=0,\qquad d_A\star\varphi=0,$$
写成坐标形式即 $F_{ij}-[\varphi_i,\varphi_j]+\varepsilon_{ijkl}D_k\varphi_l=0$ 与 $D_i\varphi_i=0$。这组方程有一个简单的精确解：$A=0$，$\varphi=\sum_{a=1}^{3}t_a\,dx_a/y$；把它代回去，$F=0$、$\varphi\wedge\varphi$ 与 $\star d_A\varphi$ 的 $1/y^2$ 项相消，剩下的正是纳姆方程，而 $t_a$ 须满足 $[t_1,t_2]=t_3$ 及循环。若 $\rho:\mathfrak{su}(2)\to\mathfrak g$ 是同态、$t_a=\rho(\sigma_a)$，这个解就叫纳姆极点；反过来，任给满足 (1.5) 的三元组都能构造这样的解，这就是纳姆极点与 $\mathfrak{su}(2)$ 三元组对应的来源。当 $G=SU(N)$ 时，$\rho$ 是主嵌入（Kostant 意义）当且仅当 $N$ 维表示在 $\rho(\mathfrak{su}(2))$ 下不可约；等价地，$t_a$ 的任意非零复线性组合都是正则元，而 $t_1+it_2$ 是正则幂零元。若 $\rho$ 不是主嵌入，边界上的奇异结构会退化，§2.4 将看到此时必须对交换子部分单独补充边界条件。（印刷页 3）

[p.9] 方程 (2.10)–(2.11) 构成一参数族的椭圆微分方程，在 $t=1$ 时回到 (1.7)。设 $(A,\varphi)$ 是 $t=1$ 的解，则作用量 $I=0$；而 (2.12) 把 $I$ 与 Pontryagin 项联系起来：在 $\partial M=\varnothing$ 时，加权平方和等于 $I$ 加上 $\frac{t-t^{-1}}{4(t+t^{-1})}\int\varepsilon^{ijkl}\mathrm{Tr}\,F_{ij}F_{kl}$。这一族的重要性在于：对每个 $t$ 方程都是椭圆的，因此可以把 $t$ 当作形变参数；而 $t=1$ 是唯一使 Pontryagin 项系数为零、平方和恰好等于作用量的点。若 $p_1(E)\neq0$，可选 $t$ 使这一项的系数为负，与平方和的符号矛盾，故 $p_1(E)=0$。进一步，解对所有 $t$ 都存在，当且仅当复联络 $A+i\varphi$ 平坦（$F=0$）且 $d_A\star\varphi=0$；这样的解与 $\pi_1(M)\to G_{\mathbb C}$ 的半稳定表示一一对应，后者是 Corlette 定理的内容。（印刷页 8）

[p.18] 把全部 indicial roots 连同重数相加，和为 $0$：这是因为相应的矩阵无迹，可作为计算的一个校验。现在可以精确叙述 Nahm 极点边界条件了。在 regular 情形（$\rho$ 是 principal，或分解中最小的 $j_\sigma$ 等于 $1$），$-1<\lambda<1$ 中没有 indicial root；因此下面两种说法等价：(1) 解的首项是纳姆极点，其余各项比 $1/y$ 更不奇异；(2) 解的首项是纳姆极点，其余各项当 $y\to0$ 时趋于 $0$。等价性的理由正是 $(-1,0]$ 中无根——比 $1/y$ 更不奇异的项只能取非负幂次。若分解中出现 $j_\sigma<1$，则必须出现 $j_\sigma=0$，此时还要对交换子部分单独提条件，得到 strict Nahm 极点边界条件；若同时出现 $j_\sigma=1/2$，则必须额外禁止 $\lambda=-1/2$ 的模，否则边界条件不足以固定解。（印刷页 17）

[p.44] 定义 5.1：称权 $\lambda_0$ 对线性化 KW 算子 $L$ 是椭圆的，若法算子
$$N(L):s^{\lambda_0+1/2}H^1_0(\mathbb R^n_+)\longrightarrow s^{\lambda_0-1/2}L^2(\mathbb R^n_+)$$
可逆。命题 5.2 说：若 $\lambda_0$ 是椭圆权，则 $L:y^{\lambda_0+1/2}H^1_0(M)\to y^{\lambda_0-1/2}L^2(M)$ 是 Fredholm 算子；当分解中没有 $j_\sigma=0$ 时，最大负 indicial root 是 $-1$、最小正根是 $1$，于是任意 $\lambda_0\in(-1,1)$ 都是椭圆权，而且椭圆性在每个不含 indicial root 的极大区间上保持不变。反过来，若 $\lambda_0$ 本身是 indicial root，则可以用截断函数 $y^{\lambda_0}\chi$ 造出 Weyl 序列，算子不可能 Fredholm。直观地说，权落在两根之间时，解在 $y=0$ 附近既不会增长到不可控制，也不会衰减得让算子失去闭值域；这正是后面用加权空间做 Fredholm 理论、进而证明非线性解 polyhomogeneous 的起点。（印刷页 43）
