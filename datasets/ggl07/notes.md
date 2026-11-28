# 第 07 篇 · Witten《Branes, Instantons, And Taub-NUT Spaces》笔记

- 题名：Branes, Instantons, And Taub-NUT Spaces；作者：Edward Witten；arXiv:0902.0948 [hep-th]（v1 2009-02-05，v2 2009-06-06）。
- 出版：JHEP 0906:067（2009）；arXiv 注释 "63 pp"；本 PDF 64 页（p001 标题页）。
- 阅读范围：PDF p001–p064（印刷页 1–63）。页码换算：PDF 页 = 印刷页 + 1（p003 页脚 2、p064 页脚 63 已核）；本笔记与卡片一律用 PDF 页。
- 分工：§2 是本文的新构造——用 D3 探针在 NS5 背景（T-对偶为 TN）中的模空间，把多中心 Taub-NUT 写成有限维超凯勒商，并给出 §2.5 的两步商计算；§3 精化 [8]（Cherkis）的「TN 上瞬子的 brane 构造」，确定 ADHM 数据与瞬子丛 Chern 类的关系（§3.3.5–3.3.6 是本文核心结果），并用链接数序列与 Young 图对偶把它连到 M-theory 的 $A_{k-1}\times A_{p-1}$ 奇点（§3.4）。附录 A 证明复结构下模空间与半径/单值性无关，附录 B 用 ADHM 丛的上同调证明原点单值性公式 (3.29)。

## 1. 骨架（节标题 → 一句话）

