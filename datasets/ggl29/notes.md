# 第 29 篇 · 环路群上的反常层与 Langlands 对偶

- 作者：Victor Ginzburg（University of Chicago）
- arXiv:alg-geom/9511007v4（首版 1995-11-13；本稿 v4 2000-11-20，作者注明 "89 pages, several LaTeX errors fixed"）
- 页数：89（PDF 页 = 印刷页；p005 页脚印 5，p089 为参考文献末页）
- 卡片：概念 8 张、推导 3 张（`cards/concepts/`、`cards/derivations/`）

## 0 页码约定

本文所有 `p.N` 都指 **PDF 第 N 页**，也就是印刷页码（p001 是标题页，p005 页脚印 5，p089 是参考文献续页）。卡片 `sources.pages` 与 `anchor` 用同一套编号；只有引用外部文献时才用对方页码。

## 1 一句话

把环路 Grassmannian $\mathrm{Gr}=G(\mathbb{C}((z)))/G(\mathbb{C}[[z]])$ 上的 $G(O)$-轨道反常层做成张量范畴 $\mathbf{P}(\mathrm{Gr})$，证明它与 $\mathrm{Rep}(G^\vee)$ 等价（几何 Satake），再用 $T$-等变上同调的局部化把这条等价算实（$H^\bullet(\mathrm{Gr})$ 的原初元 $\mathrm{prim}\cong\mathfrak{a}=Z_{\mathfrak{g}^\vee}(n)$），于是得到三组推论：$IC_\lambda$ 上同调的分次就是主 $\mathfrak{sl}_2$ 的 $h$-分次、$\mathrm{Ext}^\bullet$ 与幂零锥上相干层的 Koszul 对偶、权重数的 $q$-模拟；最后用全局幂零簇 $\mathrm{Nilp}\subset T^*\mathrm{Bun}_G$ 的 Lagrange 性证明「Hecke 特征层 ⟶ 平坦 $G^\vee$-丛」，即几何 Langlands 对应的一侧。

## 2 文章骨架

| 节 | 页 | 一句话 |
|---|---|---|
| Introduction | 1–4 | 问题、几何 Langlands 的动机、主要结果一览、与 [BD]、[MV]、[LS] 等工作的关系 |
| §1 Main results | 5–23 | 全篇结论的汇总，几乎每条定理都在后文给了证明或证明梗概 |
| §1.1 | 5 | 对偶环面 $T^\vee=\mathrm{Hom}(\pi_1(T),\mathbb{C}^*)$、格的对偶、式 (1.1) $X^*(T^\vee)\cong X^*(T)$ |
| §1.2 | 5–9 | 无穷 Grassmannian 的定义、有限维逼近 $\mathrm{Gr}_i$、轨道分层、Iwasawa 分解、卷积 |
| §1.3 | 9 | $\mathbf{P}(\mathrm{Gr})$：$IC(O)$ 的直和生成的 Abel 子范畴，定理 1.3.1 |
| §1.4 | 9–10 | 几何 Satake：$\mathbf{P}(\mathrm{Gr})\simeq\mathrm{Rep}(G^\vee)$，用 [DM] 的 Tannaka 定理 |
| §1.5 | 10–14 | 局部/整体 Hecke 特征层、双陪集构造、定理 1.5.7、$L$-packet 猜想 |
| §1.6 | 14–15 | 主幂零、Jacobson–Morozov、$h$-分次，定理 1.6.3 |
| §1.7 | 15–18 | $H^\bullet(\Omega)$ 的 Hopf 结构、$\mathrm{prim}\cong\mathfrak{a}$（命题 1.7.2）、定理 1.7.6 |
| §1.8 | 18–19 | 主 $\mathfrak{sl}_2$ 分解 $\mathfrak{g}^\vee=\bigoplus\mathfrak{g}^\vee_i$、Kostant 数值恒等式、命题 1.8.1–1.8.2 |
| §1.9 | 19–20 | 积分公式 $\langle u,[O_\lambda]\rangle=\langle v_\lambda,\check u\cdot v_\lambda\rangle$ |
| §1.10 | 20–22 | $\mathrm{Ext}^\bullet(IC_\lambda,IC_\mu)$ 与 $\mathfrak{a}$-模、Koszul 对偶（命题 1.10.4） |
| §1.11 | 22–23 | 权重数的 $q$-模拟（定理 1.11.2）、与仿射 KL 多项式的关系；Iwahori 等变的猜想 |
| §2 | 23–29 | 定理 1.3.1 的证明：卷积分解（命题 2.2.1）、交换性、刚性（转置 $M^t=\sigma_*(DM)$）、$H^\bullet$ 的张量性 |
| §3 | 29–44 | 等变上同调的应用：$H^*_T$ 作为纤维函子、局部化、六边形公理，最后证 $G^*\cong G^\vee$（定理 3.8.1） |
| §4 | 44–51 | $H^\bullet(\mathrm{Gr})$ 与主幂零：定理 1.6.3 的证明、$\mathrm{prim}\to\mathfrak{g}^\vee$ 的单性、Kostant 限制同构 |
| §5 | 51–61 | 等变滤过与 $q$-模拟：典范滤过 $W_\bullet$ 等于 $h$-特征滤过（定理 5.2.1）、定理 1.11.2 的证明 |
| §6 | 61–77 | 模空间与 Hecke 算子：$\widehat{M}$ 的形式化、$\mathrm{Bun}_G$ 的双陪集实现、$\mathrm{Nilp}$ 的 Lagrange 性、定理 1.5.7 的证明梗概 |
| §7 Appendix A | 77–81 | 张量函子 $S:\mathrm{Rep}(G)\to\mathrm{Rep}(T)$ 与同态 $s:T\to G$ 的唯一性 |
| §8 Appendix B | 81–87 | 等变导出范畴与等变超上同调的若干等价构造（[BL] 的摘要） |
| References | 87–89 | 参考文献 |

