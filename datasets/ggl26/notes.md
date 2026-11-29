# 第 26 篇 · 四维拓扑规范理论中的曲面算子与朗兰兹对偶

- 作者：A. Kapustin, K. Setter, K. Vyas（Caltech）
- arXiv:1002.0385v1（2010-02-02，hep-th，仅 v1）
- 页数：61（PDF 页序；印刷页 = PDF 页 − 1）
- 卡片：概念 9 张、推导 4 张（`cards/concepts/`、`cards/derivations/`）

## 0. 页码约定

本文所有 `p.N` 都指 **PDF 第 N 页**。p001 是标题页（页脚 1），p002 页脚 1，p003 页脚 2，…，p043 页脚 42，p061 页脚 60。
卡片 `sources.pages` 与 `anchor` 用同一套编号；印刷页号只在引用外部文献时使用。

## 1. 一句话

GL 扭化 $\mathcal N=4$ 规范理论的余二维曲面算子按扭化参数 $t$ 组织成 2-范畴：$t=i$ 时用 gauged Rozansky–Witten 模型的 module categories 完整描述，$t=1$ 与 $t=0$ 只在 abelian 情形给出分类；Montonen–Olive 对偶把 $t=i$ 的 $G$ 理论与 $t=1$ 的 ${}^LG$ 理论的 2-范畴等同，给出几何 Satake 对应的 2-范畴化，并为局部量子几何 Langlands 提供舞台。

## 2. 文章骨架

| 节 | PDF 页 | 一句话 |
|---|---|---|
| 1 Introduction | 2–4 | 曲面算子 = 圆上紧化 3d TFT 的边界条件；$t=i$ 是 gauged RW，$t=1,0$ 只做 abelian；$t=0$ 对应量子几何 Langlands |
| 2 TFT, categories and 2-categories | 4–13 | 2d TFT 的边界条件/壁/缺陷线；3d 边界条件 2-范畴；4d 曲面算子 2-范畴及 monoidal/braided 结构 |
| 3 Review of the GL-twisted theory | 13–14 | 场内容、BRST 变换、作用量、典范参数 $\Psi$；Gukov–Witten 算子的奇点与参数 |
| 4 Surface operators at $t=i$: abelian | 14–22 | $U(1)$ 圆上约化 = RW$(T^*[2]\mathbb C^*)$ × B 型 3d 规范理论；GW 算子 = skyscraper；体线算子 = $D^b_{\mathbb C^*}(\mathrm{Coh}\,\mathbb C[2])$ |
| 5 Surface operators at $t=i$: nonabelian | 22–25 | 非阿贝尔约化 = gauged RW，靶 $T^*[2]G_{\mathbb C}$（猜想）；distinguished/GW 边界的 brane 范畴；体线算子 |
| 6 Surface operators at $t=1$ | 26–38 | gauge/matter 两部门各取 D/N；四类 DD/NN/DN/ND；3d 电磁对偶配对；$t=1$ 的 2-范畴猜想 |
| 7 Surface operators at $t=0$ | 38–43 | gauge 部门含周期 $A_4$ 与拓扑项；四类边界；ND = Gukov–Witten；体线算子 = $D^b(\mathrm{Coh}\,\mathbb C[2])$ |
| 8 Conclusions | 43–44 | Montonen–Olive 给 2-范畴等价；几何 Satake 的 2-范畴化；$t=0$ 的局部/整体量子几何 Langlands |
| A B-type topological gauge theory in 2d | 44–46 | 2d B 型规范理论；brane 范畴 = 有限维 graded 表示 |
| B The gauged B-model | 46–49 | 与 B-模型耦合；等变复形/超联络；$G$-resolution 下 brane 范畴 = $D^b_{G_{\mathbb C}}(\mathrm{Coh}\,X)$ |
| C B-type topological gauge theory in 3d | 49–52 | Blau–Thompson 理论；线算子 = $\Lambda^\bullet(\mathfrak g)$ 上的等变 DG-模；圆上约化 |
| D The gauged Rozansky–Witten model | 52–53 | 作用量、矩映射、local observables 的上同调 |
| E GL-twisted theory at $t=i$ on a circle | 53–56 | 显式约化到场重定义、BRST、作用量；靶 $T^*[2]\mathfrak g_{\mathbb C}$ 与整体猜想 |
| F A-type topological gauge theory in 2d | 56–60 | A 型 2d 规范理论；$G=U(1)$ 时同构于靶 $\mathbb C[2]$ 的 B-模型 |

