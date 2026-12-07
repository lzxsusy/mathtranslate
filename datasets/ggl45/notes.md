# 第 45 篇 · Geometrization of Trace Formulas

> Edward Frenkel, Ngô Bảo Châu，arXiv:1004.5323（v1 2010-04-29，v2 2011-04-05，62 页，math.RT；v2 注释 “To appear in Bulletin of Mathematical Sciences”）。
> 本包：概念卡 9 张 + 推导卡 3 张，术语 32 条，精译 3 段，errata 6 条（1 条 high），判断轨迹 12 条（其中弯路 4 条）。
> 全部页码均为 PDF 页 = 印刷页（p003 页脚 3、p062 尾 62）。

## 0. 页码约定与记号

- `p.N` 指 PDF 第 N 页，与页脚数字一致；引文一律按 v2（2011-04-05）的式号。v1 无 §6.4，故 §6 的式号在 v1/v2 之间错位，卡片不与 v1 混用。
- 原文的 $K_{d,\rho}$ 是 $X_d$ 上平均后的核（算子），$K_\rho$ 是单点 Hecke 核；v2 起把球 Hecke 代数元素记作 $H_{d,\rho,D}$，以区别于算子 $K$。
- $\ol{\mc K}=\mb p_*(K)$ 是 v2 才引入的记号（函子 $K$ 的核），v1 直接写 $\mb p_*(K)$。

## 1. 一句话

把函数域上的迹公式“几何化”：先用 $X_d$ 上的平均算子 $\Kc_{d,\rho}$ 把迹写成 $\Bun_G$ 上的上同调，再猜想它在谱侧等于 $\Loc_{{}^{L}G}$ 上某个凝聚层的 $\RHom$（几何迹公式 6.1），并在相对版本里让 $L(\sigma,\ad,1)^{-1}$ 作为权因子自然出现（猜想 7.2）；$G=SL_2$ 与扭化环面的情形给出可检验的精确猜想（4.5）。

## 2. 文章骨架