## 3 主定理清单

| 编号 | 页 | 一句话 |
|---|---|---|
| 命题 1.2.2 | p.6 | $\mathrm{Gr}$ 是有限维射影簇 $\mathrm{Gr}_i$ 的递增并，每个 $\mathrm{Gr}_i$ 只含有限多个 $G(O)$-轨道 |
| 命题 1.2.4 | p.7 | $j:\mathrm{Gr}'\to\mathrm{Gr}$ 是 $LG$-等变同构，两种 Grassmannian 的轨道一一对应 |
| 定理 1.3.1 | p.9 | $\mathbf{P}(\mathrm{Gr})$ 在卷积下封闭，是半单刚性张量范畴，$H^\bullet$ 是正合忠实张量函子 |
| 定理 1.4.1 | p.10 | 张量等价 $\mathbf{P}(\mathrm{Gr})\simeq\mathrm{Rep}(G^\vee)$，$IC_\lambda\mapsto V_\lambda$，$H^\bullet\mapsto$ 遗忘函子 |
| 引理 1.5.1 | p.10 | $\mathbf{P}(\mathrm{Gr}_X)\simeq\mathbf{P}(\mathrm{Gr})$：局部与整体 Grassmannian 的范畴相同 |
| 定理 1.5.7 | p.13 | 局部 Hecke 特征层 + 不可约几何起源 + 特征簇含于 $\mathrm{Nilp}$ ⟹ 整体特征层，且对应唯一平坦 $G^\vee$-丛 |
| 定理 1.6.3 | p.15 | $H^\bullet(IC_\lambda)$ 的自然分次 = $V_\lambda$ 按 $h$ 特征值的分次 |
| 命题 1.7.2 | p.16 | 原初子空间与各向同性代数同构：$\mathrm{prim}\cong\mathfrak{a}=Z_{\mathfrak{g}^\vee}(n)$ |
| 定理 1.7.6 | p.18 | $u\in H^\bullet(\mathrm{Gr})$ 在 $H^\bullet(IC_\lambda)$ 上的作用 = $\check u\in U(\mathfrak{a})$ 在 $V_\lambda$ 上的作用 |
| 命题 1.8.1 | p.18 | 微小的 $V_{\mu_C}$ 由 $\mathfrak{a}$ 循环生成：$V_{\mu_C}=U(\mathfrak{a})\cdot v_{\mu_C}$ |
| 命题 1.8.2 | p.19 | $\dim V_\lambda^{\mathfrak{a}}=\dim V_\lambda(\mu_C)$，且权空间有与 $n$-幂零滤过相容的基 |
| 命题 1.9 | p.19 | $\langle u,[O_\lambda]\rangle=\langle v_\lambda,\check u\cdot v_\lambda\rangle$ |
| 定理 1.10.3 | p.20 | 同一连通分支的轨道：$\mathrm{Ext}^\bullet(IC_\lambda,IC_\mu)\to\mathrm{Hom}^\bullet_{\mathfrak{a}}(V_\lambda,V_\mu)$ 是同构 |
| 命题 1.10.4 | p.21 | $\mathrm{Ext}^\bullet_{D^b(\mathrm{Gr})}(IC_\lambda,IC_\mu)\simeq\mathrm{Hom}^\bullet_{\mathrm{Coh}(N)}(\mathcal{V}_\lambda,\mathcal{V}_\mu)$（Koszul 对偶） |
| 定理 1.11.2 | p.23 | $P_\mu(V_\lambda,q)=q^{\lambda(h)-\mu(h)}P_{\mu,\lambda}(q^2)$，$q=1$ 给 $\dim V_\lambda(\mu)=P_{\mu,\lambda}(1)$ |
| 命题 2.2.1 | p.25 | $IC_\lambda*IC_\mu\simeq\bigoplus_\nu m^\nu_{\lambda,\mu}IC_\nu$，重数为 $V_\lambda\otimes V_\mu$ 里 $V_\nu$ 的重数，无同调平移 |
| 命题 2.4.2 | p.28 | $\mathrm{Hom}(M,N)=M^t*N$ 是内 Hom，$\mathbf{P}(\mathrm{Gr})$ 刚性 |
| 命题 3.3.1 | p.32 | 任何连通 $K\subset L^+G$：$\mathbf{P}(\mathrm{Gr})$ 的每个对象有唯一 $K$-等变结构 |
| 命题 3.4.1 | p.33 | $H^*_T:\mathbf{P}(\mathrm{Gr})\to\mathrm{mod}^\bullet\text{-}\mathbb{C}[\mathfrak{t}]$ 是纤维函子（正合忠实张量、取值于投射模） |
| 定理 3.8.1 | p.37 | 由 Tannaka 得到的群 $G^*$ 同构于 $G^\vee$ |
| 命题 4.1.1 | p.45 | 存在唯一半单 $h\in\mathfrak{g}^\vee$ 使拓扑分次等于 $V^h$ |
| 命题 4.3.3 | p.47 | 任何非零 $a\in H^k(\mathrm{Gr})$ 在某个 $IC_\lambda$ 的上同调上作用非零 |
| 命题 4.4.2 | p.49 | $(a_1)^k:V^{\mathrm{top}}(-k)\to V^{\mathrm{top}}(k)$ 是同构（硬 Lefschetz） |
| 定理 5.2.1 | p.52 | 典范滤过 $W_\bullet$ 等于 $h$-特征值滤过 |
| 定理 5.3.1 | p.53 | $\alpha_t(P)$ 在 $H_t(IC_\lambda)$ 上的作用 = $\mathfrak{a}_t(P^\vee)$ 在 $V_\lambda$ 上的作用；推论 $H_t(\mathrm{Gr})\cong U(\mathfrak{a}_t)$ |
| 命题 5.4.1 | p.57 | 存在共轭使 $\mathfrak{a}_t=n+t^\vee$；取 $t^\vee=h$ 时 $\mathfrak{a}_t=n+h$ 是 Cartan |
| 引理 5.5.1 | p.57 | $V_i(\mu)=W_{2i+\mu(h)}(V(\mu))=W_{2i+\mu(h)+1}(V(\mu))$ |
| 定理 6.3.1 | p.66 | 仿射曲线上的半单 $G$-丛平凡（附 $\mathrm{GL}_1$ 反例与 Serre 猜想） |
| 命题 6.3.8 | p.70 | $G(O_x)\backslash M\simeq\mathrm{Bun}_G$；$L_i$ 自由作用，轨道空间光滑 |
| 定理 6.5.1 | p.72 | $\mathrm{Nilp}$ 的每个不可约分支的正则点构成 $T^*\mathrm{Bun}_G$ 的 Lagrange 子簇 |
| 命题 7.1.1 | p.77 | 张量函子 $S:\mathrm{Rep}(G)\to\mathrm{Rep}(T)$ 且 $F_G\circ S=F_T$ ⟹ 存在唯一同态 $s:T\to G$ |