- §1 Introduction：ALE 与 ALF 超凯勒四维流形都能写成超凯勒商，ALE 一侧早有 D-brane 解释，本文补上 ALF/Taub-NUT 一侧，并把瞬子模空间的 ADHM 数据翻译成 Chern 类。
- §2.1 The Taub-NUT Metric：点状 NS5 的 T-对偶是 TN，其超凯勒矩映射的固定点个数等于无穷远处 $S^1$ 丛的第一陈类；只有一个固定点的四维超凯勒流形唯一，即 TN。
- §2.2 Explicit Form Of The Taub-NUT Metric：写出 Gibbons–Hawking 形式的度量 (2.1) 与 TN 的调和函数 (2.2)，并用对称性定出与 NS5 角位置对应的 ASD 二形式 $B=d\Lambda$ (2.3)。
- §2.3 The Brane Construction：把 E1 探针的模空间写成无限维超凯勒商 $W=\mathcal{W}///G$，先商 $G_\star$ 得平坦的 $\mathbb{R}^7\times S^1$，再商 $U(1)$ 得 TN。
- §2.4 The Multi-Centered Case：$k$ 个 NS5 时同一构造给出 $k$ 个 slab 与 $k$ 个双基础，探针的横向位置作为矩映射的常数平移进入商，最后商 $U(1)^k$ 得 $\mathrm{TN}_k$。
- §2.4.1 Topology Of The Multi-Centered Case：$\mathrm{TN}_k$ 的 $H_2$ 由 $k-1$ 个球面生成、交截矩阵是 $-A_{k-1}$ Cartan 矩阵，$H^2$ 用模整体平移的整数序列表示，紧支撑类与之配对。
- §2.5 Hyper-Kähler Quotients：回顾 $k=1$ 的已知构造——$\mathbb{R}^4$ 与 $\mathbb{R}^3\times S^1$ 的超凯勒商给出 TN，副产品是 $\vec\mu^{-1}(0)$ 上的圆丛联络 $\Lambda$ 与 ASD 的 $B=d\Lambda$。
- §2.5.1 The Multi-Centered Case：同一配方对 $k$ 个中心成立，用正交条件 (2.39) 与变量 $\chi=\sum\psi_\sigma-\theta$ 得到 $\mathrm{TN}_k$ 的度量 (2.40)。
- §2.5.2 Line Bundles：商空间纤维 $U(1)^k$ 自带 $k$ 个联络，给出 $k$ 个 ASD 线丛 $L_\sigma$ 及其联络 $\Lambda_\rho$ (2.44)–(2.45)，第一陈类用 $\delta_{\rho\sigma}$ 表示 (2.47)。
- §2.5.3 ALE Limit：$\lambda\to\infty$ 时 $\mathrm{TN}_k$ 退化为 $A_{k-1}$ 的 ALE 消解，$L_\rho$ 在无穷远的单值性趋于 $k$ 次单位根 $e^{-2\pi i/k}$。
- §2.5.4 Other Examples：Lee–Weinberg–Yee 度量与 Taubian–Calabi 度量也是同类商，分别对应 D3-D5 系统的真空模空间与 $y$ 方向重合的极限。
- §3.1 The Instanton Construction：$\mathrm{TN}_k$ 上的 $U(p)$ 瞬子由 NS5-D5-D3 构型给出，瞬子模空间即 $S^1$ 上 Nahm 方程的真空模空间，丛本身则由探针弦的基态空间读出。
- §3.2 Line Bundles：$s$ 处 D5 的 CP 线丛 $\mathcal{R}_s$ 是 ASD 的，其一般形式为 (3.5)，跨过 NS5 时按 (3.6) 跳跃；探针侧的 $\mathcal{U}_s$ 满足 $\mathcal{R}_s=\mathcal{U}_s^{-1}$ (3.10)。
- §3.2.1 More On Line Bundles：用「在 $y=s$ 与 $y=0$ 都平凡」的规范变换显式造出 $\mathcal{U}_s$，随 $s$ 拼接成 $W\times S^1$ 上的分段线丛。
- §3.3.1 Topological Invariants：有 B 场时 $V$ 与 $V\otimes S$ 可连续变形，故移动五膜不改拓扑；但 D5 跨过 NS5 会产生/湮灭 D3，不能只交换次序。
- §3.3.2 Linking Numbers：定义 NS5 的 $\ell$ 与 D5 的 $\tilde\ell$，在 $S^1$ 上只能定义相邻同类五膜的差 (3.11)–(3.13)，它们对搬动不变。
- §3.3.3 Reduction To A Canonical Form：把 NS5 按 $\Delta\ell\ge0$ 排序、把 D5 放进对应 slab，得到「有杂质的」四维 quiver 与低能的 3d $A_{k-1}$ 环形 quiver。
- §3.3.4 Brane Charges：完整 D3 对应点瞬子（$c_2=1,c_1=0$），分数 D3 才携带第一陈类；固定 $c_1$ 时取 $n_\sigma\ge0$ 给出最小瞬子数。
- §3.3.5 The D5-Brane Contribution：无 D3 时 $V=\oplus_i\mathcal{R}_{s_i}$，其 $c_1$ 的序列正好是「$y_\sigma$ 右侧 D5 数的负值」，即 D5 对 $\ell_\sigma$ 的贡献。
- §3.3.6 The D3-Brane Contribution：分数 D3 的 $c_1$ 由指标定理定出为 (3.22)，与它对链接数的贡献逐项相同，故 $c_1(V)$ 的序列等于链接数序列（本文核心）。
- §3.3.7 The E0-Brane Charge：E0 荷可分数、取值在 $H^4(\mathrm{TN}_k,\mathbb{Q})$，由 $\int\mathrm{ch}_4=\frac12\int c_1^2$ 算出 (3.23)–(3.25)。
- §3.4 The D5-Brane Linking Numbers：$\tilde\ell$ 由 $V$ 在无穷远的单值性解释（(3.26)–(3.27)），ALE 极限下 $U_\infty$ 与 $S^3/\mathbb{Z}_k$ 上的 $c_1\in\mathbb{Z}_k$ 一致。
- §3.4.1 Monodromy At The Origin：所有中心重合时 $\mathrm{TN}_k$ 出现 $A_{k-1}$ 奇点，原点单值性的特征值重数 $a_{\rho,0}=\Delta\ell_\rho$ (3.29)。
- §3.4.2 Duality Of Young Diagrams：$\ell$ 与 $\tilde\ell$ 两类序列各自决定一个共轭类，两者由 Young 图的转置（flip）对应；有 D3 时两图几乎独立，只共享盒子数。
- §3.4.3 M-Theory Interpretation：提升到 M-theory on $\mathbb{R}^3\times\mathrm{TN}_k\times\mathrm{TN}_p$，$\mathrm{ch}_4(V)$ 就是 M2 荷，$U_\infty$ 与 $\tilde U_\infty$ 分别由 D5、NS5 链接数给出，rigid 奇点对应无 D3 的构型。
- 附录 A：用单一复结构下的全纯数据证明瞬子模空间（复辛流形）与圆半径、无穷远单值性无关，并把它化成 $A_{k-1}$ quiver 的复矩映射零点 (A.13)。
- 附录 B：把 ADHM 数据看成 $\mathbb{C}^2$ 上的丛复形，用 $\mathbb{Z}_k$ 分次上同调的欧拉示性数 (B.7) 证明 (3.29)。

