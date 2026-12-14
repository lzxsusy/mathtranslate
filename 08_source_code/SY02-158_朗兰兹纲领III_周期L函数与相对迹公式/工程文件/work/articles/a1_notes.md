# 篇一笔记：Raphaël Beuzart-Plessis, *Introduction to the relative Langlands program*

- 作者：Raphaël Beuzart-Plessis
- 底本：*The Langlands Program III: Periods, L-Functions, and the Relative Trace Formula*, PSPM 112.3 (2025)
- 印刷页：3–137；PDF 页：16–150（偏移 +13，即 PDF 页 = 印刷页 + 13）
- 写作范围：§1 轨道（全集卡片 `track: "§1"`），slug 前缀 `a1-`
- 产出：20 张卡（18 概念 + 2 推导）

## 1. 结构图

| 节 | 印刷页 | 内容 |
|---|---|---|
| Abstract / §1 Introduction | 3–9 | RLP 的动机：自守周期、局部区分、theta 级数与球簇统一框架 |
| §1.0.1–1.0.2 | 4–5 | 整体周期例（Jacquet–Langlands、Waldspurger、Harder–Langlands–Rapoport）与局部区分例（Tunnell–Saito、U(2) 局部 base-change） |
| §1.0.3–1.0.5 | 5–7 | RLP 的定位；$X=H\backslash G$ 的局部谱、$X$-区分与 $L^2$ 谱；整体 theta 级数与 $X$-区分 |
| §1.0.6–1.0.8 | 7–9 | 全文目标与路线图；记号约定 |
| §2.1 Spherical varieties | 10–13 | 2.1.1 定义；2.1.2 无重数有限性；2.1.3 例子；2.1.4 Whittaker 模型（非例） |
| §2.2 Structure | 13–24 | 2.2.1 中心；2.2.2 典范 Cartan；2.2.3 Lemma 2.1；2.2.4 抛物型；2.2.5 Weyl 群；2.2.6 $W_X$ 提升；2.2.7 赋值锥；2.2.8 球根与三型；2.2.9 对偶群与 distinguished morphism；2.2.10 L-群；2.2.11 Galois 对称簇 |
| §2.3 Boundary degenerations | 24–31 | 2.3.1 渐近锥；2.3.2 规范仿射退化与 $X_\Theta$；2.3.3 $X_\Theta$ 的不变量；2.3.4 wonderful compactification；2.3.5–2.3.6 法丛与 toroidal 紧化；2.3.7 局部结构定理；2.3.8–2.3.10 轨道与 Θ-无穷远；2.3.11 wavefront 情形 |
| §3 Local aspects（§3.0 预备） | 31–37 | Langlands 群与 L-参数、表示、局部 Langlands 对应、函数空间 $L^2/S/C/C^\infty$、$\pi$-余不变量；路线图 |
| §3.1 Distinction and abstract Plancherel decompositions | 38–41 | $X$-区分、Plancherel 分解（Bernstein 抽象形式）、相对特征、$X$-tempered、群情形 |
| §3.2 The Sakellaridis–Venkatesh local conjecture | 41–43 | Conjecture 3.1（弱形式）、纯内形式 Conjecture 3.4、Remarks 3.2–3.3 |
| §3.3 Tempered and strongly tempered varieties | 43–55 | 弱 Cartan 分解与 wavefront；Theorem 3.6、Lemma 3.7；强温和与相对特征；Theorem 3.12；Conjecture 3.8 |
| §3.4 The Gan–Gross–Prasad local conjectures | 55–58 | 正交 GGP 簇、L-群、纯内形式、Gross–Prasad 特征、generic 参数、Theorem 3.14 |
| §3.5 Prasad's conjecture on Galois pairs | 59–69 | Galois 对称簇与对偶 involution；Conjectures 3.16/3.18/3.20；Theorem 3.21（GL_n）、Theorem 3.22（U_n）、Remark 3.23 |
| §3.6 The action of the center | 70–77 | $Z(X)$ 与 $(Z\text{-fin})$；Lemma 3.24/3.26；Proposition 3.27；Conjecture 3.28；pDSC1/pSG；unfolding 例 $GL_2\backslash SO_5$ |
| §3.7 Smooth asymptotics | 77–84 | 无穷远邻域、指数映射（Proposition 3.29）、Theorem 3.30/3.31、Corollary 3.32、Lemma 3.33 |
| §3.8 Bernstein maps and scattering operators | 84–89 | 3.8.1 Bernstein 映射（Theorem 3.34、Remark 3.35）；3.8.2 散射算子（Theorem 3.36、Remark 3.37）；3.8.3 群情形与 Harish-Chandra Plancherel |
| §3.9 The most continuous part of the spectrum | 90–93 | 相对 Satake 同构（Theorem 3.38）、Radon 变换、Theorem 3.40、$L^2(X)^K$ 的 Plancherel 公式 |
| §3.10 The local trace formula approach | 93–104 | 核与迹；Arthur 局部迹公式（Theorem 3.43/3.45）；强尖点函数（Lemma 3.41）；Waldspurger 几何侧/谱侧（Theorem 3.44/3.47）；Theorem 3.46；重数公式 |
| §4 Global aspects（预备） | 105–109 | 整体记号、Tamagawa 测度、$A$-参数、generic 参数；§4.1–4.3 路线 |
| §4.1 The global GGP and Ichino–Ikeda conjectures | 109–113 | Conjecture 4.1、Conjecture 4.3、局部周期 (4.1)、Remarks 4.2/4.4 |
| §4.2 Normalized relative characters and unramified computations | 113–122 | $J^X_{\varphi_v}$ 归一化、Tamagawa 测度、Hiraga–Ichino–Ikeda Plancherel 密度、无分歧密度 Ω(χ_v)、Conjecture 4.5 |
| §4.3 The Sakellaridis–Venkatesh global conjecture | 122–128 | (REG)、(MER)、Conjecture 4.6 与 Remark 4.3（周期形式、相对迹公式、已知情形等） |
| Acknowledgments / Notation Index / References | 128–137 | 致谢、记号索引、文献表 |