## 4 与库内已译文献的接口

| 库内篇 | 接口点 | 差别 |
|---|---|---|
| 01（Kapustin–Witten，hep-th/0604151，67 卡） | 同一个几何 Langlands：KW06 把 Hecke 算子实现为 't Hooft 线算子，把 Hecke 特征层实现为 electric eigenbrane，把平坦 $G^\vee$-丛实现为 S-对偶侧的边界条件 | KW06 是 4d 拓扑场论的物理论证；本文给的是纯代数几何定理（定理 1.5.7），其中「局部本征 + 特征簇含于 $\mathrm{Nilp}$」两条假设对应 eigenbrane 的物理条件，但本文不涉及 4d 理论 |
| 02（Gukov–Witten，hep-th/0612073） | 几何 Langlands 的分歧版本；02 用抛物丛与 Gukov–Witten 曲面算子处理 tame/wild 分歧 | 本文 $X$ 光滑无标记点，$\mathrm{Bun}_G$ 不分歧；02 的分歧参数在本文没有对应物，本文的分解技术（$\mathrm{Nilp}$ 控制特征簇）可视为无分歧情形的地基 |
| 06（Witten，0802.0999） | Hitchin 模空间的镜像对称 ↔ Langlands 对偶；A/B 膜 | 06 的舞台是 $M_H(X,G)$ 的镜像对 $(M_H(X,G),M_H(X,G^\vee))$；本文的舞台是 $\mathrm{Gr}$ 与 $\mathrm{Rep}(G^\vee)$。两者通过「几何 Satake 是 Hitchin 纤维化在一点处的局部模型」相连，本文不含镜像对称陈述 |
| 11（Witten，1009.6032） | 量子化与路径积分 | 接口很弱：本文 §5 的 $q$-模拟完全走等变局部化，不用路径积分；11 的量子化观点可解释为什么 $h$-分次是「量子化」的分次，但本文没有这层论述 |
| 16（Frenkel–Witten，0710.5939） | 几何内窥与镜像对称；${}^LG$ 与内窥群 | 16 里对偶群 $G^\vee$ 与内窥群是给定输入；本文定理 3.8.1 从 $\mathbf{P}(\mathrm{Gr})$ 的 Tannaka 对偶**构造**出 $G^\vee$，可看作 16 所用对偶群的严格存在性基础 |
| 23（Gaiotto–Witten，1106.4789） | 4d $\mathcal N=4$ 的线算子与纽结不变量；几何 Langlands 作为背景 | 23 的 Hecke 算子是 4d 体算子；本文的 Hecke 函子是 $\mathrm{Bun}_G$ 上层的卷积算子。本文的定理 1.5.7 恰是 23 所用「特征层 ↔ 平坦丛」词典的严格版本 |
| 28（Beilinson–Drinfeld，Hitchin 量子化与 Hecke 特征层） | 直接对手：BD 用 Hitchin 系统的量子化（D-模）为 opers 构造 Hecke 特征层；本文用反常层证明反方向「特征层 ⟹ 平坦 $G^\vee$-丛」 | 方向相反：BD 从 oper（特殊的平坦丛）出发造层，本文从层出发造任意平坦丛；BD 的层是 D-模，本文是反常层；本文多一条 $\mathrm{Nilp}$ 假设，BD 多一条「特征值是 oper」的限制。两者合起来才是完整的几何 Langlands 图景 |
| 36（Frenkel，hep-th/0512172） | 术语与整体图景：几何 Langlands、Hecke 特征层、对偶群、共形场论侧 | 36 是讲义式综述，不含定理证明；本文的术语（Hecke eigen-sheaf、geometric Satake、IC 层）按 36 的用法定名，具体定理以本文为准 |