## 3. 主命题清单

| 编号 | 位置 | 命题 |
|---|---|---|
| S1 | p.13 §3, eq (1) | GL 扭化的 BRST 变换与作用量；$t\ne\pm i$ 时 $S=\delta\int V-\frac{\Psi}{4\pi i}\int\operatorname{Tr}F\wedge F$，$\Psi=\frac{\theta}{2\pi}+\frac{4\pi i}{e^2}\frac{t^2-1}{t^2+1}$ |
| S2 | p.14 §3 | Gukov–Witten 曲面算子：$A=\alpha d\theta$、$\varphi=\beta dr/r-\gamma d\theta$，$(\alpha,\beta,\gamma)$ 模 $W$，另带 $\eta\in{}^LT$ 的相位 |
| S3 | p.16–17 §4.2 | RW$(T^*[2]\mathbb C^*)$ 的边界条件 = 复 Lagrangian；保 ghost number 后只有零截面/纤维；$V_{X_0X_0}\simeq D^b(\mathrm{Coh}\,\mathbb C^*)$ |
| S4 | p.19–20 §4.4 | 两部门合并：distinguished 边界的 monoidal 范畴为 $D^b_{\mathbb C^*}(\mathrm{Coh}\,\mathbb C^*)$；GW 算子 = $h=h_0$ 处的 skyscraper |
| S5 | p.21 §4.5 | $t=i$ 的体线算子范畴 = $D^b_{\mathbb C^*}(\mathrm{Coh}\,\mathbb C[2])$；Wilson 线 = 结构层 $\mathcal O$，endomorphism 为 $\mathbb C[\sigma]$ |
| S6 | p.23 §5.1 | 非阿贝尔圆上约化 = gauged RW；局部靶 $T^*[2]\mathfrak g_{\mathbb C}$，整体靶猜想 $T^*[2]G_{\mathbb C}$ |
| S7 | p.24 §5.2–5.3 | 半单共轭类 $C$ 的 GW 算子 ↔ $N^*[2]C$，线算子范畴 $D^b_{G_{\mathbb C}}(\mathrm{Coh}\,N^*[2]C)$；体线算子 = $D^b_{G_{\mathbb C}}(\mathrm{Coh}\,\mathfrak g^*_{\mathbb C}[2])$ |
| S8 | p.25 §5.4 | 一般曲面算子 = distinguished 边界的 monoidal 范畴 $D^b_{G_{\mathbb C}}(\mathrm{Coh}\,G_{\mathbb C})$ 上的 module category（猜想） |
| S9 | p.28–29 §6.2.2 | $t=1$、gauge Neumann 边界：A 型 2d 规范理论的 brane 范畴 = $D^b(\mathrm{Coh}\,\mathbb C[2])$ |
| S10 | p.38 §6.5 | $t=1$ 的曲面算子 2-范畴 = $S^1$ 上 $U(1)$-等变 monoidal DG-范畴的 sheaf 及其 module categories（猜想；首句误写 $t=0$，见 E1） |
| S11 | p.43 §7.4.4 | $t=0$、$U(1)$ 的体线算子范畴 = $D^b(\mathrm{Coh}\,\mathbb C[2])$；无 Wilson/'t Hooft 线 |
| S12 | p.43–44 §8 | Montonen–Olive ⇒ $\mathcal C_{t=i}(G)\simeq\mathcal C_{t=1}({}^LG)$，兼容 braided monoidal 结构；几何 Satake 的 2-范畴化 |

## 4. 与库内已译文献的接口