## 2. 编号条目清单

| 编号 | 印刷页 | 一句话 |
|---|---|---|
| Lemma 2.1 | 14 | 球 $G$-簇的正则函数代数有限生成；齐性球且 unimodular 则拟仿射 |
| Theorem 2.2 (Knop–Schalke) | 20 | 无 N 型球根时存在 distinguished morphism $\iota_X:\check G_X\times SL_2\to\check G$ |
| Example 2.3 | 21 | 群情形 $SL_2$ 的对角嵌入不是强区分的，需与对偶 involution 结合 |
| Example 2.4 | 24 | 双曲面与 PGL2 群情形的渐近锥 |
| Example 2.5 | 27 | 双曲面与 PGL2 的仿射退化/wonderful 紧化 |
| Theorem 2.6 (Brion–Luna–Vust) | 29 | toroidal 嵌入的局部结构定理：$X_B\simeq A_X\times N_X$ |
| Example 2.7 | 31 | 对称簇的 $X_\Theta$ 来自 $\iota$-分裂抛物；群情形 $X_\Theta$ 的显式描述 |
| Conjecture 3.1 (Sakellaridis–Venkatesh) | 42 | $L^2(X)$ 按 $\Phi_{\mathrm{temp}}(X)$ 与 Arthur 包的无重数直和分解（弱形式） |
| Remark 3.2 | 42 | Conjecture 3.1 只给 Plancherel 支撑上界；一般情形的 $L$-群扩展 |
| Remark 3.3 | 42 | 纯内形式之和可改写为 $\bigoplus_{\beta\in H^1(k,H)}L^2(H_\beta\backslash G_\beta)$ |
| Conjecture 3.4 (Sakellaridis–Venkatesh) | 43 | 计入所有纯内形式的非零无重数 Arthur 包分解 |
| Lemma 3.5 (Wavefront lemma) | 44 | wavefront 时 $G=HG^+$、邻域压缩与矩阵系数表示 |
| Theorem 3.6 (Cowling–Haagerup–Howe) | 45 | tempered 的矩阵系数增长等价刻画 |
| Lemma 3.7 | 45 | 齐性 $G$-簇 tempered 的轨道积分判别 |
| Conjecture 3.8 | 46 | quasi-split 球簇 tempered 当且仅当 $P_X=B$ |
| Proposition 3.9 | 47 | $P_x$ 延拓到 $C(G)\to C(X)$；wavefront 时满射与 $S(X)_\pi=C(X)_\pi$ |
| Lemma 3.10 | 49 | Whittaker 簇的矩阵系数属于 $C(G)$（强温和） |
| Remark 3.11 | 49 | 非 Archimedean Whittaker 矩阵系数由 Lapid–Mao 证明紧支撑 |
| Theorem 3.12 | 50 | 强温和 wavefront 时 $J^X_\pi$ 非退化；$m_X$ 沿无分歧扭转不变 |
| Remark 3.13 | 50 | wavefront 时 $m_X(\pi)$ 有限 |
| Theorem 3.14 (Waldspurger, Mœglin–Waldspurger) | 58 | 非 Arch 正交 GGP：generic 参数时唯一被区分表示，特征为 $\chi_{\varphi_V,\varphi_W}$ |
| Remark 3.15 | 58 | 更一般的 Bessel 子群、酉/辛/亚辛类似猜想、Arthur 参数版本 |
| Conjecture 3.16 (Prasad, first version) | 60 | 离散参数时 $m_X(\pi_w(\varphi,\rho))=\sum_\psi\langle\rho,1\rangle_{S_\psi}$ |
| Remark 3.17 | 61 | (3.16) 的固定点上同调改写及稳定重数公式 (3.33) |
| Conjecture 3.18 (Prasad, refined version) | 62 | 每个纯内形式上的 $m_{H_\beta}$ 由 $\chi_\beta^\heartsuit$ 的纤维和给出 |
| Remark 3.19 | 62 | Kottwitz 兼容性；$D$ 扭转；固定点公式 (3.38) 与稳定重数 |
| Conjecture 3.20 | 63 | 群情形的对偶性猜想：$\pi_w(\varphi,\rho)^\vee\simeq\pi_{w^\vee}(\varphi^\vee,\rho^\vee)$ |
| Theorem 3.21 (Kable–Matringe) | 67 | $H=GL_n$：generic $\pi$ 被区分当且仅当 $\varphi_\pi$ 来自 $\iota_{X,*}$，重数 0/1 |
| Theorem 3.22 ([79],[52],[25]) | 68 | $H=U_n$：generic 重数由 $\deg BC(\pi)$ 的奇偶升降给出；$m_X=\deg BC$ |
| Remark 3.23 | 68 | $U_n$ 情形的推论；按 $\deg\iota_{X,*}$ 加权的 (3.47) 一般失败（$SL_2$ 反例） |
| Lemma 3.24 | 71 | $(Z\text{-fin})$ 的四个等价形式 |
| Remark 3.25 | 71 | 可将 $S(X)$ 换为 $L^2(X)^\infty$ 或 $C^\infty(X)$ |
| Lemma 3.26 | 72 | central 或由 central 球簇抛物诱导的情形满足 $(Z\text{-fin})$ |
| Proposition 3.27 | 73 | $(Z\text{-fin})$ 化归到超尖点块上的有限性 |
| Conjecture 3.28 | 74 | 非 central 时无 $X$-区分超尖点表示 |
| Proposition 3.29 | 79 | 指数映射存在、下降、芽唯一、eventual equivariance、传递性 |
| Theorem 3.30 | 80 | 在 $(Z\text{-fin})$ 条件下存在唯一光滑渐近映射 $e_\Theta:S(X_\Theta)\to S(X)$ |
| Theorem 3.31 | 81 | $(Z\text{-fin})_{X_\Theta}$ 对所有 Θ 成立时 $S(X)^J$ 有限生成 |
| Corollary 3.32 | 81 | 所有 $m_X(\pi)$ 与 $\operatorname{Ext}^i_G(S(X),\pi)$ 有限维 |
| Lemma 3.33 | 81 | Noether 代数上幺半群作用的延拓引理 |
| Theorem 3.34 (Sakellaridis–Venkatesh) | 84 | $(Z\text{-fin})$+pDSC1 时 Bernstein 映射存在唯一，传递性与离散谱和分解 |
| Remark 3.35 | 85 | Bernstein 映射非等距、和非正交；与 SV 参数 Levy 分层的吻合；较少假设 |
| Theorem 3.36 (Sakellaridis–Venkatesh) | 86 | 散射算子 $S_w$ 的酉同构、传递性、对称子空间等距与性质 (i)–(v) |
| Remark 3.37 | 87 | 边界退化上不变测度的相容归一化 |
| Theorem 3.38 (Sakellaridis) | 90 | 相对 Satake 同构：$S(X)^K$ 的有限生成与 $H_X$-支撑；仿射情形的函数环同构 |
| Remark 3.39 | 91 | 同构构造对非零 $f_0\in C_c^\infty(X)^K$ 的依赖；可按 $1_{X(\mathcal O)}$ 固定 |
| Theorem 3.40 (Sakellaridis–Venkatesh) | 93 | 由 Radon 变换给出 $e_H^*$ 与 $\iota_H^*$ 的 χ-积分分解 |
| Lemma 3.41 | 96 | wavefront 时强尖点 $f$ 的对角核模 $Z(X)^0$ 紧支撑 |
| Remark 3.42 | 96 | 群情形只需一个因子强尖点；split/Arch 的注记；椭圆支集例子 |
| Theorem 3.43 (Arthur) | 98 | 群情形几何侧：$I_H(f_1\otimes f_2)=\int WO(\gamma,f_1)f_2(\gamma)d\gamma$ |
| Theorem 3.44 (Waldspurger) | 99 | GGP 簇几何侧：$I_X(f)=\int_{\Gamma_{X-\mathrm{ell}}}c_{f,X}(\gamma)d\gamma$ |
| Theorem 3.45 (Arthur) | 101 | 群情形谱侧：$I_H(f_1\otimes f_2)=\int_{\mathcal X(H)}W_\Theta(\pi,f_1)\Theta(\pi,f_2)d\pi$ |
| Theorem 3.46 | 101 | 强温和 wavefront 的谱侧：$I_X(f)=\int_{\mathcal X(G)}W_\Theta(\pi,f)m_X(\pi)d\pi$ |
| Theorem 3.47 (Waldspurger) | 104 | GGP 重数公式：$m_X(\pi)=\int_{\Gamma_{X-\mathrm{ell}}}c_{\pi,X}(\gamma)d\gamma$ |
| Remark 3.48 | 104 | 更多局部迹公式；Prasad 的 Euler–Poincaré 特征猜想；Wan 的 $\Gamma_{X-\mathrm{ell}}$ 构造 |
| Conjecture 4.1 (Gross–Prasad) | 110 | 整体 GGP：中心 L-值非零且处处局部区分 ⇔ 周期 $P_H$ 在 $\pi$ 上非零 |
| Remark 4.2 | 110 | generic 提升条件；完备 L-函数的重要性；纯内形式版本；其他经典群变体 |
| Conjecture 4.3 (Ichino–Ikeda) | 111 | 重数一时周期平方的乘积公式 |
| Remark 4.4 | 112 | $S_\pi$ 与 $S$ 无关；Waldspurger/三重积特例；重数二情形；酉/其他群推广 |
| Conjecture 4.5 (Sakellaridis–Venkatesh) | 119 | 仿射 $X$ 的无分歧相对密度由分次表示 $\rho_X$ 的 L-值之比给出 |
| Conjecture 4.6 (Sakellaridis–Venkatesh) | 123 | 整体 SV：$\Theta_X(f)_\psi$ 的 Petersson 范数按 ${}^L G_X$ 参数纤维求和，系数 $q_\varphi\in\mathbb Q^\times$ |