## 核对与勘误

### 外部来源

| 来源 | 定位 | 核了什么 |
|---|---|---|
| arXiv 摘要页 `arxiv.org/abs/alg-geom/9511007` | 标题/作者/版本/页数 | 标题 "Perverse sheaves on a Loop group and Langlands' duality"、作者 Victor Ginzburg、v4 2000-11-20、89 页、DOI 10.48550/arXiv.alg-geom/9511007；与本文封面、p.89 页数一致 |
| INSPIRE 记录 402263（`inspirehep.net/api/literature/402263`） | 元数据 | recid 402263、texkey Ginzburg:1995cn、89 页、被引 40 次、无期刊发表信息（仅 preprint）；确认这是 1995 年那篇，而非后来的会议版 |
| Mirković–Vilonen，arXiv:math/0401222（Geometric Langlands duality and representations of algebraic groups over commutative rings） | 摘要 | 独立复述同一结论：「the category of representations of its Langlands dual is naturally equivalent to a certain category of perverse sheaves on the complex affine Grassmannian」；确认定理 1.4.1 的方向（$\mathbf{P}(\mathrm{Gr})\to\mathrm{Rep}(G^\vee)$）不是本文独有的记号约定 |
| Xinwen Zhu，arXiv:1603.05593（An introduction to affine Grassmannians and the geometric Satake equivalence） | §2–§4 | 讲义把几何 Satake 归给 Ginzburg 与 Mirković–Vilonen 两条独立路线；$\mathrm{Gr}=G(K)/G(O)$、$IC_\lambda\leftrightarrow V_\lambda$、$H^\bullet$ 为纤维函子的表述与本文一致 |
| 库内 `datasets/bdh` 的 Hecke 特征层两张卡 | 定义与主定理 | BD 侧对 Hecke 特征层的定义（$T_V(\mathcal F)\simeq V\boxtimes\mathcal F$ 型本征方程）与本文定理 1.5.7 的结论式 $T_{P(V)}(A)=V_P\boxtimes A$ 同型；确认本文不是唯一使用该定义的地方 |
| 库内 `datasets/benzvi_glc`、`datasets/ags`、`datasets/ggl30` 的相关卡 | 概念对照 | 「仿射 Grassmannian」「全局幂零锥」「卷积」三条的既有定名与本文用法一致；本包术语据此对齐，避免撞名 |