## 2. 主定理清单

1. p004–p005，§2.1：点状 NS5 的 T-对偶是 TN；$\vec\mu^{-1}(0)$ 的固定点个数等于无穷远处 $S^1$ 丛的第一陈类，故只有一个固定点的解唯一。
2. p005–p007，(2.1)–(2.3)：TN 度量为 $ds^2=U d\vec X^2+U^{-1}(d\theta+\vec\omega\cdot d\vec X)^2$，$U=1/|\vec X-\vec x|+1/\lambda^2$；与 NS5 角位置对应的 B 场是 $B=d\Lambda$，$\Lambda=\frac{r}{r+\lambda^2}(d\theta+\vec\omega\cdot d\vec X)$，在每个复结构下 ASD。
3. p007–p011，(2.4)–(2.14)：E1 探针的模空间 $W=\mathcal{W}///G$；$1\to G_\star\to G\to U(1)\to1$ 把商拆成两步，商 $G_\star$ 后得平坦的 $W_\star=\mathbb{R}^7\times S^1$ 与度量 (2.14)。
4. p019–p021，(2.31)–(2.36)：$\mathbb{R}^4$（$U=1/r$）与 $\mathbb{R}^3\times S^1$ 的超凯勒商经 $\vec X=-\vec r/\lambda$ 与 $d\theta+\frac{r}{r+\lambda^2}(d\chi+\vec\omega\cdot d\vec r)=0$ 给出 TN 度量 (2.36)，即 (2.1) 取 $U=1/r+1/\lambda^2$。
5. p011–p015，(2.15)–(2.25)：$k$ 个 NS5 时 $\mathrm{TN}_k$ 的调和函数为 (2.15)，探针的横向位置等价于矩映射常数平移 (2.21)，商 $G_\star$ 后 $W_\star=\prod_\sigma\mathbb{R}^4_\sigma\times(\mathbb{R}^3\times S^1)$、度量为 (2.25)，再商 $U(1)^k$ 得 $\mathrm{TN}_k$。
6. p015–p019，(2.27)–(2.30)：$H_2(\mathrm{TN}_k,\mathbb{Z})=\mathbb{Z}^{k-1}$，$D_\sigma=C_{\sigma-1,\sigma}$ 的交截矩阵 (2.29) 等于 $-A_{k-1}$ Cartan 矩阵（加 $D_0$ 后为仿射）；$H^2$ 由序列 $\{b_\sigma\}$ 模平移表示，紧支撑类用 $\sum f_\sigma=0$ 的 $\{f_\sigma\}$ 表示，配对为 (2.30)。
7. p021–p024，(2.44)–(2.49)：$\vec\mu^{-1}(0)\to\mathrm{TN}_k$ 的 $U(1)^k$ 纤维给出 $k$ 个 ASD 线丛 $L_\sigma$，联络 (2.44)–(2.45)，$\int_{C_\sigma}B_\rho/2\pi=\delta_{\rho\sigma}$，故 $c_1(L_\rho)\leftrightarrow b^{(\rho)}_\sigma=\delta_{\rho\sigma}$ (2.47)；一般 ASD 线丛为 $T=L_*^t\otimes(\otimes_\sigma L_\sigma^{n_\sigma})$ (2.49)。
8. p024，§2.5.3：$\lambda\to\infty$ 时 $\mathrm{TN}_k$ 给出 $A_{k-1}$ 的 ALE 消解；$L_\rho$ 的无穷远单值性为 $e^{-2\pi i/k}$（与 $\rho$ 无关），$L_*$ 平凡。
9. p029–p033，(3.5)–(3.10)：$s$ 处 D5 的 CP 线丛为 $\mathcal{R}_s=L_*^{s/2\pi R}\otimes(\otimes_{\sigma|s>y_\sigma}L_\sigma^{-1})$ (3.7)，跨 NS5 跳跃 (3.6)；探针侧 $\mathcal{R}_s=\mathcal{U}_s^{-1}$ (3.10)，$\mathcal{U}_s$ 在 $s=0$ 平凡、可拼成 $W\times S^1$ 上的 universal 线丛。
10. p035–p038，(3.11)–(3.13)：NS5 的 $\ell=\delta r-(\text{右侧 D5 数})$、D5 的 $\tilde\ell=\delta r+(\text{左侧 NS5 数})$ 在 $S^1$ 上只能定义差：$\ell'-\ell=\delta r'-\delta r+w$ (3.11)、$\tilde\ell'-\tilde\ell=\delta r'-\delta r+m$，且 $\sum_\sigma\Delta\ell_\sigma=p$ (3.12)、$\sum_\lambda\Delta\tilde\ell_\lambda=k$ (3.13)。
11. p038–p041，(3.14)：排序后 $\Delta\ell_\sigma=n_{\sigma+1}+n_{\sigma-1}-2n_\sigma+m_\sigma$；四维有杂质 quiver 的低能极限是 3d $A_{k-1}$ 环形 quiver（$k$ 个节点），$1/g_3^2=r_\sigma/g_4^2$。
12. p042–p046，(3.15)–(3.22)：无 D3 时 $V=\oplus_i\mathcal{R}_{s_i}$、$b_\sigma=-\#\{\text{D5}:y_\sigma<s_i\}$ (3.16)–(3.17)；有 D3 时由指标定理 (3.19) 得 $c_\sigma^{(\tau)}=\delta_{\sigma\tau}-\delta_{\sigma,\tau+1}$ (3.22)；两者相加即 $c_1(V)\leftrightarrow\{\ell_\sigma\}$（本文核心定理）。
13. p046–p047，(3.23)–(3.25)：$\int\mathrm{ch}_4=\frac12\int c_1^2$；对 $L_*^t\otimes(\otimes L_\sigma^{n_\sigma})$ 有 $\int c_1^2=kt^2+\sum n_\sigma^2$ (3.23)，$n_*\ne0$ 时为 (3.24)；对 $\mathcal{R}_s$（$t=s/2\pi R$）得 $\int\mathrm{ch}_4(\mathcal{R}_s)=\frac12(kt^2-2t\rho+\rho)$ (3.25)。
14. p047–p050，(3.26)–(3.29)：D5 位置给出无穷远单值性 $U_\infty=\mathrm{diag}(e^{is_\lambda/R})$ (3.26)，ALE 极限下为 $\mathrm{diag}(e^{2\pi i\tilde\ell_\lambda/k})$ (3.27)、$a_{\sigma,\infty}=m_\sigma$ (3.28)；原点单值性 $a_{\rho,0}=\Delta\ell_\rho$ (3.29)。
15. p050–p052：$\{\tilde\ell_\lambda\}$ 与 $\{\Delta\ell_\sigma\}$ 各自决定一个共轭类，二者由 Young 图转置对应；无 D3 时两图互为 flip，有 D3 时只共享盒子数。
16. p053–p055：M-theory on $\mathbb{R}^3\times\mathrm{TN}_k\times\mathrm{TN}_p$；$U_\infty\leftrightarrow\tilde\ell$、$\tilde U_\infty\leftrightarrow\ell$、M2 荷 $=\mathrm{ch}_4(V)$；rigid（无模）奇点对应无 D3 的构型，可用 $U_0$ 或 $\tilde U_0$ 分类。
17. p055–p060，附录 A：单一复结构下 Nahm 方程化为 $dX/dy+\sum_\lambda\delta(y-s_\lambda)B_\lambda C_\lambda=0$ (A.6)，积分后 $s_\lambda$、$R$ 消失 (A.7)；$k$ 个 NS5 时得 (A.13) $T_{\sigma+1}S_{\sigma+1}-S_\sigma T_\sigma+\sum_\lambda B_{\sigma\lambda}C_{\sigma\lambda}=0$，模 $\prod GL(n_\sigma)$，即 $A_{k-1}$ quiver 的复矩映射零点。
18. p061–p063，附录 B：$h^0_\sigma-h^1_\sigma+h^2_\sigma=2n_\sigma-n_{\sigma+1}-n_{\sigma-1}-m_\sigma$ (B.7)，光滑不可约给出 $h^1_\sigma=n_{\sigma+1}+n_{\sigma-1}-2n_\sigma+m_\sigma$ (B.8)，即 (3.29)。