| 节 | 页 | 一句话 |
|---|---|---|
| §1 Introduction | 1–6 | 陈述纲领：迹公式两边都应来自几何对象，$SL_2$ 与扭化环面给出可检验情形。 |
| §2 The right hand side | 6–20 | 构造 $\Bun_G$ 上的核 $\Kc_{d,\rho}$：Hecke 栈、对称幂、中间扩张、积分变换、范畴迹。 |
| §2.1–2.2 对偶群 / Hecke 栈 | 7–9 | ${}^{L}G=\hat G\rtimes\Gamma$ 与 $\Hc(X,G)\to X\times\Bun_G$ 的局部平凡化（仿射 Grassmann 纤维）。 |
| §2.3–2.4 对称幂 / 例子 | 9–12 | $X_d$ 上的链式 Hecke 栈 $\Hc^d_{[\mu]}$，以及 $\Gm$、非分裂一维环面的显式计算。 |
| §2.5–2.6 perverse 层 / 对称幂 | 12–17 | $\Kc_\rho$ 与 $\Kc_{d,\rho}$ 的构造（下降 + 中间扩张），并给出纤维上的显式公式 (2.25)(2.26)。 |
| §2.7 例子 | 17–18 | $SL_2$ 与扭化环面：$\Kc_{d,\rho_H}$ 分解为常值层块（此处有笔误 E1）。 |
| §2.8–2.9 积分变换 / 向量空间 | 18–20 | 平均函子 (2.29) 与“范畴迹” $\RHom(\Delta_!(\Ql),\ol{\mc K})$ 的实现 (2.32)。 |
| §3 Eigenvalues on Hecke eigensheaves | 20–28 | 在 Hecke 特征层上 $\Kc_{d,\rho}$ 的特征值 = $L$ 函数的系数（Lemma 3.2），并据此分离 Ramanujan 部分。 |
| §3.1–3.2 上同调 / $L$ 函数 | 20–22 | $\Hb^\bullet(X_d,\Lc_d)$ 的对称幂分解与生成函数即 $L$ 函数。 |
| §3.3 特征层 | 22–25 | 定义 3.1、(3.7) 与推论 3.3（$d$ 大于临界值时湮灭）。 |
| §3.4–3.6 常值层 / 分解 / $SL_2$ | 25–28 | 平凡表示的贡献 $\zeta$ 因子；Ramanujan 分离 (3.12)；$SL_2$ 与扭化环面的显式检验。 |
| §4 The moduli stack of G-pairs | 29–40 | 把 Higgs 丛的加法结构换成群：$G$-对模栈 $\Mc_{d,\mu}$ 与 Hitchin 型映射，猜想 4.1/4.2/4.5。 |
| §4.1–4.2 $G$-对 / Hitchin 纤维化 | 30–33 | $\Mc_{d,\mu}$ 的定义、$\Ac_{d,\mu}$ 的结构、$\Ac^{\rm ani}$ 上的 properness。 |
| §4.3 adélic 描述 | 33–34 | $(4.7)$：几何侧茎 = 轨道积分之和，这是与经典迹公式对接的桥。 |
| §4.4 $SL_2$ | 35–38 | 谱曲线 $Y_{D,b}$、判别式分层与 Prop 4.4（余维 $=\delta$）。 |
| §4.5–4.6 扭化环面 / 猜想 | 39–40 | $\Kc_{d,\rho_H}$ 分块与 Conjecture 4.5 的因式分解。 |
| §5 The geometric trace formula | 41–44 | 从 (5.1) 到 (5.9)：两边几何化身的第一个近似。 |
| §5.1–5.2 离散谱 / Lefschetz | 41–43 | $N_\sigma$ 的含义；为什么不能用 $H^\bullet(\Loc,\Delta^!\Delta^*)$（栈的 $\Delta^!$ 不可用）。 |
| §5.3 $\Kc_{d,\rho}$ | 43–44 | 用 D-模 $\F_{d,\rho}=\pi_!(\Tc_{d,\rho})$ 给出 (5.9)。 |
| §6 Categorical Langlands | 44–50 | 范畴等价 (6.2)、Wilson 函子相容性 (6.6)、由此“推出”几何迹公式 6.1、ABL 不动点公式的推广。 |
| §6.1–6.3 等价 / 函子 / 应用 | 44–48 | (6.4)$\Rightarrow$(6.10)；$\Cc(\Oc)=\Id$ 时退化到 $H^\bullet_{\rm dR}(\Bun_G)$（(6.12)）。 |
| §6.4 ABL | 48–49 | 分母消去 (6.13)$\Rightarrow$(6.16)，并猜想其对光滑导出栈成立（6.17）。 |
| §6.5 讨论 | 50 | 三个未决问题：$\Loc$ 的导出结构、两范畴的 $\RHom$、稳定化的几何类比。 |
| §7 Relative geometric trace formula | 50–60 | 用 Kuznetsov 型相对迹公式把 $L(\sigma,\ad,1)^{-1}$ 显式化，并给出 GL_1 的完整核对。 |
| §7.1–7.2 Whittaker / $\PGL_n$ | 51–54 | Whittaker 泛函与 (7.5)；$\PGL_n$ 用 Rankin–Selberg 得 (7.3)。 |
| §7.3–7.6 $\Bun_N^{\rm FT}$ / 猜想 / 应用 | 54–58 | $\Psi=\mb p_!(\Ecal_\Psi)[d_N-d_G]$、Conjecture 7.2、以及函子性下的 (7.20)。 |
| §7.7–7.8 $GL_2$ / GL_1 | 58–60 | $GL_2$ 的模空间描述；GL_1 情形算得 $q-1$，(7.23) 验证。 |

## 3. 主定理清单