### 勘误

**E1（high，fixed）** p.46 §4.2 首段 "Let us interrupt the proof of Theorem 1.5.3" 应为 Theorem 1.6.3。依据1：§4 开头（p.44）自述本章要证明 Theorem 1.6.3，§4.5（p.50）的标题就是 "Proof of Theorem 1.6.3"。依据2：§1.5 只有 Lemma 1.5.1（p.10）、Theorem 1.5.7（p.13）和一条未编号猜想（p.14），不存在 1.5.3。已在概念卡 `ggl29/concept/hopf-algebra-primitives` 的 `corrections` 登记。

**E2（high，fixed）** p.42 §3.10 结论句 "simple roots of $G^*$ = simple roots of $G$, and (3.10.2) follows" 中右侧应为 $G^\vee$（即 (3.10.2) 本身写作 $G^*$ 与 $G^\vee$ 的单根相同）。依据1：同页 (3.10.2) 的原文就是 "simple roots of $G^*$ = simple roots of $G^\vee$"。依据2：同页 (3.10.4) $G^*Q_+=GQ^\vee_+$ 的两侧生成元分别是 $G^*$ 与 $G^\vee$ 的根，且 (3.10.1) 的格对偶 $Z(G^\vee)\cong P/X_*(T)$ 只与 $G^\vee$ 相容；若按 "simple roots of $G$" 读，(3.10.4) 与单根的比较就自相矛盾。已在概念卡 `ggl29/concept/geometric-satake` 与推导卡 `ggl29/deriv/satake-via-t-equivariant-cohomology` 的 `corrections` 登记。