| 库内篇 | 接口点 | 差别 |
|---|---|---|
| 01（kw06，电磁对偶与几何 Langlands，67 卡） | 直接引用 [15]：GL 扭化、典范参数 $\Psi$、$S$-对偶 $\tau\mapsto-1/(n_{\mathfrak g}\tau)$、Wilson/'t Hooft 与 brane 词典 | kw06 以 4d 体算子与 2d 紧化为主；本文以余二维曲面算子与 3d 边界条件为主，并把 $t=i$ 的 2-范畴写成 module categories |
| 02（Gukov–Witten，规范理论、分歧与几何 Langlands） | 直接引用 [9]：Gukov–Witten 曲面算子的奇点、参数 $(\alpha,\beta,\gamma,\eta)$、$t=i$ 与 $t=1$ 的相关性 | 02 从 Hitchin 模空间与分歧出发；本文把 GW 算子放进 2-范畴，并用 RW/规范理论的边界条件重新解释 |
| 06（Witten，镜像对称、Hitchin 方程与 Langlands） | 未直接引用；§6.4 的 2d mirror symmetry（Fukaya–Floer$(T^*S^1)\leftrightarrow D^b(\mathrm{Coh}\,\mathbb C^*)$）与 06 的 A/B-膜词典同源 | 06 是 Hitchin 模空间的镜像；本文只用到 $T^*S^1/\mathbb C^*$ 的 toy model |
| 11（Witten，量子力学路径积分的新视角） | 未引用；本文依赖 TFT 的函子性与微扰精确性，不走 11 的路径积分定义路线 | 11 讨论量子化/测度；本文的 3d 约化不需要显式测度 |
| 16（Frenkel–Witten，几何内窥与镜像对称） | 未引用；只在 ${}^LG$、Langlands 对偶群的记号层面相关 | 16 的内窥/镜像对称与本文的 2-范畴化没有直接交集 |
| 23（Gaiotto–Witten，四维规范场论中的纽结不变量） | 未引用；同用 4d $\mathcal N=4$ 与 line operators，但本文是 GL 扭化而非 $N=2$ 类 $S$ 理论 | 23 的 line operators 在 4d 体；本文把它们当作曲面算子的自同态 |
| 28（Beilinson–Drinfeld，Hitchin 可积系统的量子化） | 未引用；module category / Hecke 特征层的语言与 28 的 D-模量子化相关 | 本文不涉及 Hitchin 量子化，只把 module category 当作边界条件的代数包装 |
| 36（Frenkel，朗兰兹纲领与共形场论讲义） | 未引用；术语定名（geometric Langlands、Hecke eigensheaf）参照 36 | 36 的整体图景不含 2-范畴化；本文的 geometric Satake 2-范畴化是新增内容 |

## 核对与勘误

### 外部来源