## 3. 与已译文献接口

- 01（电磁对偶与几何朗兰兹，`datasets/kw06`，67 卡）：本文 §2 用的超凯勒商/矩映射框架与 kw06 的 `hyperkahler-quotient`、`moment-map` 卡逐条对应；本文的动机（[31] 的几何朗兰兹）就是 01 篇的主线，§3.4 的两个单值性 $U_\infty,\tilde U_\infty$ 是那里 't Hooft 算子/特征膜的 brane 侧前身。
- 02（规范理论、分歧与几何朗兰兹，SY02-06）：§3.3.3 的「有杂质的 quiver」是界面/分歧的规范理论实现——每个 NS5 界面放一个双基础超多重态，与 02 篇的分歧-界面语言同构；3d $A_{k-1}$ 环形 quiver 即其低能对应物。
- 06（镜像对称与 Hitchin，SY05-25）：§3.4 用 3d mirror symmetry（[30]，并见 [25,26]）把「$U(p)$ on $\mathrm{TN}_k$」换成「$U(k)$ on $\mathrm{TN}_p$」，与 06 篇的 Hitchin 镜像框架同源；本文只用到镜像的 brane 实现（交换 NS5 与 D5）。
- 11（路径积分，SY03-01）：§3.1 把瞬子模空间写成 $S^1$ 上规范场论的真空模空间（Nahm 描述），这是路径积分/局部化计算模空间的标准场景；本文只用其结论，不作路径积分推导。
- 16（几何内窥，SY01-07）：$A_{k-1}$ quiver 的 Higgs 分支（[29] 的 $n_\sigma\ge0$ 条件）与 ALE 上瞬子模空间是内窥/几何朗兰兹的几何基础；本文 §3.3.4 给出的「$n_\sigma\ge0$ 时有 Higgs 分支」正是 16 篇 Higgs 分支判据在此处的实例。
- 23（纽结不变量，SY05-01）：本文的 $\ell,\tilde\ell$ 与拓扑里的 linking number 同名，但定义是「左侧异类五膜数 + 右侧终止于它的 D3 数」；在 $S^1$ 上它与拓扑链接数差一个常数（脚注 15 指出 [31] 的取法与本文差总 D5 数），引用时不能与纽结的 linking number 直接等同。
- 28（Hitchin 量子化，`datasets/bdh`）：Nahm 方程 (2.5)/(A.3) 与 Hitchin 系统的 Nahm 描述同源（[16] 是综述）；附录 A 的复结构论证是 Nahm 方程的复几何版本，与 28 篇的量子化框架在「Nahm 数据决定模空间」这点上相接。
- 36（Langlands 与 CFT 讲义，SY03-21）：Hecke 特征层/算子的语境在 36 篇；本文提供的是其「TN 上瞬子的 Chern 类 = 链接数」这一 brane 侧数据，正是 [31] 用来构造特征膜的输入。
- ggl22（Gaiotto–Witten 0807.3720 = 本文 [31]）：直接上游。$\ell_i=n_i-n_{i-1}+\#\{a|\tilde\ell_a<i\}$ 与本文 (3.14) 两边作差完全一致；Young 图对偶也先在 [31] §3.3.2 出现。库内 `ggl22/cards/concepts/s-duality-brane-action.json` 已收。
- ggl08（Witten 0905.2720）：库内 `taub-nut-multi-center.json` 给出同一 TN 度量 (5.7) 与 $U=1/R^2+\frac12\sum 1/|x-x_j|$，并在 `provenance_note` 里注明 0902.0948 (2.2) 的系数写法是 $\theta$ 周期约定不同（本文 $4\pi$）；本包 (2.1)(2.2) 与它一致，不记勘误。
- ggl12（D3-NS5 边界条件）与 ggl09（Nahm 方程）：分别对应本文 (2.6)/(A.2) 的跳跃条件与 (2.5)/(A.3) 的 Nahm 方程，术语按库内约定（Nahm 不译、双基础 hypermultiplet=双基础超多重态）。

