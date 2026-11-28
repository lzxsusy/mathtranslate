# 27 · Mazzeo–Witten《The Nahm Pole Boundary Condition》

| 项 | 内容 |
|---|---|
| 篇号 | 27 |
| 作者 | Rafe Mazzeo, Edward Witten |
| 标题 | The Nahm Pole Boundary Condition |
| arXiv | 1311.3167（v1 2013-11-13；v2 2013-12-03，comment: 60 pp, minor corrections in v. 2） |
| 分类 | math.DG（交叉 hep-th） |
| 页数 | 61 页（PDF 页序 p001–p061；p001 标题页，p003 页脚为印刷页 2） |
| 交付 | 概念卡 10 张、推导卡 3 张（`cards/`）；术语 21 条；精译 4 段；errata 3 条 |

## §0 页码与版本

**页码约定**：本包所有 `sources.pages`、`locator`、`anchor` 与 `excerpts.md` 的 `[p.N]` 都用 **PDF 页序**，即 `txt/27/pNNN.txt` 的编号。PDF 页 = 印刷页 + 1：p001 是 arXiv 标题页，p003 页脚印 2，p061 页脚印 60。卡片里引用原文时，anchor 写成 `A p.4, §1, (1.8)` 这种形式，页码即 PDF 页。

**版本史（v1 → v2 逐页 diff，外部证据只留在 `external/`）**：两版均 61 页，内容不同的页为 p1、p7、p9、p13、p20、p21、p53 共 7 页。逐条如下：

| PDF 页 | v1 | v2 | 性质 |
|---|---|---|---|
| p1 | 有 "Prepared for submission to JHEP"、v1 章 | 删除投稿行、改为 v2 章 | 版式 |
| p7 | 用 $\Lambda$ 表示 $(A-A_0,\star(\varphi-\varphi_0))$ | 改为 $\Phi$（因 $\Lambda^\pm$ 已用于自对偶部分） | 记号统一 |
| p9 | 两处 "reduce to (3.7) for $t=1$" | "(1.7)" | 交叉引用修正 |
| p13 | "fixed gauge condition $\beta$" | 删去 $\beta$ | 残留符号 |
| p20 | 陈述 (1) 漏 "strict" | 补为 "strict Nahm pole boundary condition" | 定义精确化 |
| p21 | 双线性项 "至少 $y^3\cdot y^{-1}\sim y^2$ 消失" | 插入 "for $a_a,\varphi_y$ or $1/2$ for $\varphi_a,a_y$"，估计改为 $y^{3/2}y^{1/2}y^{-1}\sim y$ | **实质修正**（两组分量 indicial 根下界分别为 $3/2$ 与 $1/2$） |
| p53 | $\mathrm{rk}(V)=8\dim\mathfrak c$ | $\mathrm{rk}(V)=4\dim\mathfrak c$ | **实质修正**（$c^8$ 秩的一半） |

结论：本包底本为 v2，以上七处 v2 均已改对，故**不进 `errata.tsv`**；卡片一律采用 v2 的数值（p21 的 $y^{3/2}y^{1/2}$、p53 的 $4\dim\mathfrak c$）。v2 自身仍有三处笔误，见 §6 的「勘误」。

## §1 一句话

Mazzeo–Witten 给四维 Kapustin–Witten 方程配了一个在边界 $y=0$ 上指定 Nahm 极点奇异性的边界条件（NPBC），证明它（在 uniformly degenerate 算子的意义下）是椭圆的，并用 adapted Weitzenböck 公式证明 $\mathbb R^4_+$ 上满足 NPBC 且在大 $r$ 处趋近 Nahm 极点的解唯一——即 Nahm 极点解本身；这正是 Jones 多项式与 Khovanov 同调在空链处的平凡性在规范理论中的对应物。

## §2 骨架