| 来源 | 定位 | 核了什么 |
|---|---|---|
| Kapustin–Witten, hep-th/0604151（库内 01） | §3.5, eq (3.50)–(3.51), p.35–36 | $\Psi=\frac{\tau+\bar\tau}{2}+\frac{\tau-\bar\tau}{2}\frac{t-t^{-1}}{t+t^{-1}}$ 与本文式(1) 的 $\Psi=\frac{\theta}{2\pi}+\frac{4\pi i}{e^2}\frac{t^2-1}{t^2+1}$ 逐项一致（$\frac{\tau+\bar\tau}{2}=\frac{\theta}{2\pi}$，$\frac{\tau-\bar\tau}{2}=\frac{4\pi i}{e^2}$，$\frac{t-t^{-1}}{t+t^{-1}}=\frac{t^2-1}{t^2+1}$）；拓扑项系数 $-\frac{\Psi}{4\pi i}$ 一致 |
| Setter, Caltech PhD thesis 2013（DOI 10.7907/RK2P-2H81） | §6.4.4, p.79（PDF p.89）；§6.5.3.4, p.83 | 同一命题写作 "the 2-category of surface operators at $t=1$"，确认本文 §6.5 首句的 $t=0$ 是笔误；$t=0$ 的体线算子范畴同样写作 $D^b(\mathrm{Coh}\,\mathbb C[2])$ |
| Gukov–Witten, hep-th/0612073（库内 02） | §2, eq (2.2), p.5–6 | $A=\alpha d\theta$、$\varphi=\beta dr/r-\gamma d\theta$；$(\alpha,\beta,\gamma)$ 模 $W$；$\alpha$ 由 cocharacter 格平移；$\eta$ 的四元组见 Kapustin 0811 §6.2 |
| Kapustin, arXiv:0811.3264 | §6.1, p.13；§6.2, p.14 | $t=0$ 时没有 Wilson 型体线算子、也没有 disorder 型体线算子；Gukov–Witten 四元组 $(\alpha,\beta,\gamma,\eta)$，$\eta\in{}^LT$；曲面算子上的线算子可以存在 |
| nLab, "geometric Langlands correspondence" | §Relation to S-duality | Kapustin–Witten TQFT 把几何 Langlands 实现为 S-对偶；Wilson ↔ electric eigenbrane，'t Hooft ↔ magnetic eigenbrane 的词典 |
| 库内 `datasets/kw06` 卡 | `kw/concept/wilson-operator`、`kw/concept/thooft-operator`、`kw/concept/s-duality`、`kw/concept/topological-twist` | Wilson 线 $\operatorname{Tr}_R P\exp(-\oint(A+i\varphi))$；'t Hooft 按 ${}^LG$ 的表示分类；$S:\tau\mapsto-1/(n_{\mathfrak g}\tau)$；GL 扭化把超荷变成标量 |

### 勘误

**E1（high，fixed）** p.38 §6.5 首句 "the 2-category of surface operators at $t=0$" 应为 $t=1$。依据1：本篇 §6 与 §6.5 的标题都写 "at $t=1$"，p.43 §8 明说 "For $G=U(1)$ we proposed a similar description at $t=1$"，且 §7.4.2 的 $t=0$ NN 范畴是 $S^1$ 换成 $\mathbb R$ 的等变可构造层，不是 $S^1$。依据2：Setter thesis 2013 §6.4.4（p.79）同一段写作 "at $t=1$"。已在推导卡 `ggl26/deriv/t-1-abelian-em-duality` 的 `corrections` 登记。

**E2（high，fixed）** p.22 §4.5 "using the formulas of appendix 2" 应为附录 B。依据1：本篇附录只有 A–F（p.44–60），没有编号 2；超联络 $N$ 的公式就在附录 B（p.47–48）。依据2：Setter thesis 2013 §A.3（p.75–76）同一处引 "Section A.3"（其附录 A 即 gauged B-model）。已在概念卡 `ggl26/concept/line-operators-wilson-lines` 的 `corrections` 登记；该处不影响公式本身。

其余 5 项已核一致，未发现笔误：(a) 式(1) 的 $\Psi$ 与拓扑项系数（KW06 eq 3.50–3.51）；(b) 式(2) 的 $-2\pi/e^2$（由 4d $-\frac{1}{2e^2}\int F\wedge F$ 与 $x_4$ 周期 $2\pi$ 直接算）；(c) $T^2$ 的辛面积 $4\pi^2/e^2$ 与 $S\mapsto4\pi^2/S$；(d) $t=i$ 的 BRST 与附录 E 的场重定义自洽；(e) Gukov–Witten 参数与 GW06 eq (2.2)、Kapustin 0811 §6.2 一致。

p.21 的 $V[-2]\otimes\mathcal O\to V\otimes\mathcal O$ 与 "shift by $-2$ is needed so that the cochain map has total degree 1" 读起来与 $\sigma$ 的 degree 2 不符；但 Setter thesis 2013 §5 保留同一写法，找不到第二处独立反证，故**不判 errata**，记入「不懂」。

### XREF 五项动作回填