**E3（high，fixed）** p.14 §1.5 猜想段 "consisting of $\dim\chi$ perverse shaves $A$ on $\mathrm{Bun}_G$" 中 "shaves" 应为 "sheaves"。依据1：同一段下一句（p.14）即写 "the corresponding perverse sheaves on $\mathrm{Bun}_G$"。依据2：p.13 定理 1.5.7 的假设 (i) 写 "irreducible perverse sheaf"，术语出自 [BBD]；"shaves" 不是数学词。已核，不影响任何卡片（无推导依赖该词）。

其余已核一致、不记 errata 的点：(a) 式 (1.1) $X^*(T^\vee)\cong X^*(T)$ 与 (3.10.1) 的格对偶逐项相容；(b) 命题 1.2.2 的 $\mathrm{Gr}_i$ 定义与 [PS] 的格链一致；(c) 定理 1.11.2 的平移因子 $q^{\lambda(h)-\mu(h)}$ 与 p.57 引理 5.5.1 的 $2i+\mu(h)$ 相容；(d) 定理 6.5.1 的 "Lagrangian subvariety in $T^*\mathrm{Bun}$" 与 p.72 的 $\mathrm{Nilp}\subset T^*\mathrm{Bun}_G$ 是同一对象的略写；(e) p.23 "Theorem 1.3" 是 1.3.1 的简写；(f) p.19、p.20 把命题 1.7.2 称作 "Theorem 1.7.2" 属标签不一致，但所指编号正确、不影响数学，故不记 errata（见「不懂」第 1 条）。

### XREF 五项动作回填

| # | 核什么 | 结论 |
|---|---|---|
| 1 | 主定理的陈述与符号 | 定理 1.4.1、1.5.7、1.6.3、1.11.2、3.8.1、6.5.1 的陈述与 Mirković–Vilonen 摘要、Zhu 讲义、库内 bdh 卡一致；唯一冲突是 p.42 的 $G$/$G^\vee$（E2）与 p.46 的 1.5.3（E1） |
| 2 | 关键公式的系数/符号/指数 | $P_\mu(V_\lambda,q)=q^{\lambda(h)-\mu(h)}P_{\mu,\lambda}(q^2)$ 的指数与引理 5.5.1 的 $2i+\mu(h)$ 平移一致；$T_{P(V)}(A)=V_P\boxtimes A$ 与 BD 的本征方程同型；$\mathrm{prim}\cong\mathfrak{a}$ 的 $\mathrm{ad}\,h$ 分次与 §1.8 的 $\deg\check a_i=\deg a_i$ 自洽；$T^*_P\mathrm{Bun}_G=H^1(X,\mathfrak{g}_P)$ 的 Serre 对偶正确 |
| 3 | 命题编号与交叉引用 | §1 的编号连续（1.1.1 无、1.2.2、1.2.4、1.3.1、1.4.1、1.5.1、1.5.7、1.6.3、1.7.2、1.7.5、1.7.6、1.8.1、1.8.2、1.9、1.10.3、1.10.4、1.11.2）；两条未编号猜想（p.14、p.22）；E1 的 1.5.3 是不存在的编号 |
| 4 | 数值/维数一致性 | $\dim\mathfrak{g}^\vee_i=2\deg P_i-1$ 与 $\deg\check a_i=\deg a_i=2\deg P_i-2$ 相容（$i=0$ 时 $\mathfrak{g}^\vee_0$ 为 Cartan，维数 $2\cdot1-1=1$）；$\dim\mathrm{Gr}_i$ 随 $i$ 增长；$\mathrm{Nilp}$ 各分支维数 $=\dim\mathrm{Bun}_G=\dim H$ 与 Hitchin 纤维维数下界一致 |
| 5 | 记号与前后定义 | $G^\vee$、$T^\vee$、$X_*(T)$、$IC_\lambda$、$H^\bullet$、$H_t$、$\mathfrak{a}_t$、$\mathrm{Nilp}$ 在 §1–§6 与附录中同义；$H^\bullet$ 与 $H^*_T$ 的区别（非等变/等变）在 §3.4 明写；$\mathrm{Gr}$ 与 $\mathrm{Gr}'$ 在命题 1.2.4 后不再区分 |