## 核对与勘误

### 外部来源

| 来源 | 定位 | 核了什么 |
|---|---|---|
| 库内 ggl08 卡（Witten 0905.2720 §5.4） | `out/` 同库 `ggl08/cards/concepts/taub-nut-multi-center.json`，对应原文 p.20–21 eq (5.7) | TN 度量形式与 (2.1)(2.2) 一致；$U$ 的系数差 1/2 是 $\theta$ 周期约定（本文 4π），非笔误 |
| 库内 ggl22 卡（Gaiotto–Witten 0807.3720 = [31]） | `ggl22/cards/concepts/s-duality-brane-action.json` | $\ell_i=n_i-n_{i-1}+\#\{a|\tilde\ell_a<i\}$ 与本文 (3.14) 作差一致；$\ell$ 属 NS5、$\tilde\ell$ 属 D5 |
| 库内 ggl22 卡 | `ggl22/cards/concepts/brane-construction-bc.json` | linking number 的定义（左侧异类五膜数 + 右侧净 D3 数）、搬动不变、同类五膜从左到右非降 ⇒ 支持 §3.3.3 的排序 |
| 库内 kw06 卡（KW06，hep-th/0612073） | `datasets/kw06/cards/concepts/hyperkahler-quotient.json` | 超凯勒商 $\mu^{-1}(0)/H$ 与 HKLR 定理的标准表述，支持 §2.5 的商框架 |
| Gibbons–Rychenkova, CMP 186 (1997) 585（本文 [4]） | https://arxiv.org/abs/hep-th/9608085 摘要 | 原文 "We use the HyperKähler quotient of flat space to obtain some monopole moduli space metrics in explicit form" ⇒ 本文 §2.5 的构造出自 [4]，TN 是 BPS 单极子模空间 |
| Cherkis, CMP 290 (2009) 719（本文 [8]） | https://arxiv.org/abs/0805.1245 摘要 | 原文 "We present ADHM-Nahm data for instantons on the Taub-NUT space ... present these spaces as finite hyperkahler quotients ... supersymmetric gauge theories with impurities" ⇒ 支持 §3 的 ADHM-Nahm 框架、§2.5 的「有限超凯勒商」说法与 §3.3.3 的「有杂质」quiver |

