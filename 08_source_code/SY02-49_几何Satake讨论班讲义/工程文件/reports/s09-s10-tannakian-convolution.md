# s09–s10 报告：Tannakian 范畴（pp.25–27）与卷积 / 几何 Satake 范畴（pp.28–30）

- 文件：`源码/sections/s09-tannakian-friend.tex`（1640 汉字，142 行）、`源码/sections/s10-convolution.tex`（874 汉字，189 行），合计 2514 汉字。
- 页锚：s09 → 25/26/27；s10 → 28/29/30（p.28 页首即 §10 标题，故 §9 的页锚止于 27，pp.25–30 每页恰好一次）。

## ① 论证要点

### §9 Tannakian 范畴：是敌是友？（10 月 27 日，Yuri）

1. **用例子把几何 Satake 范畴认成 Tannakian 范畴（例 9.1–9.2）。** 讲者开门见山：几何 Satake 定理给出 $\mathrm{P}_{G(\mathcal O_K)}(\Gr_G)\simeq\Rep(G^\vee)$，对偶群通常另有一套定义，而 Tannaka 重构正好解释了「为什么」。两个算例把纤维函子的自同构群直接算出来：分次向量空间上 $\omega(V_\bullet)=\bigoplus_n V_n$，由 $R[n]=(R[1])^{\otimes n}$ 得 $\Aut_R(\omega)=R^\times$，故 $\Aut(\omega)=\mathbb G_m$，$\lambda$ 在 $V_n$ 上按 $\lambda^n$ 作用；Hodge 结构上 $\omega$ 是遗忘函子，条件 $\overline{V^{p,q}}=V^{q,p}$ 迫使 $\lambda\in\mathbb C^\times$ 作用为 $v\mapsto\lambda^{-p}\overline\lambda^{-q}v$，自同构群即 $\Res_{\mathbb C/\mathbb R}\mathbb G_m=\mathbb S$。一般机制：同态 $G\to G'$ 给出 $\Rep(G')\to\Rep(G)$，故每个余特征标 $\chi:\mathbb G_m\to G$ 都给出给 $G$-表示赋分次的函子。

2. **中性 Tannakian 范畴的一般框架与「重构出的群」（例 9.3–9.5）。** 拓扑群的连续表示范畴给出代数包络 $\Gamma^{\mathrm{alg}}$；对 $X\in\mathcal C$，$\langle X\rangle_\otimes$ 上纤维函子的自同构群是 $\overline{\operatorname{im}\rho}$；记 $\ul{\Aut}_{\mathcal C}(\omega)=\pi_1^{\mathrm{Tan}}(\mathcal C)$。连通拓扑空间的局部系统给出 $\Loc_X\cong\Rep(\pi_1(X,x))\cong\Rep(\pi_1(X,x)^{\mathrm{alg}})$，且 $\pi_1^{\mathrm{Tan}}(\langle L\rangle_\otimes)$ 是单值表示的 Zariski 闭包。

3. **几何叠的 Tannaka 对偶（定理 9.6）与非交换几何（定义 9.7）。** 定义 $\Spec\mathcal C:\mathrm{Ring}\to\mathrm{Grpd}$，$R\mapsto\Hom^\otimes(\mathcal C,\mathrm{Mod}_R)$；Lurie 的定理说「合理的」$X$（拟紧、对角线仿射）满足 $X=\Spec\QCoh(X)$，证明用 Tannakian 方法。于是「拟凝聚层如何映到通常的模范畴」完全决定了 $X$，这正通向后文的定义：非交换概形 = 稳定 $\infty$-范畴，并可谈「非交换动机」。

4. **关键定理 9.8（Lie–Kolchin 论证）。** 特征 $0$ 上连通的仿射群概形 $G$，$\Rep_k(G)$ 半单当且仅当 $G$ 约化。证明拆成三条引理：9.9 可设 $k$ 代数闭（半单性在纯量扩张下不变）；9.10 半单 Lie 代数的有限维表示半单；9.11 闭正规子群 $N\triangleleft G$ 上的限制仍半单（取非零单 $N$-子模 $Y$，用 $G$-平移求和）。正方向：$G=Z\cdot G'$（环面乘半单导群），$X$ 先按 $Z$ 分解为 $G'$-稳定直和，再用 $G'$ 半单。反方向：取忠实表示 $V$，由 9.11，$V$ 作为单能根 $N$ 的模半单，故是单 $N$-模之和；Lie–Kolchin 使每个单 $N$-模一维，故 $N$ 有不动向量、$V$ 是平凡 $N$-表示，$V$ 忠实迫使 $N$ 平凡，于是 $G$ 约化。收尾以 Gabriel–Kuhn–Popesco 说明每个（余完备、有投射生成元的）Abel 范畴都是模范畴的局部化。