| 编号 | 页 | 一句话 | 状态 |
|---|---|---|---|
| Lemma 2.1 | 14 | $\Lc_d[d]$ 是 $X_d$ 上 perverse 层，且是 $X_d^\circ$ 上局部系统的中间扩张。 | 引用+证明（small 性） |
| Lemma 2.2 | 16 | $\pi^d_\Hc$ 分层 small、纤维上分层 semi-small（引 [MV]）。 | 引用 |
| (2.32) | 19 | $\RHom(\Delta_!(\Ql),\ol{\mc K})$ 是“范畴迹” $\RHom(\Id,\Kc)$ 的具体实现。 | 证明 |
| Lemma 3.2 / (3.7) | 23 | $\Kc_{d,\rho}(\F_\sigma)\simeq\Hb^\bullet(X_d,\Lc_{\rho\circ\sigma,d})\otimes\F_\sigma$。 | 证明 |
| Corollary 3.3 | 25 | $d>(2g-2)\dim\rho$ 时 $\Kc_{d,\rho}(\F_\sigma)\equiv0$，除非 $\rho\circ\sigma$ 或其对偶含 $W_F$-不变向量。 | 证明 |
| (3.9)(3.10) | 26 | 平凡参数的迹：$\prod_i\zeta(s-i)^{\dim\rho_{\mu,i}}$；$GL_n$ 标准表示给 $\prod_{k=0}^{n-1}\zeta(s+k-\tfrac{n-1}{2})$。 | 计算 |
| (3.12) | 26 | Ramanujan 部分按 ${}^{L}G$ 的 Levis 分解。 | 论证（待稳定化） |
| Conjecture 4.1 | 33 | $\Delta_\Hc^*(K_{d,\rho})$ 是纯 perverse 层。 | 猜想 |
| Conjecture 4.2 | 33 | $(h^{\rm st}_{d,\mu})_*\Delta_\Hc^*(\Kc_{d,\rho})^{\rm st}$ 的任一单 perverse 成分支撑为 $\Ac_{d,\mu}$。 | 猜想 |
| Lemma 4.3 (Martens) | 36 | $\dim(X_d\times_{\Pic_d}X_d)=d$（$d\le g-1$）、$=2d-g$（$d\ge g$）。 | 引用 |
| Proposition 4.4 | 38 | $\Ac_{d,\mu}(\delta)$ 在 $\Ac_{d,\mu}$ 中余维 $=\delta$。 | 证明 |
| (4.10) | 37 | $\delta(D,b)=\sum_x\lfloor n_x/2\rfloor$。 | 定义 |
| Conjecture 4.5 | 39 | 扭化环面：$\RG_c(\Ac,(h^{\rm st})_*\Delta^!\Kc^{\rm st})\simeq\RG_c(\Bun_H^0)\otimes\RG_c(\Ac_{d,\rho_H})^\tau$。 | 猜想 |
| Conjecture 6.1 / (6.10) | 47 | $\RHom(\Delta^*\Delta_*(\Oc),\F_{d,\rho})\simeq\Hb^\bullet(\Bun_G,\Delta^!(\ol{\mc K}_{d,\rho}))$。 | 猜想 |
| (6.12) | 47 | $\Kc=\Id$ 时退化为 $\Hb^\bullet_{\rm dR}(\Bun_G)$。 | 引用 [T,NS,HS]+GL_1 验证 |
| Conjecture 6.2 / (6.17) | 49 | 栈上的 ABL 不动点公式。 | 猜想 |
| Conjecture 7.1 | 52 | generic $L$-包里恰有一个 $\pi$ 使 $W_\Psi(f_\pi)\ne0$，且 $\|W_\Psi\|^2\|f_\pi\|^{-2}=q^{d_N-d_G}L(\sigma,\ad,1)^{-1}|S_\sigma|^{-1}$。 | 猜想（$SL_n$ 已证） |
| Conjecture 7.2 / (7.11) | 55 | $\Hb^\bullet(\Loc_{{}^{L}G},\F_{d,\rho})\simeq\RHom_{\Bun_G}(\Psi,\Kc_{d,\rho}(\Psi))$。 | 猜想 |
| (7.12) | 56 | $\Cc(\Oc)=\Psi$（Drinfeld 建议）。 | 建议 |
| (7.23) | 59 | GL_1：$q^{-(g-1)}\tilde\zeta(1)^{-1}\#\{\sigma\}=q-1$。 | 验证 |

## 4. 与库内已译文献的接口