| 节 | PDF 页 | 内容一句话 |
|---|---|---|
| 摘要 + §1 Introduction | p001–p006 | Nahm 方程与极点 (1.1)–(1.5)、KW 方程 (1.6)–(1.7)、半空间精确解 (1.8)、两个主结果（椭圆性、唯一性）、纽结推广 |
| §2 Uniqueness Theorem | p007 | 叙述策略：Weitzenböck → indicial roots → NPBC 定义 → 唯一性 |
| §2.1 无边界情形 | p007–p009 | 线性化规范条件 (2.1)–(2.2)、$\Phi$ 的椭圆性、(2.3)–(2.4) 两个标准边界条件、(2.7) 作用量、(2.8) Weitzenböck、(2.10)–(2.13) $t$ 族与 $p_1(E)=0$ |
| §2.2 带 Nahm 极点的平方和 | p010–p012 | Nahm 极点使作用量发散；(2.16)–(2.19) 新的平方和 $I'$；(2.20)–(2.22) 与 $I$ 的关系 |
| §2.3 Indicial roots | p012–p018 | 规范 (2.23)、展开 (2.24)、indicial 方程 (2.27)–(2.28)、$\mathfrak{su}(2)_f$ 与 $s\cdot t$ 的谱 (2.36)–(2.38)、根表 (2.41)–(2.42)、重数 $2(j_\sigma+\eta)+1$ |
| §2.4 NPBC 的精确定义 | p018–p020 | regular 情形（无 $-1<\lambda<1$ 的根）两等价表述；一般情形 strict NPBC 与 $h\subset\mathfrak c$ 的广义版本；$\rho=0$ 退化为 (2.3)/(2.4) |
| §2.5 唯一性 | p020–p022 | 边界项 $\varepsilon_{abc}\mathrm{Tr}F_{ab}\varphi_c$ 与 $\Delta$ 项消失；$I'=0$ ⇒ 解等于 Nahm 极点 |
| §2.6 无穷远处的衰减 | p022–p025 | 线性化解至少 $1/r^2$；$\varphi_y$ 的方程 (2.45)–(2.50)；$\varphi_y\sim r^{-3-j}$；$\eta=0$ 的耦合系统 (2.55)–(2.56) |
| §2.7 五维推广 | p026–p028 | $M=W\times I$、$B\in\Omega^2_+(\mathrm{ad}E)$、(2.57)–(2.58) 五维方程、(2.59) 五维极点、(2.60)–(2.62) 衰减 $r^{-4-j}$ |
| §3 半空间线性化算子 | p028–p035 | §3.1 椭圆性定义；§3.2 (3.1)–(3.2) 核为零；§3.3 指标为 0；§3.4 伪斜伴随 (3.5)–(3.13)；§3.5 五维 |
| §4 四维流形上的 NPBC | p035–p039 | §4.1 quasiregular $\rho$ 与 (4.4)；非 quasiregular (4.5)；§4.2 指数公式（命题 4.1–4.3） |
| §5 分析理论 | p039–p057 | §5.1 uniformly degenerate 算子、法算子、indicial 族；§5.2 椭圆权；§5.3 广义逆与 0-伪微分算子；§5.4 代数边界条件与椭圆性；§5.5 非线性正则性（polyhomogeneous） |
| Appendix A 群论 | p057–p060 | $\mathfrak{su}(2)\to\mathfrak g$ 的分解、principal/quasiregular 判据、SO/Sp 情形、一般单群的 indicial 根位置 |
| References | p060–p061 | 19 条 |

## §3 主定理清单