### §10 卷积与几何 Satake 范畴（11 月 3 日，Richard W.）

1. **用射流群逼近环路群（定义 10.1–命题 10.3）。** $G_i(R)=G(R[t]/(t^{i+1}))$，作为 fpqc 层 $\varprojlim_i G_i\cong L^+G$，$L^+G$ 在 $\Gr_G$ 上的作用通过 $G_i$ 分解，轨道空间 $\mathcal O_i$ 满足 $(\Gr_G)_{\mathrm{red}}=\varinjlim_i\mathcal O_i$。于是把等变反常层范畴写成 $\Sat_G=\mathrm P_{L^+G}(\Gr_G)=\varinjlim_i\mathrm P_{L^+G}(\mathcal O_i)$，这是 Abel 的 $\Ql$-线性范畴（命题 10.3）——先有范畴，再在它上面造卷积。

2. **卷积的三步构造（(10.4)、定理 10.5、定义 10.6、定理 10.7）。** 对 $K\le G$，$D_K(G/K)$ 的卷积来自图 $G/K\times G/K\xleftarrow{p}G\times G/K\xrightarrow{q}G\times^KG/K\xrightarrow{m}G/K$，其中 $p,q$ 是右 $G$-torsor。外积 $\mathcal K\boxtimes\mathcal M=(\pi_X^*\mathcal K)\otimes^L(\pi_Y^*\mathcal M)$ 只在积上，需要沿 $q$ 下降：定理 10.5 断言存在唯一 $A_1\widetilde\boxtimes A_2\in D^b(LG\times^{L^+G}\Gr_G)$ 使 $p^*(A_1\boxtimes A_2)\cong q^*(A_1\widetilde\boxtimes A_2)$；再令 $A_1\star A_2:=m_!(A_1\widetilde\boxtimes A_2)$。定理 10.7：反常性在 $\star$ 下保持；分解定理给出非典范同构 $H^*(A_1\star A_2)\cong H^*(A_1)\otimes H^*(A_2)$。

3. **整体化：Beilinson–Drinfeld Grassmann 簇（定义 10.8–10.10、(10.9)）。** 相对有效 Cartier 除子的模空间 $\Sigma=\coprod_{n\ge0}X^n/S_n$；$\mathcal G r(G,X)$ 表示 $R\mapsto\{(D,\mathcal F,\beta)\}$，$\beta:\mathcal F|_{X_R\setminus D}\cong\mathcal F_0|_{X_R\setminus D}$；沿 $D$ 形式完备化得 $\widehat D=\Spec\widehat{\mathcal O}_{X,D}$、$\widehat D^0=\widehat D\setminus D$，整体环路群 $\mathcal LG$、$\mathcal L^+G$ 用 $G(\widehat D^0)$、$G(\widehat D)$ 定义。

4. **整体卷积与整体图（命题 10.12–(10.14)）。** 关键在于 (10.9) 的等同把 $X$ 等同于 $\Sigma$ 的一个连通分支，从而 $\mathcal LG_x\cong LG$、$\mathcal L^+G_x\cong L^+G$、$\mathcal G r_x\cong\Gr_G$——「$\mathcal G r_G$ 是 $\Gr_G$ 的整体版本」由此严格化。$D_1,D_2\mapsto D_1\cup D_2$ 使 $\Sigma$ 成幺半群；$j$ 重卷积 Grassmann 簇 $\widetilde{\mathcal G r}_j$ 配乘法映射 $m_j$ 与交换方块，$\mathcal L^+G$ 按 $(D_i,g\cdot\mathcal F_i,g\beta_ig^{-1})$ 作用，$\widehat{\mathcal LG}_j$ 再加上沿 $\widehat D_i$ 的粘接同构 $\sigma_i$，拼成整体图 $\mathcal G r\xleftarrow{p_j}\widehat{\mathcal LG}_j\xrightarrow{q_j}\widetilde{\mathcal G r}_j\xrightarrow{m_j}\mathcal G r$；同样得到 $\mathrm P_{\mathcal L^+G}(\mathcal G r_X)$ 上的卷积，取 $j=2$ 并在点 $x$ 上工作即还原 (10.4)。