| # | 核什么 | 结论 |
|---|---|---|
| 1 | 主定理的陈述与符号 | $t=i$：$\mathcal C\simeq$ $D^b_{G_{\mathbb C}}(\mathrm{Coh}\,G_{\mathbb C})$ 上 module categories（S8）；$t=1$（abelian）：$S^1$ 上等变 monoidal DG-范畴的 sheaf（S10）；$t=0$（abelian）：体线算子 $D^b(\mathrm{Coh}\,\mathbb C[2])$（S11）。与摘要、Setter thesis §6.4.4/§6.5.3.4 一致；唯一冲突是 §6.5 首句的 $t=0$（E1） |
| 2 | 关键公式的系数/符号/指数 | 式(1) 与 KW06 (3.50)–(3.51) 逐项一致；式(2) 由 4d 拓扑项直接算得 $-2\pi/e^2$；$T^2$ 面积 $4\pi^2/e^2$、$S\mapsto4\pi^2/S$ 自洽；$t=i$ 的 BRST 与附录 E 的 $\tau,\sigma$ 重定义自洽 |
| 3 | 命题编号与交叉引用 | 式号 (1)–(20) 在正文/附录中顺序使用；§6.5 的 $t=0$ 是笔误（E1）；p.22 的 "appendix 2" 是笔误（E2）；§7.4 的 DD/NN 字母与 4d 奇点类型的对应有疑问，但不足以判错，记入「不懂」 |
| 4 | 数值/维数一致性 | $T^2$ 面积 $4\pi^2/e^2$；$S=4\pi^2/e^2\mapsto S'=4\pi^2/S$；$t=\pm1\Rightarrow\Psi=\operatorname{Re}\tau$，$t=\pm i\Rightarrow\Psi=\infty$；$N^*[2]C$ 的 fiber 维数 = $\dim G_{\mathbb C}-\dim C$，与余法丛一致 |
| 5 | 记号与前后定义 | $t,\tau,\Psi,\sigma,h,\mathbb C[2],D^b_G,N^*[2]C$ 在 §3–§8 与附录 B/E 中同义；p.19 "graded finite-dimensional representations of $\mathbb C^*$" 与 p.18 的 $U(1)$ 表示在代数意义下等价；$T^*[2]\mathfrak g_{\mathbb C}$ 与 $T^*[2]G_{\mathbb C}$ 的区别（局部/整体）已在卡中标注 |

## 6. 不懂 / 存疑

1. **p.21 的 $V[-2]$**：$\sigma$ 的 ghost degree 为 2，把 $V$ 整体平移 $-2$ 似乎不能把"乘 $\sigma$"的映射变成总 degree 1；Setter thesis 2013 仍保留同一写法，可能是我们对 graded module 的 total degree 约定理解不同。卡中只引用"skyscraper 可由自由解表示"的结论，不依赖该 shift 的算术。
2. **§7.4 的 DD/NN 字母**：7.4.1 的 DD 说 $\varphi$ 有固定奇点、$A$ 的 holonomy 自由涨落；7.4.2 的 NN 说 $A$ 有固定奇点、$\varphi$ 自由。若按 §6.4 的"第一字母 = gauge，第二字母 = matter"读，字母顺序似乎翻转。考虑到 3d 边界条件与 4d 奇点的对应会因电磁对偶而交换，未敢判错；卡中只取范畴结论，不依赖字母命名。
3. **braided monoidal 2-范畴的严格定义**：p.12 footnote 只引 [10] 并说 4d TFT 给出的 braiding 可逆；本文没有给出完整公理，S12 的"兼容 braided 结构"只能按原文的断言理解。
4. **附录 E 的矩映射归一化**：$\mu_3=-\frac{i}{2}([\bar\sigma,\sigma]+[\bar\tau,\tau])$、$\mu_+=i[\sigma,\tau]$、$\mu_-=-i[\bar\sigma,\bar\tau]$ 只按"与 $\Omega=\operatorname{Tr}d\sigma d\tau$、$J=\frac{i}{2}\operatorname{Tr}(d\sigma d\bar\sigma+d\tau d\bar\tau)$ 相容"核对，没有逐项验证与附录 D 的式(11)–(13) 同号。
5. **p.43 的"所有体线算子由 trivial line 的拷贝与 $\sigma$ 的 descendants 生成"**：这是对 $D^b(\mathrm{Coh}\,\mathbb C[2])$ 的物理解释，未给出"所有"的证明；卡中只把它当作解释，不作为定理。
6. **p.19 的"representations of $\mathbb C^*$"**：与 p.18 的 $U(1)$ 表示在代数意义下等价（$\mathbb C^*$ 是 $U(1)$ 的复化），非错，但两种写法容易让人以为是不同的范畴。
7. **文本噪声**：p.29 等页有抽取噪声（如 "ψ + ˜ψ,,"、双逗号），p.013 有 "wriiten"、p.009 "cateory"、p.019 "condtions"、p.052 "vewipoint"、p.058 "an an exercise"、p.039 "topological term term" 等拼写/排版问题；不影响数学，未入 errata。
8. **§4.2 的"conormal bundle of a complex submanifold in $\mathbb C^*$"**：$\mathbb C^*$ 的一维复子流形只有点与自身，故只有纤维与零截面；这一步在卡中按原文写，未另证。