| 编号 | 陈述 | PDF 页 |
|---|---|---|
| T1 | (1.8) $A=0,\ \varphi=\sum_a t_a\,dx_a/y$ 是 KW 方程在 $\mathbb R^4_+$ 上的精确解，当且仅当 $t_a$ 满足 (1.5)。 | p004 |
| T2 | principal embedding（Kostant 意义）⇔ regular Nahm pole；$G=SU(N)$ 时 $N$ 维表示在 $\rho(\mathfrak{su}(2))$ 下不可约；$t_1+it_2$ 是正则幂零元。 | p004 |
| T3 | **主结果 1**：NPBC 是椭圆的；证明用 uniformly degenerate 算子的法算子/indicial 根，而非 Lopatinski–Shapiro。 | p005 |
| T4 | **主结果 2（唯一性）**：$\mathbb R^4_+$ 上满足 NPBC 且在大 $r$ 以足够速率趋近 Nahm 极点的解，必等于 Nahm 极点解。 | p005, p022 |
| T5 | $t$ 族 (2.10)–(2.11) 对每个 $t\in\mathbb R\cup\{\infty\}$ 都是椭圆方程；$t=1$ 回到 (1.7)。 | p009 |
| T6 | 若 $p_1(E)\neq0$，可选 $t$ 使 (2.12) 的 Pontryagin 项为负而矛盾，故 $p_1(E)=0$；进而解对所有 $t$ 成立 ⇔ 复联络 $A+i\varphi$ 平坦且 $d_A\star\varphi=0$ ⇔ $\pi_1(M)\to G_{\mathbb C}$ 的半稳定表示。 | p009–p010 |
| T7 | indicial 根表 (2.41)/(2.42)：$(a_a,\varphi_y)$ 为 $\eta=1\to-j_\sigma$，$\eta=0\to j_\sigma+1,-j_\sigma$，$\eta=-1\to j_\sigma+1$；$(\varphi_a,a_y)$ 为相反数；重数 $2(j_\sigma+\eta)+1$，带重数之和为 0。 | p016–p018 |
| T8 | NPBC 的精确表述（§2.4）：regular 情形无 $-1<\lambda<1$ 的根，故「余项比 $1/y$ 更不奇异」与「余项 $y\to0$ 时趋于 0」等价；一般情形用 strict NPBC 与 $h\subset\mathfrak c$ 的广义版本。 | p018–p020 |
| T9 | 唯一性证明中边界项消失：$F$ 的 $\mathfrak{su}(2)_t$ 部分为 $j=1$ 模、根 2，故 $O(y^2)$；双线性项按 $y^{3/2}y^{1/2}y^{-1}\sim y$；$j=0$ 模由 $h/h^\perp$ 正交消去；$\Delta$ 项同理。 | p020–p022 |
| T10 | 无穷远衰减：线性化解若消失至少 $1/r^2$（导数 $1/r^3$）；$\varphi_y\sim r^{-3-j}$，principal 时 $1/r^4$；$\eta=\pm1$ 的 $\varphi_a$ 模按 $r^{-3-j+\eta}$，最慢 $r^{-2-j}\cos^j\psi$。 | p022–p025 |
| T11 | 五维方程 (2.57)–(2.58)：$F^+-\frac14 B\times B-\frac12 D_yB=0$，$F_{y\mu}+D^\nu B_{\nu\mu}=0$；$B\in\Omega^2_+(\mathrm{ad}E)$。 | p026–p027 |
| T12 | 五维 Nahm 极点 (2.59) 与衰减 (2.62)：最低特征值 $(j+1)(j+4)$，$\cos^{j+1}\psi$，$r^{-4-j}$（比四维多一个 $1/r$）。 | p027–p028 |
| T13 | 半空间线性化算子 $L_1(k)=d/dy+B_0/y+B_1(k)$ 的指标为 0：$d=\dim Y=8\dim\mathfrak g$，$d_0=d_\infty=d/2$；$B_1$ 是 $d+d^*$ 的符号，特征值 $\pm|k|$、无迹。 | p030–p031 |
| T14 | 伪斜伴随：$N^2=-1$，$N^\dagger=-N$，$L_1(k)^\dagger=-NL_1(k)N^{-1}$，$L^\dagger=-NLN^{-1}$；$L=\partial_y+B$ 时 $NBN^{-1}=-B$，$\widetilde L=NL$ 自伴。 | p032–p034 |
| T15 | quasiregular $\rho$（分解中无 $j_\sigma=0$，等价于交换子 $C$ 有限）时 NPBC 蕴含边界上 $A=0$；$y^{-1}$ 阶给 $d_{A_{(0)}}\varphi_\rho=0$、$d_{A_{(0)}}\star\varphi_\rho=0$，$\varphi_\rho$ 是 $TW\to\mathrm{ad}E$ 的等距且 $\nabla\varphi_\rho=0$。 | p035–p037 |
| T16 | 指标公式：闭 $M^4$ 与带边界 $M$ 上 $\mathrm{ind}(L)=-(\dim\mathfrak g)\chi(M)$（命题 4.1–4.3）；相对边界条件给 $-(\dim\mathfrak g)\chi(M,\partial M)$，由 Poincaré 对偶等于 $-\dim\mathfrak g\,\chi(M)$。 | p038–p039 |
| T17 | 椭圆权（定义 5.1、命题 5.2）：$\lambda_0$ 椭圆 ⇔ 法算子 $N(L):s^{\lambda_0+1/2}H^1_0\to s^{\lambda_0-1/2}L^2$ 可逆；无 $j_\sigma=0$ 时最大负根 $-1$、最小正根 $1$，任意 $\lambda_0\in(-1,1)$ 是椭圆权。 | p043–p044 |
| T18 | 广义逆与正则性（命题 5.3、5.9）：$L\Psi=f$ 且 $f$ polyhomogeneous ⇒ $\Psi$ polyhomogeneous，指数为 indicial 根加非负整数；KW 方程满足 NPBC 的非线性解 $(a,\phi)$ 也是 polyhomogeneous。 | p045, p055–p057 |
| T19 | 代数边界条件（定义 5.5、命题 5.6）：$B_h|_V:V\to W$ 为丛同构时 $B_h$ 椭圆；$\mathrm{rk}\,V=\frac12\mathrm{rk}\,c^8=4\dim\mathfrak c=\dim W$，故 $B_h$ 椭圆，$L$ 在 $B_h(\Psi_0)=0$ 上 Fredholm。 | p052–p054 |
| T20 | Appendix A：$\mathfrak{su}(2)\to\mathfrak g$ 的分解由分拆 $N=n_1+\cdots+n_s$ 给出；$C$ 有限 ⇔ 互异；principal ⇔ 单个 $N$；无 $j_\sigma=0$ ⇒ 无 $j_\sigma=1/2$，故 indicial 根不落在 $(-1,1)$，$\pm1$ 总是根。 | p057–p060 |