## 3. 本篇卡片清单（20 张：18 概念 + 2 推导）

| slug | 类型 | 标题 | 印刷页 | 一句话 |
|---|---|---|---|---|
| `a1-relative-langlands-program` | concept | 相对 Langlands 纲领总览 | 3–7 | RLP 用球簇统一周期、局部区分与 L-函数特殊值；是通常 Langlands 纲领的增强 |
| `a1-spherical-variety` | concept | 球簇的定义与基本性质 | 10–14 | 球簇定义、例子、无重数有限性与 Lemma 2.1 |
| `a1-spherical-structure` | concept | 球簇的结构不变量与球根 | 14–19 | 典范 Cartan、$P_X$、$W_X$、$A_X^-$、球根三型与 (2.4) |
| `a1-dual-group` | concept | 球簇对偶群与 L-群 | 19–22 | 基于根数据定义 $\check G_X$、distinguished morphism、Knop–Schalke 与 ${}^L G_X$ |
| `a1-boundary-degenerations` | concept | 边界退化与环面紧化 | 24–31 | 渐近锥、规范仿射退化、$X_\Theta$ 不变量、wonderful/toroidal 紧化与 Theorem 2.6 |
| `a1-distinction-plancherel` | concept | 区分与抽象 Plancherel 分解 | 38–41 | $X$-区分、Plancherel 数据、相对特征与 $X$-tempered |
| `a1-sv-local-conjecture` | concept | SV 局部谱猜想 | 41–43 | Conjecture 3.1 与纯内形式 Conjecture 3.4；测度类与 Arthur 包 |
| `a1-tempered-variety` | concept | 温和与强温和簇 | 43–54 | tempered 的矩阵系数/轨道积分判别、强温和、wavefront、Theorem 3.12、Conjecture 3.8 |
| `a1-ggp-local` | concept | GGP 局部猜想 | 55–58 | 正交 GGP 簇、分量群特征与 Theorem 3.14 |
| `a1-prasad-galois-pairs` | concept | Prasad 的 Galois 对猜想 | 59–69 | Galois 对称簇、Conjectures 3.16/3.18、Theorem 3.22、次数公式反例 |
| `a1-center-action` | concept | 中心作用与有限性条件 | 70–74 | $Z(X)$、$(Z\text{-fin})$、Lemma 3.24/3.26、Proposition 3.27、Conjecture 3.28 |
| `a1-smooth-asymptotics` | concept | 光滑渐近映射 | 77–84 | 指数映射、Theorem 3.30/3.31、Corollary 3.32 与有限性 |
| `a1-bernstein-maps` | concept | Bernstein 映射 | 84–85 | Theorem 3.34 的存在唯一、传递性与离散谱非正交分解 |
| `a1-scattering-operators` | concept | 散射算子与最连续谱 | 86–93 | Theorem 3.36、散射算子与 intertwining、相对 Satake 与 Theorem 3.40 |
| `a1-local-trace-formula` | concept | 局部迹公式方法 | 93–104 | Arthur 与 Waldspurger 的几何/谱侧；Theorem 3.46 与 GGP 重数公式 |
| `a1-ggp-global` | concept | 整体 GGP 与 Ichino–Ikeda | 109–113 | Conjecture 4.1、Conjecture 4.3、无分歧计算 (4.1) 与重数二讨论 |
| `a1-relative-characters` | concept | 相对特征与无分歧猜想 | 113–120 | 测度归一化、Hiraga–Ichino–Ikeda Plancherel 密度与 Conjecture 4.5 |
| `a1-sv-global-conjecture` | concept | SV 整体猜想 | 122–124 | (REG)/(MER)、Conjecture 4.6、周期形式与 q_φ 常数 |
| `a1-deriv-spherical-coroots` | derivation | 球余根来自对偶根 | 18–19 | 由 T/N/G 三型说明 $\Delta_X^\vee\subset\Phi^\vee|_{\check A_X}$ |
| `a1-deriv-local-trace-spectral` | derivation | 局部迹公式谱侧约化 | 101–103 | 由 Theorem 3.12 的部分逆把 $I_X(f)$ 约化到 Arthur 谱侧，识别出 $m_X(\pi)$ |