| 篇 / 数据集 | 库内对象 | 接口 |
|---|---|---|
| datasets/bdh（Beilinson–Drinfeld 专著） | `bdh/concept/hecke-stack-and-functor`、`bdh/concept/hecke-eigensheaf` | 本篇 §2.2 的 Hecke 栈纤维 = 仿射 Grassmann；§3.3 的特征层定义与 BD §5.2 的 $T^\chi_x(M)\cong M\boxtimes V^\chi(x)$ 同源。 |
| datasets/glc（陈麟讲义） | `glc/concept/averaging-functor`、`glc/concept/categorical-trace` | (2.29) 是 [FGV2] 的 $\Av_E^d$ 的推广；(2.32) 即讲义里的“范畴迹”。 |
| datasets/satake17 | `satake17/concept/mirkovic-vilonen`、`satake17/deriv/mv-homology` | Lemma 2.2 引的 [MV] 分解（半无限轨道、分支计数）。 |
| datasets/ngo08（Ngô 基本引理） | `ngo08/concept/anisotropic-open`、`ngo08/concept/discriminant` | §4.2 的 $\Ac^{\rm ani}$、§4.4 的判别式分层与轨道积分的 properness 同构于 [N2]。 |
| datasets/kw06（Kapustin–Witten） | `kw06/derivations/gno-to-langlands`、`kw06/derivations/eigenbranes` | 范畴 Langlands（§6.1）在物理侧的来源（S-对偶 / 镜像对称）；本篇只作一句说明，不做物理展开。 |
| datasets/gtgl15 | `gtgl15/concept/spectral-cover` | §4.4 的谱曲线 $t^2-bt+\1_{2D}=0$ 与分歧判别式。 |
| txt/43（Hausel 综述） | `out/43_ggl43` notes | 同系列综述，可对照 Hitchin 纤维化的叙述层次。 |

说明：TASK/XREF 列出的 01/02/06/11/16/23/28/36 在本仓 `out/` 下并无对应卡包（`out/` 只有 03–05、07–44 与本包 45）；上面引用的是发布仓 `datasets/` 里实际存在的成品卡，篇目以实际核对过的为准，未编造不存在的包。

## 5. 核对与勘误

外部校核按 BRIEF §9 的三源定则进行：本篇之外再取两处独立出处，逐条比对公式与编号。核对方式：①用 v2 的 TeX 源（`external/src/v2/geom-trace-replaced.tex`）逐式复核印刷文本是否为 OCR 假象；②与库内已译成品卡及同系列论文对照；③数学自洽复算（维数、$q$ 的幂、$\zeta$ 的归一化）。

### 外部来源

| 来源 | 定位 | 核对结论 |
|---|---|---|
| arXiv:1003.4578（[FLN]，Frenkel–Langlands–Ngô，法文） | §2 首个 lemme 的编号式 `\label{RL.2.2}` | 与本文 Lemma 3.2 (3.7) 同一命题的“函子版”：$\mathbb K_{\rho,d}(F)=F\otimes S^dH^*_c(U,\Lc_\rho(\sigma))$；其证明明言把层论等式留给 [FN]，两篇互补，**一致**。 |
| v2 TeX 源 `geom-trace-replaced.tex`（arXiv 源码包） | §6.4、§2.9、§4.5、参考文献 | 确认 $\Delta^*\Delta_*$ 的书写次序、$\ol{\mc K}=\mb p_*(\mc K)$ 为 v2 新记号、§6.4 整节为 v2 新增；据此把 p43 的 `q^{1/2}_{xx}`、p36 的 `b_2=12D` 判为 OCR 假象（TeX 为 `q_{x_i}`、`1_{2D}`），不写进 errata。 |
| 库内 `datasets/bdh` 的 `bdh/concept/hecke-stack-and-functor`（BD §5.2） | Hecke 栈的两 torsor 定义与纤维 | 与 (2.4)、§2.2 的 $\Hc\to\Hc'$ 同构叙述**一致**；BD 用“除一点外同构”的表述，本文用 $\inv_x(E,E')\le\mu$，等价。 |
| 库内 `datasets/glc` 的 `glc/concept/averaging-functor` | $\Av_E^d$ 的定义与 $[dk](dk/2)$ 归一化 | 与 (2.29) 的移位与 Tate 扭**一致**（本文把 $L_E^d$ 换成 $\Kc_{d,\rho}$）。 |
| 库内 `datasets/ngo08` 的 `ngo08/concept/anisotropic-open` | Hitchin 底空间与各向异性开集 $A^{\rm ani}$ | 与 §4.2 的 $\Ac^{\rm ani}_{d,\mu}$ 角色**一致**；$G$-对版本只是把 $\f g$-值换成了群值。 |
| 库内 `datasets/satake17` 的 `satake17/deriv/mv-homology` | [MV] 的 $\Hb^k(\Gr;\Aa)$ 分解 | Lemma 2.2 对 [MV] 的引用**一致**（分层 small / 纤维 semi-small）。 |
| arXiv abs 页 1004.5323 | 版本、页数、分类、注释 | v1 2010-04-29、v2 2011-04-05、62 页、math.RT；“To appear in Bulletin of Mathematical Sciences”与 v2 首页注**一致**。 |