## §4 与库内篇目的接口

| 篇 | 库内内容 | 与本篇的接口 |
|---|---|---|
| 01 | kw06（67 卡，KW 方程与扭化） | 提供 KW 方程 (1.6)/(1.7) 与 Nahm 极点的库内版本（`concepts/kw-equations`、`nahm-pole`、`sl2-triple`）。本包 T1/T5 与其符号一致；01 讲四维拓扑扭化的整体故事，本篇只取半空间上的解析模型。 |
| 02 | SY02-06 规范理论、分歧与几何朗兰兹 | 几何朗兰兹主线的「规范侧」；本篇 T6 的半稳定表示 $\pi_1(M)\to G_{\mathbb C}$ 正是该主线的边界值问题版本，NPBC 是它的半空间模型。 |
| 06 | SY05-25 镜像对称与 Hitchin 系统 | Hitchin 模空间 $M_H$ 是 $t\to\infty$ 一侧的靶；本篇 (2.12) 的 Pontryagin 项在 $M_H$ 上对应 $p_1$，与 06 的复结构 $I,J,K$ 讨论相交于「$t$ 族的复结构选择」。 |
| 11 | SY03-01 路径积分 | 本篇 (2.7) 的 $I$ 与 (2.19) 的 $I'$ 是路径积分的半空间作用量；11 的测度/边界项处理可作为 $I'$ 的量子化接口，但本篇只做经典变分。 |
| 16 | SY01-07 几何内窥 | 交换子 $C\subset G$ 与 $h\subset\mathfrak c$ 的选择，对应内窥的 endoscopic 数据；本篇 §2.4 的广义 NPBC 可读作「在 $H\subset C$ 上取相对边界条件」。 |
| 23 | SY05-01 四维规范场论中的纽结不变量 | 沿纽结 $K\subset\partial M$ 修改边界条件给 Jones 多项式/Khovanov 同调（[7],[14]）；本篇 p006 的纽结推广是该接口的解析前提，空链情形即本篇唯一性定理。 |
| 28 | bdh（Hitchin 量子化/Hecke） | Hecke 特征层的半空间版本：NPBC 的 $t$ 族在 $t\to\infty$ 给出 Hitchin 纤维化，28 的量子化与 Hecke 算子作用在其上；本篇 T6 的平坦复联络是 28 的「经典极限」。 |
| 36 | SY03-21 Langlands 讲义 | Langlands 对偶的整体框架；本篇的 $G\leftrightarrow G^\vee$（GNO 对偶）与 36 的 Langlands 对偶群接口，但本篇只在边界条件层面用 $G^\vee$（纽结标号）。 |