## ② 新增术语表

| 英文 | 译名 | 说明 |
| --- | --- | --- |
| algebraic hull | 代数壳 | 与 glossary 的 algebraic envelope「代数包络」并列，原文两词并用 |
| GrVect | 分次向量空间范畴 | 原文记号，正文保留不译 |
| restriction of scalars $\Res_{\mathbb C/\mathbb R}\mathbb G_m$ | 纯量限制 | Weil 限制；记作 $\mathbb S$ |
| monodromy representation | 单值表示 | |
| Tannaka reconstruction | Tannaka 重构 | glossary 已收 |
| geometric stack | 几何叠 | |
| noncommutative motive | 非交换动机 | 原文加引号，译文保留引号 |
| jet group | 射流群 | glossary 冻结 |
| orbit space | 轨道空间 | |
| $H$-equivariant perverse sheaf | $H$-等变反常层 | |
| moduli space of relative effective Cartier divisors | 相对有效 Cartier 除子的模空间 | 记作 $\Sigma$ |
| global loop group / global positive loop group | 整体环路群 / 整体正环路群 | $\mathcal LG$ / $\mathcal L^+G$ |
| formal completion along $D$ | 沿 $D$ 的形式完备化 | glossary 已收 formal completion |
| $j$-fold convolution Grassmannian | $j$ 重卷积 Grassmann 簇 | $\widetilde{\mathcal G r}_j$ |
| full subcategory | 满子范畴 | |
| monoid | 幺半群 | |

## ③ 底本笔误