### 版本差异（v1 → v2）

1. **新增 §6.4**（Atiyah–Bott–Lefschetz 与栈的不动点公式，(6.13)–(6.17)、Conjecture 6.2）——v1 的 §6 从 §6.3 直接跳到 §6.5。
2. **引入 $\ol{\mc K}=\mb p_*(\mc K)$** 并全文改写 (5.5)(5.9)(6.8)–(6.12)(6.17) 的写法；v1 在 §5.2 用的是“$H^\bullet(\M_{1,x},\Delta^!_{\Hc,x}(K_{\rho,x}))$”这种单点表述，v2 换成 $\RHom$ 表述并补了“$\Loc$ 是栈，$\Delta^!$ 有困难”的整段说明。
3. **改名** $\Kc_{d,\rho,D}\to H_{d,\rho,D}$（球 Hecke 代数元素，避免与算子 $K$ 混用）。
4. **修 §4.5**：$\theta:\Oc_{X'}(D_1-\tau(D_1))\to\Oc_{X'}$ 改为 $\theta:L(D_1-\tau(D_1))\to L$，并把 Hitchin 底的描述改写成“$D_1$ 上的下降数据”版本。
5. 措辞与著录：`we begin in by` → `we begin by`；[FLN] 由 preprint 改为 `Ann. Sci. Math. Québec 34 (2010) 199–243`；新增 [BFN]、[Il]、[K] 三条文献；致谢加 NSF DMS-1000356。
6. **两版都保留**的疑点即下面的 E1 与 E5，故不是 OCR 假象。

### 勘误

以下 6 条按 BRIEF §9.3 记录；置信度只有 E1 达到 high（两处独立冲突 + 本篇内部不自洽），其余为编辑部级的 medium/low，卡片按“保留原文 / 订正后引用”两种方式分别处理，且都在 `errata.tsv` 留痕。

- **E1（high，已 fixed）** p.18 §2.7：原文 `\wF_{\rho_H}=\wF_0\oplus\wF_1, where \wF_1=\Ql|_{\Hc_0} … and \wF_2=\Ql|_{\Hc_1}` ——和式只有两项却出现 $\F_2$，且 (2.13) 只给出 $\Hc_0,\Hc_1$ 两个分支。**依据1**：本篇 p.39 (4.11) 与 §4.5 开头把 $\rho_H=\rho_0\oplus\rho_1$ 按 $d_0+d_1=d$ 分成 $\Bun_H\times X_{d_0}$ 与 $\Bun_H\times X'_{d_1}$ 两族；**依据2**：BD §5.2（`bdh/concept/hecke-stack-and-functor`）环面 Hecke 栈按修改所在分量分类，恰两个分量。订正为 $\F_0=\Ql|_{\Hc_0}$、$\F_1=\Ql|_{\Hc_1}$。影响卡 `ggl45/concept/twisted-torus-trace-conjecture` 已加 `corrections`。
- **E2（medium，open）** p.31 §4.2：`A point a ∈ A_E` ——$A_E$ 全文无定义，同页上一段定义的是 $\Ac_D$。订正 `A_D`。
- **E3（low，open）** p.44 §5.3：`end of "geomeric trace formula"` 拼写。订正 `geometric`。
- **E4（low，open）** p.37–38 Prop 4.4 证明：`E_− = div(E)_−` 应为 `div(b)_−`（同句前半已写 $E_+=\div(b)_+$，$E$ 在本文记号中不是函数）。影响卡 `ggl45/deriv/codim-strata-discriminant` 已加 `corrections`。
- **E5（low，open）** p.60–62 参考文献：两个 `\bibitem` 都用标签 `[S]`（Sarnak 与 Shafarevich），后者覆盖前者；p.55 正文 `\cite{S}` 指 Sarnak。建议拆为 `[S]`/`[Sh]`。
- **E6（low，open）** p.31 §4.2：`A_D ≃ ⊕_i H^0(X,O_X((m_i+1)D)` 缺右括号（同式在 p.32 复述时闭合）。