## §5 XREF 五项回填

1. **主定理陈述与符号**：摘要（p001）与 §1（p003–p005）的两条主结果，与 He 1808.03886 的引言、CAG 2020 §1 的复述一致；库内 ggl14 `kw-equations`、gw06 `nahm-pole` 的表述与本篇 (1.6)/(1.8) 一致。符号上唯一需要注意的是 $\star$ 的约定（见第 2 条）。
2. **关键公式系数/符号/指数**：(a) (1.6) 用标准 Hodge 星（$\varepsilon_{1234}=1$）即可与 (1.8)、(1.5) 自洽：$\star(dy\wedge dx_1)=-dx_2\wedge dx_3$，而 $d(1/y)=-dy/y^2$，两个负号相消，得 $(\star d\varphi)_{23}=+t_1/y^2$；漏掉 $d(1/y)$ 的负号会把 (1.5) 算成反号（见 trace 第 2 条）。(b) (2.12) 的系数 $(t-t^{-1})/(4(t+t^{-1}))$ 与 CAG 2020 §3 的 $t$ 族一致。(c) indicial 根集：取 $j_\sigma=1$ 得 $\{-2,-1,1,2\}$，与 CAG 2020 §2 所述 SU(2)/SO(3) 根集一致。(d) 五维 (2.57) 的 $\frac14 B\times B$ 与 Haydys–Witten 标准形式 $F^+-\sigma(B,B)-\nabla_vB=0$ 的系数一致（Joyce JTU 讲义、Heidelberg 2023 博士论文校准；[9] Haydys 原文的 $q(\psi)$ 归一定义需按各自约定读）。
3. **命题编号与交叉引用**：p004「basic Nahm pole solution (1.6)」应为 (1.4)（E1，high）；p009 的 (3.7) 在 v1 中已改为 (1.7)；p020 的 "strict" 与 p053 的 $4\dim\mathfrak c$ 均是 v2 对 v1 的修正；p036–p037 的 (4.4) 编号在 p037 顶部，引用时写 p.37 而非 p.36。
4. **数值/维数一致性**：$d=8\dim\mathfrak g$（p031）；$\mathrm{rk}\,c^8=8\dim\mathfrak c$、$\mathrm{rk}\,V=\frac12\mathrm{rk}\,c^8=4\dim\mathfrak c$、$\dim W=4\dim\mathfrak c$（p053）三处一致；指标公式两边：闭流形 $-\dim\mathfrak g\,\chi(M)$，带边界相对情形 $-\dim\mathfrak g\,\chi(M,\partial M)$，由 Poincaré 对偶回到同一值（p038–p039）。重数 $2(j_\sigma+\eta)+1$ 的带权和为零：对固定的 $r_\sigma$，(2.41) 三组贡献为 $(2j+3)(-j)+(2j+1)\big[(j+1)+(-j)\big]+(2j-1)(j+1)=0$，(2.42) 逐项取相反数亦为零，与 p018「带重数 indicial roots 之和为 0」的断言一致（`indicial-roots` 卡的第二个定理给出这三步展开）。
5. **记号与前后定义**：p007 v1 的 $\Lambda$ 在 v2 改为 $\Phi$，与下文 $\Lambda^\pm$（自对偶/反自对偶部分）区分；$t$ 既作 §2.1 的方程族参数又作 $\mathfrak{su}(2)$ 生成元 $t_a$，卡片里分别写 $t$ 与 $t_a$；$\varepsilon_{abcy}=\varepsilon_{abc}=-\varepsilon_{yabc}$ 的定向约定在 p033 给出，引用 (3.17) 时必须带此约定。