## 7. 术语与译名

- **twist** = 扭化；**GL twist** = GL 扭化；**twisting parameter** = 扭化参数。
- **canonical parameter** = 典范参数（$\Psi$），不译作"标准参数"，以与 kw06 卡一致。
- **surface operator** = 曲面算子；**line operator** = 线算子；**Wilson line** = Wilson 线；**'t Hooft operator** 不译。
- **Gukov–Witten surface operator** = Gukov–Witten 曲面算子；**disorder operator** = 无序算子（首次出现时保留英文）。
- **Rozansky–Witten model** = Rozansky–Witten 模型；**gauged Rozansky–Witten model** = 规范化 Rozansky–Witten 模型（"gauged" 统一译"规范化"，与库内 gauge theory 的译法一致）。
- **module category** = module 范畴（不译"模范畴"，避免与 ring 上的 module 混淆）；**monoidal category** = monoidal 范畴。
- **equivariant derived category of coherent sheaves** = 等变相干层导出范畴；**constructible derived category** = 可构造导出范畴。
- **conormal bundle** = 余法丛；**skyscraper sheaf** = 摩天楼层；**G-resolution property** = $G$-消解性质。
- **geometric Satake correspondence** = 几何 Satake 对应；**categorification** = 范畴化；**2-categorification** = 2-范畴化。
- **quantum geometric Langlands** = 量子几何 Langlands；**local/global** = 局部/整体。
- **撞名处理**：`ggl12/concept/canonical-parameter`（典范参数 Ψ）已覆盖同一概念，本包不重复建 Ψ 卡；`gl-twist-parameter` 只讲 $t$ 与特殊值，Ψ 公式保留作接口。`benzvi_glc:bzg/concept/quantum-glc` 已覆盖 quantum geometric Langlands 的一般概念，本包只在 $t=0$ 推导中引用该词，不另立卡。`term_index.py check` 最终 0 撞名。

## 8. 卡片清单

概念 9 张：`gl-twist-parameter`、`gukov-witten-surface-operator`、`surface-operator-two-category`、`module-category`、`rozansky-witten-boundary-conditions`、`gauged-rozansky-witten-reduction`、`line-operators-wilson-lines`、`equivariant-derived-brane-category`、`categorified-langlands-surface-operators`。

推导 4 张：`t-i-abelian-reduction`、`t-i-nonabelian-bulk-lines`、`t-1-abelian-em-duality`、`t-0-abelian-line-operators`。

选卡理由：前六张覆盖"扭化参数—GW 算子—2-范畴—module 范畴—RW—非阿贝尔约化"的主线；第七、八张是技术支柱（线算子、等变导出范畴）；第九张是 Langlands 结论。四张推导分别对应 $t=i$ abelian、$t=i$ nonabelian、$t=1$ abelian、$t=0$ abelian 四条论证链。附录 A–F 的枝节（2d/3d 规范理论的完整作用量、gauged RW 的矩映射计算）只进 notes，不单独建卡。