## 4. 术语对照

| 英文 | 中文（正式/暂译） |
|---|---|
| relative Langlands program (RLP) | 相对 Langlands 纲领（正式） |
| automorphic period | 自守周期（正式） |
| spherical variety | 球簇（正式） |
| spherical root / spherical coroot | 球根 / 球余根（暂译，本文惯用；亦作球根系单根/余根） |
| distinguished morphism | 区分态射（暂译；保留英文 distinguished morphism） |
| strong distinguished morphism | 强区分态射（暂译） |
| boundary degeneration | 边界退化（暂译） |
| asymptotic cone | 渐近锥（正式） |
| wonderful compactification | wonderful 紧化 / 奇妙紧化（暂译） |
| toroidal compactification | 环面紧化 / toroidal 紧化（暂译） |
| local structure theorem | 局部结构定理（正式） |
| distinction / X-distinguished | 区分 / $X$-区分（正式） |
| Plancherel decomposition / Plancherel measure | Plancherel 分解 / Plancherel 测度（正式） |
| relative character | 相对特征（正式） |
| X-tempered / strongly tempered | $X$-温和 / 强温和（暂译） |
| wavefront | wavefront / 波前型（暂译；正文保留英文） |
| weak Cartan decomposition | 弱 Cartan 分解（正式） |
| exponential map | 指数映射（正式） |
| smooth asymptotic map | 光滑渐近映射（暂译） |
| Bernstein map / $L^2$-asymptotic map | Bernstein 映射 / $L^2$ 渐近映射（暂译） |
| scattering operator | 散射算子（正式） |
| relative Satake isomorphism | 相对 Satake 同构（正式） |
| local trace formula | 局部迹公式（正式） |
| strongly cuspidal function | 强尖点函数（暂译） |
| weighted orbital integral | 加权轨道积分（正式） |
| weighted character | 加权特征（正式） |
| pure inner form | 纯内形式（正式） |
| relevant pure inner form | 相关纯内形式（暂译） |
| Galois symmetric variety | Galois 对称簇（正式） |
| duality involution | 对偶 involution（暂译） |
| generic L-parameter | 泛型 L-参数（正式/暂译） |
| Galoisian character | Galois 特征（暂译） |
| factorizable / strongly factorizable | 可因子化 / 强可因子化（暂译） |
| discrete series conjecture | 离散系列猜想（暂译） |
| central spherical variety | central 球簇 / 中心型球簇（暂译） |
| unfolding | 展开法（暂译） |
| Whittaker variety / Whittaker induction | Whittaker 簇 / Whittaker 诱导（正式） |
| theta series | theta 级数（正式） |
| Tamagawa measure | Tamagawa 测度（正式） |
| graded representation | 分次表示（暂译） |