## 核对与勘误

本包的公式与定理除底本外，至少对照了两处独立出处：库内旧卡（datasets/gw06、ggl14、ggl21、ggl22）、作者后续论文（CAG 2020）、同主题外校论文（He 1808.03886、Bleher 2501.01365）、Haydys–Witten 标准形式的讲义/博士论文。逐条记录如下。

### 外部来源

| # | 来源 | 类型 | 核对了什么 | 结论 |
|---|---|---|---|---|
| 1 | datasets/gw06 `concepts/nahm-equations`、`nahm-pole`、`sl2-triple` | 库内旧卡 | (1.1)–(1.5) 的符号、$t_i$ 的 $\mathfrak{su}(2)$ 关系、Nahm 极点的一阶极点结构 | 与本篇 (1.4)/(1.5) 一致；gw06 用 Nahm 变量 $s$，本篇用 $y$，只差变量名 |
| 2 | datasets/ggl14 `concepts/kw-equations`、`nahm-pole`；ggl21 `concepts/neumann-dual-pole` | 库内旧卡 | (1.6)/(1.7) 的等价写法（$F-\varphi\wedge\varphi=\star d_A\varphi$）、NPBC 的极点标号 | 一致；ggl14 的 $\star$ 约定与本篇 p004 的 (1.8) 自洽（见 §5 第 2 条） |
| 3 | He, arXiv:1808.03886, Def 2.1 / Thm 1.1 | 外校论文 | NPBC 的 $A=O(y^{-1+\varepsilon})$、$\Phi=y^{-1}e+O(y^{-1+\varepsilon})$，以及 principal 情形的展开指数 $a^\sigma\sim y^{\sigma+1}$、$b^\sigma\sim y^\sigma$ | 与本篇 §2.4 的「比 $1/y$ 更不奇异」表述一致；He 的展开给的是更强逐项形式 |
| 4 | Mazzeo–Witten, CAG 28 (2020) 871–942, §2 | 作者后续论文 | indicial 根集 $\{-2,-1,1,2\}$（SU(2)/SO(3)）、polyhomogeneous 展开起点 $y^{1+\ell}$、正根相差整数导致 $\log$ 项 | 与本篇 (2.41)/(2.42) 取 $j_\sigma=1$ 完全一致；log 项与本篇 (5.8) 的说明一致 |
| 5 | Bleher, arXiv:2501.01365, §2 | 外校论文 | 五维 Haydys–Witten 方程、$B=\sum_a\varphi_a(dx^0\wedge dx^a+\frac12\varepsilon_{abc}dx^b\wedge dx^c)$ | 与本篇 (2.57)–(2.59) 的 $B_{0a}=\varphi_a$、$B_{ab}=\varepsilon_{abc}\varphi_c$ 一致；系数 $\frac14$ 见下一条 |
| 6 | Joyce, JTU 讲义；Heidelberg 2023 博士论文 | 外校讲义/论文 | Haydys–Witten 标准形式 $F^+-\sigma(B,B)-\nabla_vB=0$、$\iota_vF-\delta^+B=0$ 与 $\Omega^2_{v,+}$ 的基 | 与本篇 (2.57) 的 $\frac14B\times B$ 归一化一致（按 $B$ 的 $\frac12$ 系数约定折算） |
| 7 | nLab: Kapustin–Witten TQFT | 百科 | 只作背景与术语（4d TQFT、S-对偶↔几何 Langlands、A/B-膜） | 不载方程，不作公式出处 |

### 勘误

底本 v2 自身的三处笔误如下（明细见 `errata.tsv`，卡片按订正写）：