未记为 errata 的两处：p.43 的 `q^{1/2}_{xx}`（TeX 为 `q_{x_i}`）与 p.36 的 `b_2=12D`（TeX 为 `1_{2D}`），经 v2 源核对为 OCR 假象，属提取层错误，不进 errata。

### XREF 五项动作回填

1. **主定理陈述与符号**：§3 节清单逐条对过 (3.7)(3.9)(3.10)(3.12)；$K$/$H$ 的区分按 v2 统一（导因于 v1→v2 改名）。
2. **关键公式的系数/符号/指数**：(2.29) 的 $[d](d)$ 归一化与 [FGV2]/`glc` 一致；(6.13)→(6.16) 的 $\det$ 消去已复算；(7.23) 的 $q^{-(g-1)}$ 与 $\tilde\zeta(1)^{-1}$、$\#\{\sigma\}$ 三处 $q$ 幂已逐项记账，结果 $q-1$ 自洽。
3. **命题编号与交叉引用**：v2 新增 §6.4 导致 §6 式号整体后移，卡片一律以 v2 为准；(5.9)→(6.8)→(6.10) 的引用链已核。
4. **数值/维数一致性**：$\dim\Ac_{d,\mu}=2d-g+1$ 与 Prop 4.4 的 $2d-g-\delta$ 相减得余维 $\delta$；$d_N=-(g-1)(4\langle\rho,\check\rho\rangle-\dim N)$ 代入 $\PGL_n$ 得 $n(n-1)(2n-1)/6$，与 §7.2 一致。
5. **记号前后一致**：$\ol{\mc K}$、$\F_{d,\rho}$、$\Tc_{d,\rho}$、$\Psi$、$\Bun_N^{\rm FT}$ 五个新记号逐个定位首次出现页，卡片中未混用 v1 写法。

## 6. 不懂

1. **§4.2 的稳定性条件**：本文只写“存在 proper over $\Ac_{d,\mu}$ 的开子栈 $\Mc^{\rm st}_{d,\mu}$，依赖稳定性，但上同调应无关”，没有给出稳定性的定义。我无法判断 $\Mc^{\rm st}$ 是否就是 [N2] 的 $\f g$-Hitchin 版本的稳定约化，也无法验证“上同调无关”这句话。
2. **§2.9 的技术问题**：$\Mc_d$ 非有限型，需要与 Arthur 截断对应的稳定性条件才能定义 $\RG_c$；本文明确“不考虑稳定性”，所以 (2.36) 的“Frobenius 迹 = (2.3)”在严格意义上是形式陈述。我不知道截断在几何侧的正确类比是什么。
3. **Lemma 2.2 的“分层 small”到底指哪一层**：原文引 [MV] 说 $\pi^d_\Hc$ 分层 small、限制到纤维上分层 semi-small，但 $\Hc^d_{[\mu]}$ 的分层是按 $[\mu]$ 的哪些面取的，文中没有逐条写清；我只能照抄结论。
4. **$m_\sigma(\rho)$ 与 $|S_\sigma|$ 的关系**：§3.5 用 $m_\sigma(\rho)$、§7.1 用 $|S_\sigma|$，两者都应来自 $L$-包的重数，但文中没有给出二者的换算；我按“$m_\sigma(\rho)$ = 平凡表示重数、$|S_\sigma|$ = 中心化子的阶”分开使用，未敢合并。
5. **$\Cc(\Oc)=\Psi$ 的唯一性**：§7.5 只给“若成立则与 $\RHom_{\Loc}(\Oc,\O_\sigma)=\C$ 相符”的动机，没说 $\Psi$ 是否被这条性质唯一确定；我把它当作“建议 + 一致性检验”而非定义。
6. **E1 订正后的下游影响**：$\F_0/\F_1$ 的编号只影响 §2.7 的一句与 §4.5 的两族对应，但我没有找到原文别处引用 $\F_2$，故无法确认作者本意是否为“三个分量”（若有第三分支，则 (2.13) 也需改）。按“最小改动”取两分量。