## 5. 存疑、勘误与未覆盖

### 5.1 底本疑似排印/抽取问题
- 文本层存在系统性的字符替换（如 `[G]` 被抽成 `rGs`、`∈` 被抽成 `P`、括号与上下标断行），因此本卡所有 `quote` 均从单页文本中选取纯散文片段并经 NFKC+空白折叠核验；抽取噪声不属于底本排印错误。
- 可疑排印/拼写（按页面观察）：p.11 “condtion” 应为 “condition”；p.12 “horopherical” 应为 “horospherical”；p.24 “a families” 应为 “a family”；p.39 “Hermitan” 应为 “Hermitian”；p.86 “asuume” 应为 “assume”；p.94 “Let us us discuss” 多一 “us”；p.97 “stringly cuspidal” 应为 “strongly cuspidal”；p.99 “sontained” 应为 “contained”。
- p.17 (§2.2.7) 公式中“`A_X^-` 是 `A^-` 的像”的表述与 p.19 (§2.2.9) 的根数据定义均依赖 $G$ 分裂的约定；$G$ 非分裂时需按 §2.2.10 与 [120] 的解释处理。卡片按其分裂假设陈述。

### 5.2 存疑/需读者注意
- Conjecture 4.6 中的有理常数 $q_\varphi$ 原文未显式确定；Ben Zvi–Sakellaridis–Venkatesh [12] 的固定点数猜想只作为期望提及，不能当作已证。
- Conjecture 3.18 的最细形式在原文中仍带“$D$-扭转/分歧点”技术细节；本文只陈述离散系列情形，卡片据此不推广到非离散参数。
- Theorem 3.36 需要 wavefront、pSG 与“面单射”假设；原文指出面单射对多数非 wavefront 球簇失效（如 $GL_2\backslash SO_5$），卡片已在 pitfalls 标明。
- Theorem 3.46 证明中三重积分的绝对收敛原文未证明；卡片 derivation 的 `gaps` 与 theorem 的 `gap_note` 均保留。
- Conjecture 3.1 的测度类与 $\Phi_{\mathrm{temp}}(X)$ 的拓扑在原文以 Levi 分解与无分歧参数说明；非分裂群情形的 $L$-群定义采用 Knop 的强区分态射，原文本身称“是否这是球簇 $L$-群的好定义则有待观察”（§2.2.10）。