## 6 不懂 / 存疑

1. **p.19 与 p.20 的 "Theorem 1.7.2"**：正文 p.17 写 "Proposition 1.7.2"，p.19、p.20 两处却写 "Theorem 1.7.2"。编号本身存在（就是 $\mathrm{prim}\cong\mathfrak{a}$ 那条），只是标签在命题/定理之间摇摆。找不到第二处独立证据判定哪一个才是作者本意，故不记 errata。
2. **p.23 的 "Theorem 1.3"**：显然是 1.3.1 的简写（该章通篇引用 1.3.1），不影响阅读，不记 errata。
3. **OCR 式号大面积退化**：p1–p3 的式号全被识别成 (0.0)；正文里 (1.5.4)、(5.6.3)、(5.6.4)、(1.11.1) 等也被压成 (x.y.0)。卡片只在正文明确以 "(x.y.z)" 形式引用式号时才写式号（如 (3.10.3)、(3.10.4)、(6.6.1)、(6.6.3)、(5.6.3)、(5.6.4)、(1.6.1)、(1.6.4)），其余用 "p.N §x.y" 定位。
4. **§1.5 与 §1.11 的两条猜想没有编号**：p.14 的 $L$-packet 猜想与 p.22 的 Iwahori 等变猜想原文只写 "Conjecture"，无法给出编号引用；notes 与卡片按页码记。
5. **定理 6.5.1 证明的完备性**：本文用 "$\mathrm{Nilp}$ 是 $p(Y_f)$ 的像 + 余法丛 Lagrange + Hitchin 纤维维数下界" 三步，其中 $Y_f$ 的分支与 $\mathrm{Nilp}$ 分支的对应、以及 Hitchin 映射在 $\mathrm{Bun}_G$ 上的平坦性都只引 [BB]/[Hi]，未逐条验证。本包只按原文写步骤，未补证。
6. **§5 第 5–6 步的代入**：$H_t(i_\mu^!M)\cong H^\bullet(i_\mu^!M)$ 的保次数性由定理 5.3.1 与命题 5.5.2 支撑，但本文没有把 "典范滤过 = 上同调次数滤过" 单独写成引理；卡片的第 5 步标为原文式 (5.6.3) 的直接引用，未独立核验。
7. **附录 A 的 $z$-丛论证**：p.79–80 用 $z$-扩张把 $T$-丛的问题化到 $G$-丛，本文只说 "the above theorem"，未展开 [DM] 的 Tannaka 对偶细节；本包没有为附录 A 单独建卡。
8. **术语「环路群」vs「圈群」**：库内既有译名用「圈群」，本包标题按用户任务用「环路」，terms 里注明两者并用；`term_index` 已确认无撞名。

## 7 术语与译名