### 五项清单（按 XREF.md 动作清单逐条）

1. 主定理陈述与符号：§2 的主张「TN 可由 brane 探针模空间给出超凯勒商」与 [4] 的摘要（HK quotient of flat space → monopole moduli space）、[8] 的摘要（TN 上瞬子模空间是 finite hyperkähler quotients）一致；§3 的主张「$c_1(V)\leftrightarrow\{\ell_\sigma\}$」与 [31] 的 $\ell_i$ 公式一致。结论：主陈述无冲突；符号上 $\ell$（NS5）与 $\tilde\ell$（D5）与 [31] 一致，但本文 (2.24)–(2.25) 用 $p$ 表示五膜数（E1）。
2. 关键公式系数/符号/指数：(2.1)(2.2) 与 ggl08 (5.7) 形式一致、系数差为 $\theta$ 周期约定；(2.29) 的 $-2,1,0$ 与原文同页 "negative of the Cartan matrix" 自洽；(3.14) 与 [31] 的公式逐项一致；(3.22) 与 (3.16) 的指标范围自洽；(B.7)(B.8) 与 (3.29) 一致；(3.25) 在 $t=0,\rho=0$ 时给出 0，与「$s<y_1$ 时 $\mathrm{ch}_4=0$」自洽。结论：未发现系数冲突；唯一确证的排版问题是 E3（(3.7) 底数写 $L$ 而非 $L_*$）。
3. 命题编号与交叉引用：抽查 (2.19)→(2.20)、(3.5)→(3.7)、(3.16)→(3.21)、(3.14)→(3.29)、(3.19)→(3.20)→(3.22)、(B.3)→(B.7) 的方向，均指向正确条目；`audit_locators.py` 对全部 12 张卡的 anchor/locator 逐条核过式号-页码，无错位。结论：无编号错位。
4. 数值/维数一致性：$H^2(\mathrm{TN}_k)$ 的秩 $k-1$ 与 (2.29) 的 $(k-1)\times(k-1)$ 主体一致；$\sum_\sigma\Delta\ell_\sigma=p$ 与 $\sum_\lambda\Delta\tilde\ell_\lambda=k$ 对称；$\mathrm{ch}(V_\tau)$ 的 $h^0-h^1+h^2=-p$ 与 $\dim W=p$ 一致；Young 图分别装进 $p\times k$ 与 $k\times p$ 矩形，盒子数相同。结论：一致。
5. 记号与前后定义：$\ell,\tilde\ell$ 的定义在 §3.3.2 与 §3.4 一致；$L_\sigma$ 与 $L_*$ 在 §2.5.2 定义清楚，但 (3.7) 漏了下标（E3）；五膜数在 §2.4 中途从 $k$ 变 $p$（E1）。p018 末句的 They 指上句的 H²_cpct 与 H₂，二者都与 H² 对偶，语义正确（原拟的 E2 撤回）。结论：两处记号问题，均记 errata（low，存疑）。