| # | 页 | 位置 | 原文 | 判断与处理 |
| --- | --- | --- | --- | --- |
| 1 | 26 | 例 9.3 | $\Rep_k(G)$ 是中性 Tannakian 范畴 | 本段定义的群是拓扑群 $\Gamma$，此处应为 $\Rep_k(\Gamma)$；**已订正**（同页拼写见 #2） |
| 2 | 26 | 例 9.3 之后（例 9.4 之前） | 「netural Tannakian category」 | neutral 之误；译作「中性」，**已登记**（Q16 闭环） |
| 3 | 26 | 例 9.4 | $\rho:\Gamma GL(V)$（箭头丢失） | 应为 $\rho:\Gamma\to GL(V)$；**已补箭头** |
| 4 | 27 | 引理 9.9 证明 | $\mathcal U(G)\otimes\bar k=\mathcal U(G_{\bar k})$ | 应为 $\mathcal U(\mathfrak g)\otimes\bar k=\mathcal U(\mathfrak g_{\bar k})$；**已订正** |
| 5 | 27 | 引理 9.9 证明 | 「$\overline X=\Ind_{k'}^{k}X'$，且 $X=\Res_{k}^{k'}X'$」 | 诱导/限制的下标方向与左侧对象自相矛盾（$\overline X$ 是 $\bar k$ 上的表示，$X$ 是 $k$ 上的）；**照原文排印并登记**（不另加脚注） |
| 6 | 27 | 引理 9.11 证明 | 「... $G$-stable subspace of $X$ ... Thus, $X$ is a sum ...」 | 同一段在 $V$ 与 $X$ 之间混用记号；**统一作 $V$** |
| 7 | 27 | 定理 9.8 证明末 | 「so $G$ is semisimple」 | 由单能根 $N$ 平凡只能推出 $G$ 约化，而定理的结论是约化；**照原文排印 + `\yizhuw`**（说明见 ④） |
| 8 | 28 | 定义 10.1 | $R\mapsto G(R[t]/(t^{n+1})$ | 下标 $n$ 与 $i$ 不一致、缺右括号；**作 $G(R[t]/(t^{i+1}))$** |
| 9 | 28 | 定义 10.1 后 | 「$K$-equivatiant derived category」 | equivariant 之误；译作「等变」 |
| 10 | 28 | 定理 10.7 前 | $\mathrm P_{L^+G}(\mathcal G r_{X\times\Sigma},X),*)$ | 下标与括号残缺；**整理为 $\mathrm P_{L^+G}(\mathcal G r_{X\times\Sigma,X},*)$ + `\yizhuw`** |
| 11 | 29 | (10.9) | $\coprod_{n\ge1}X^n/S_n$ | 应含 $n=0$ 的空除子，否则 $\Sigma$ 无幺元、命题 10.12 不成立；**改作 $n\ge0$** |
| 12 | 29 | 定义 10.13 函子 | $\{(D_i,\mathcal F_i,B_i)\}$ | 应为 $\beta_i$（同条下三个 bullet 均作 $\beta_i$）；**已订正** |
| 13 | 29 | 定义 10.13 乘法映射 | $\bigl(\bigcup_i D_i,\mathcal F_k,\dots\bigr)$ | 下标 $k$ 无定义，应为 $\mathcal F_j$；**已订正** |

## ④ 译注清单

- `\ofn`（原文脚注，共 5 处）：s09 四处——脚注 29（今天 $\Vect$ 恒指有限维）、30（或 $\mathbb Q$ 上、$\mathbb Z$-模上）、31（$X$ 不连通时用 $\pi_{\le1}$，且无论如何要先选基点）、32（另几条次要条件）；s10 一处——脚注 33（torsor 大致等同于主 $G$-丛）。
- `\yizhuw`（无外部依据，共 2 处）：s09 定理 9.8 证明末（原文「$G$ 半单」应为「$G$ 约化」）；s10 定理 10.7 前的满子范畴记号（底本残缺，按上下文整理）。
- `\yizhu`（有来源）：0 处。本节所涉术语与史实（Tannaka 重构、Lurie 的 Tannaka 对偶、Beilinson–Drinfeld Grassmann 簇）均已在 glossary 冻结或在正文自足，未另设带来源的译注，遵「宁少勿多」。

## ⑤ 存疑

**0 条。** 原 Q16（p.26「netural」）已闭环：按 neutral 译作「中性」，并登记于 ③-2。其余各处或据页面图与上下文订正（③-1、3、4、6、8、12、13），或照原文排印并加译注（③-7、10），或照原文排印并登记（③-5）——均已在报告中给出判断依据，无遗留待核项。Q17 属 p.33（§11 之后），不涉本节。

## ⑥ 自检结果

```
$ python 工程文件/tools/check_section.py s09 s10
[s09] OK (no ! errors)
[s10] OK (no ! errors)
```

- 编译：每节单独成篇 3 页，无 error、无 undefined control sequence；两节均已按页面图逐页目检（标题、页边页锚、脚注、编号、三张 tikz-cd 图、(10.4)/(10.9)/(10.14) 三个公式号）。
- 编号：`\numthm` 共 23 处（s09：9.1–9.12；s10：10.1–10.13），均紧贴 `\begin{...}`，`\label` 紧随 `\begin`；无手写编号、无 `\ref` 失配。
- 公式：s10 三个带号公式 (10.4)、(10.9)、(10.14)；交换图三处用 tikz-cd（图 (10.4)、定义 10.13 的方块、整体图 (10.14)），标签含冒号/括号处用 `"{...}"` 整体加花括号保护。
- 页锚：25、26、27、28、29、30 各一次；无 `\srcpageinl`（两节内无句中断页）。
- **字数说明（供主控校准）：** 底本 §9 约 1545 个英文词、§10 约 1089 个英文词（文本层统计，含公式乱码）；译文 1640 + 874 = 2514 汉字，约 1.0 汉字/词（§9）与 0.8 汉字/词（§10），密度偏低是因为这两节公式与行间展示极密。按底本 5.5 页、每页 450–650 汉字（lead 校准值）折算，2500–3600 汉字即为完整全译的合理区间。已逐段核对页面图与文本层：§9 的 Tannaka 重构讨论（例 9.1–9.5、Lurie 一段、定理 9.8 全证明）与 §10 的卷积图说明（(10.4)、定理 10.5、定义 10.13 与 (10.14) 及其后的 $p_j,q_j$ 说明）均无漏段、无合并、无略证。