- **E1（high）**：p004 的 "This gives an embedding of the basic Nahm pole solution (1.6) in four-dimensional gauge theory" 中，(1.6) 是 KW 方程，Nahm 极点解的定义是 (1.4)–(1.5)（p003）。依据1：本篇 p003 的 (1.4)–(1.5)；依据2：datasets/ggl14 `concept/nahm-pole`（$X_i=t_i/y$）。影响卡 `ggl27/concept/nahm-pole`，状态 fixed。
- **E2（medium）**：p006 的 "Ths would give" 应为 "This would give"。依据1：语法与上下文（主语为单数 "This"）；无第二出处。影响卡 `ggl27/concept/nahm-pole-boundary-condition`，状态 fixed。
- **E3（low）**：p009 的 "the right hand side on (2.12)" 应为 "the right hand side of (2.12)"。依据1：英语搭配 "the right hand side of"；无第二出处。影响卡 `ggl27/concept/kw-equations`，状态 fixed。

另有两类**不进 errata** 的情况，留此备查：

1. **v1→v2 的七处差异**（p1、p7、p9、p13、p20、p21、p53）：v2 已全部修正，其中 p21 的 $y^{3/2}y^{1/2}$ 与 p53 的 $4\dim\mathfrak c$ 是实质修正。本包用 v2 值，故不记。
2. **$\star$ 的符号（自己的计算错误，不是原文问题）**：初算时漏了 $d(1/y)=-dy/y^2$ 的负号，一度误判论文的 $\star$ 与标准 Hodge 星差一个符号，并把这一说法写进卡片；复核时用 (1.7) 的 $\varepsilon_{ijkl}D_k\varphi_l$ 直接算，确认标准星即可自洽。已改回卡片与本节第 5 条，并把「漏负号」写进 `nahm-pole-from-kw` 的 pitfalls 与 trace 第 2 条；不记 errata。

## 不懂

1. **(2.12) 在 $t\to0$ 与 $t\to\infty$ 的极限**：脚注 3 说 $t\in\mathbb R\cup\{\infty\}=\mathbb{RP}^1$，$t\to0$ 时乘 $V^-$、$t\to\infty$ 时乘 $V^+$，但 (2.12) 的系数 $(t-t^{-1})/(4(t+t^{-1}))$ 在两个极限都发散；具体怎么取极限、极限方程是否为自对偶/反自对偶方程，文中没有展开，我没有完全还原。
2. **§2.6 的 $\eta=0$ 耦合系统 (2.55)–(2.56)**：矩阵 $M=\begin{pmatrix}1&\sqrt{j(j+1)}\\ \sqrt{j(j+1)}&0\end{pmatrix}$ 的特征值 $j+1$ 与 $-j$ 我验证过；但 $(u,a_y)$ 两个分量的衰减率匹配（为什么两个分量给出同一个 $r^{-2-j}$）只做了形式核对，没有独立重算。
3. **§5.3 的 front face 指数**：$G\in\Psi^{-1,1,\lambda,b}_0$ 中四个上标的精确含义（尤其 $b$ 与 $\lambda$ 在 left/right face 上的分配）我只按文意理解，未能从定义逐条复算。
4. **Appendix A 的 Carter 命题**：p060 引用 Carter《Finite Groups of Lie Type》Prop 5.7.6/5.7.4 证明「$e$ 非 even ⇒ $e$ 非 distinguished ⇒ $\mathrm{ad}(e):\mathfrak g(0)\to\mathfrak g(2)$ 有非零核」，我没有查原书，只按论文的转述记录。
5. **五维 (2.57) 与 Haydys–Witten 原始形式的系数对应**：$\frac14B\times B$ 与 Haydys 的 $q(\psi)$ 之间的归一化，我对照了 Joyce 讲义与 Heidelberg 论文，但两处对 $B$ 的 $\frac12$ 系数约定不同，严格换算没有做完。
6. **v2 是否仍有公式笔误**：除 E1–E3 外，我只抽查了 (2.12)、(2.41)、(2.42)、(5.10)、(5.11)、(5.25) 与 (4.4) 的系数/编号，未做全书逐式核对；若后续有人逐式验算，可能还会发现 low 级别的印刷错误。