### 5.3 未覆盖内容
- §1.0.1–1.0.2 的例子只作概述（Jacquet–Langlands、Waldspurger、Harder–Langlands–Rapoport、Tunnell–Saito、局部 base-change）。
- §2.3.5–2.3.10 的法丛、toral 作用与 toroidal 轨道细节仅压缩进边界退化卡，未逐条展开；§2.2.11 的 Galois 对称簇对偶群计算（含 $GL_n$ 奇偶与 unstable base change）只作概述。
- §3.5.5–3.5.9 的 Galoisian 特征扭转、$z$-扩张归约、$GL_n$ 的 Kable–Matringe 定理细节与 $U_n$ 的 Feigon–Lapid–Offen 工作未单独写卡（Theorem 3.21 仅在卡片关键点提及）；§3.6.5 unfolding 例 $GL_2\backslash SO_5$ 未展开。
- §3.9 的 Radon 变换与 Theorem 3.38 的完整证明、§3.10.4–3.10.8 加权轨道积分/加权特征与 Wan 的 $\Gamma_{X-\mathrm{ell}}$ 构造、§4.3.2 的 Remarks (1)–(13)（Godement–Jacquet、L-monoids、Whittaker、Sakellaridis–Wang 等）仅部分在卡片中提及或跳过。
- Notation Index（pp.128–130）与 References（pp.131–137）未写卡。

## 6. 复核记录

- 2026-12-15 | sy02-158/concept/a1-tempered-variety | 修正 Conjecture 3.8 的 if/only-if 方向（原文 only if 方向容易证，即 $X$ tempered $\Rightarrow P_X=B$），key_points 与 pitfalls 同步改正（p.46）。
- 2026-12-15 | a1 全部卡（术语统一） | 依 `01_corpus_zh/数语规范/TERMS.tsv`：温和→缓增（含 title）、无分歧→非分歧、离散系列→离散序列；未改 slug/引文。