- **perverse sheaf** = 反常层（不用「反常层簇」）；**intersection cohomology complex** = 相交上同调复形（IC 复形）。
- **loop Grassmannian / affine Grassmannian** = 环路 Grassmannian（圈 Grassmannian），本文原词 Infinite Grassmannian。
- **convolution** = 卷积（$L*M=m_*(L\boxtimes M)$）；**transposition** = 转置（$M^t=\sigma_*(DM)$）。
- **Hecke eigen-sheaf** = Hecke 特征层；**local / global Hecke functor** = 局部／整体 Hecke 函子。
- **geometric Satake equivalence** = 几何 Satake 等价；**Tannaka duality** = Tannaka 对偶。
- **Langlands dual group** = Langlands 对偶群（$G^\vee$）；**dual torus** = 对偶环面（$T^\vee=\mathrm{Hom}(\pi_1(T),\mathbb{C}^*)$）。
- **principal nilpotent** = 主幂零元；**Jacobson–Morozov triple** = Jacobson–Morozov 三元组；**grading** = 分次。
- **primitive element** = 原初元；**Hopf algebra** = Hopf 代数。
- **equivariant hyper-cohomology** = 等变超上同调；**localization theorem** = 局部化定理。
- **nilpotent cone** = 幂零锥（$N\subset\mathfrak{g}^\vee$）；**global nilpotent variety** = 全局幂零簇（$\mathrm{Nilp}\subset T^*\mathrm{Bun}_G$），两者严格区分。
- **isotropic / Lagrangian subvariety** = 各向同性子簇／Lagrange 子簇（本文定义见 §6.5 开头）。
- **rigid tensor category** = 刚性张量范畴；**fibre functor** = 纤维函子。
- **weight multiplicity** = 权重数；**affine Kazhdan–Lusztig polynomial** = 仿射 Kazhdan–Lusztig 多项式。
- **撞名处理**：`ggl29/concept/geometric-satake` 的别名与库内 `grassmann/concept/geometric-satake-correspondence` 撞名，已改别名；`global-nilpotent-variety` 与 `ags` 的 `global-nilpotent-cone`、`bdh` 的 `hecke-eigensheaf-main-theorem`、`bdh` 的 `hitchin-fibration` 先后撞名，均以改别名解决，最终 `term_index.py check` 0 撞名。本包不重复建「仿射 Grassmannian」「Hitchin 纤维化」「全局幂零锥」的一般概念卡，只建本文特有的用法。

## 8 卡片清单

概念 8 张：

- `ggl29/concept/loop-grassmannian-orbits` 环路 Grassmannian 的轨道分层（p.5–9）
- `ggl29/concept/perverse-convolution` 卷积张量结构（p.8–9, p.23–29）
- `ggl29/concept/geometric-satake` $\mathbf{P}(\mathrm{Gr})\simeq\mathrm{Rep}(G^\vee)$（p.9–10, p.37）
- `ggl29/concept/hecke-eigensheaf` 局部/整体 Hecke 算子与特征层（p.10–14, p.70）
- `ggl29/concept/principal-nilpotent-grading` 主 $\mathfrak{sl}_2$ 与 $h$-分次（p.14–15, p.23）
- `ggl29/concept/hopf-algebra-primitives` $H^\bullet(\mathrm{Gr})$ 的 Hopf 代数与原初元（p.15–18）
- `ggl29/concept/koszul-duality-ext` $\mathrm{Ext}$ 与幂零锥上的 Koszul 对偶（p.20–21）
- `ggl29/concept/global-nilpotent-variety` 全局幂零簇与 Lagrange 性（p.72–74）

推导 3 张：

- `ggl29/deriv/satake-via-t-equivariant-cohomology` 用 $T$-等变上同调证明 $G^*\cong G^\vee$（p.32–42）
- `ggl29/deriv/hecke-eigensheaf-from-characteristic-variety` 从特征簇条件推出整体 Hecke 特征层（p.75–77）
- `ggl29/deriv/graded-dimension-via-kl` 用 KL 多项式算 IC 层的分次维数（p.52–59）

选卡理由：前四张是「舞台—张量结构—Satake—Langlands 接口」的主线；第五、六、七张是让主线可计算的三个技术支柱（主 $\mathfrak{sl}_2$、Hopf/原初元、Koszul 对偶）；第八张是定理 1.5.7 的几何输入。三条推导分别对应「Satake 的证明」「几何 Langlands 一侧」「$q$-模拟」三条完整论证链。§7–§8 两个附录（张量函子的唯一性、等变超上同调的等价构造）与 §2 的六边形公理细节属枝节，只进 notes 与推导卡的 `gaps`，不单独建卡；p.24–28 的交换性证明、p.35–37 的六边形公理亦同。