### 勘误

本稿共记 3 条勘误（表内编号保留 E1/E3/E4，E2 号已撤回不占）：E1（p14 (2.24)–(2.25) 五膜数 $p$ 应为 $k$，low/open，公式按上下文 $k$ 写、provenance 标存疑）、E3（p31 (3.7) 底数 $L$ 应为 $L_*$，low/open，引用时按定义还原、provenance 标存疑）、E4（p45 "becuase"→"because"，low/fixed，不影响公式）。E2 原拟指 p18 末句 "both dual to $H^2$"，复核后确认 They 指 $H^2_{\rm cpct}$ 与 $H_2$（上句刚说二者同构），二者都与 $H^2$ 对偶，句子正确，已从 errata.tsv 删除并在 trace 弯路 1 记录。没有 high 级勘误：唯一与外部来源「冲突」的 (2.2) 系数已由 $\theta$ 周期约定解释（ggl08 卡明示），不构成笔误。

## 4. 不懂 / 待查

- §3.3.6 的指标定理 (3.19) 在非紧 $\mathrm{TN}_k$ 上的合法性：原文以「$V_\tau$ 有紧支撑」一句带过，我没有独立验证边界项确实消失。
- 脚注 20 的分数瞬子塌缩：$\mathbb{R}^4$ 上瞬子数减 1、$\mathbb{R}^4/\mathbb{Z}_k$ 上减 $1/k$，绕奇点的 Chern–Simons 不变量改变 $-1/k\bmod1$——只按原文接受，未做世界体计算。
- §3.4.3 的「rigid 奇点 $\leftrightarrow$ 无 D3 构型」等价性只按文字理解，未逐例（$k,p$ 小值）核对禁闭模空间。
- (2.35) 的配方与 (2.40) 的多中心代入：我只核了单中心 (2.36) 与 (2.1)(2.2) 的逐项一致，多中心的代数展开未独立做。
- §3.4.2 的「有 D3 时两图只共享盒子数」：原文一句「因单值性/det $V$ 在原点与无穷远 holonomy 相同」带过，我没写出这个不变量的显式表达。
- §3.2.1 的弦定向论证（脚注 13：D3-D5 基态里规范变换以 $g(s)^{-1}$ 作用）只按原文接受，未用开弦 CFT 核对符号。
- (3.23) 的一般系数 $kt^2$：我核了 $t=0$ 与 $\rho=0$ 的自洽性，但 $k$ 的来历（边界 $\partial\mathrm{TN}_k$ 是 $S^2$ 上的 $S^1$ 丛，$\int_{S^2}d\Lambda=2\pi k$）没独立复算。

## 5. 交付与自检

- cards/concepts：9 张；cards/derivations：3 张（见 `cards/` 目录）。terms.tsv：30 行；excerpts.md：3 段；errata.tsv：3 条（E1/E3/E4；原拟的 E2 复核后撤回，不占编号）。
- 检查命令与结果：`tools/lint_cards.py out/07_ggl07 --max-pages 64 --strict`、`tools/verify_pages.py out/07_ggl07 --strict`、`tools/term_index.py check out/07_ggl07/cards`、`audit_locators.py out/07_ggl07 7 64` 四项通过；命令与输出见 `workflow.md`。
- 外校用的 PDF 裁图与 zoom 图只放在 `out/07_ggl07/external/`，不入库。
