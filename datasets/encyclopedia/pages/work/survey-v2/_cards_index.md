# 资料卡索引（自动生成）

本文件由 `gen_cards_index.py` 从各卡集 JSON 的 `title`/`summary` 字段生成；LaTeX 已转换为 `$…$` 形式保存，供 `gen_appendix_d.py` 与人工核对使用。


## BZ26 资料卡（Ben-Zvi 2026 综述）（42 张）

### 轨道 A — 谱定理与 Fourier–Mellin（8 张）

- {{card:bzg/concept/algebraic-spectral-theorem}} — 代数谱定理：自同态与 $\operatorname{QCoh}(\mathbb C_t)$ — 有限维向量空间加上一个自同态，等价于 $\mathbb C[t]$-模，也就是 $\mathbb A^1_t$ 上的拟凝聚层。

- {{card:bzg/concept/betti-mellin}} — Betti Mellin：$\operatorname{Rep}(\mathbb Z)$ 与 $\operatorname{QCoh}(\mathbb C^\times)$ — Z-表示等价于 C^×_t 上凝聚层；C^×_z 上局部系统也等价于 QCoh(C^×_t)。

- {{card:bzg/concept/categorical-fourier}} — 范畴化 Fourier 与 Fourier–Mukai 核 — 把积分核换成核层，积分变换就变成 Fourier–Mukai 函子；这是几何 Langlands 中“对偶”的技术原型。

- {{card:bzg/concept/derham-mellin}} — de Rham Mellin：$D$-模与 $\operatorname{QCoh}(\mathbb C_s/\mathbb Z)$ — $\mathbb C^\times_z$ 上的 $D$-模等价于 $\mathbb C_s/\mathbb Z$ 上的拟凝聚层；微分算子 $z\partial_z$ 对应乘以 $s$。

- {{card:bzg/concept/fourier-transform}} — Fourier 变换：平移与微分的对角化 — Fourier 变换把平移变成乘法、把微分变成乘以 $t$，从而同时对角化这些算子。

- {{card:bzg/concept/gl1-betti-glc}} — $GL_1$ 的 Betti 几何 Langlands — GL_1 的 Betti GLC：Jac(C) 上的局部系统等价于 (C^×)^{2g} 上的凝聚层，由 Fourier–Mukai 实现。

- {{card:bzg/concept/gl1-derham-glc}} — $GL_1$ 的 de Rham 几何 Langlands — GL_1 的 de Rham GLC：Jac(C) 上的 D-模等价于 Loc^{dR}_{GL_1} 上的凝聚层。

- {{card:bzg/concept/spectral-theorem}} — 谱定理：自伴算子与直积分 — Hilbert 空间上的自伴算子可以西等价于“乘以 $t$”的算子，空间分解为 $\mathbb R$ 上的直积分。

### 轨道 B — Bun_G、Hecke 与几何 Satake（8 张）

- {{card:bzg/concept/adelic-uniformization}} — Adelic 双陪集与 $\operatorname{Bun}_G$ — 在函数域情形，$\operatorname{Bun}_G(C)\cong G(F)\backslash G(\mathbb A_F)/K$；这是 adelic 双陪集描述。

- {{card:bzg/concept/affine-grassmannian}} — 仿射 Grassmannian $\operatorname{Gr}_G=LG/LG_+$ — $\operatorname{Gr}_G=LG/LG_+$ 是环路群的商，参数化 $G$-丛在一点附近的修改；它是 ind-概形。

- {{card:bzg/concept/bun-g}} — $\operatorname{Bun}_G$：$G$-丛的模叠 — $\operatorname{Bun}_G(C)$ 是曲线 $C$ 上 $G$-丛的模叠；它不是拟紧的，按度数有无穷多个连通分支。

- {{card:bzg/concept/dual-group}} — Langlands 对偶群 $\check G$ 与根数据 — 对偶群 $\check G$ 由 $G$ 的根数据对偶得到：交换特征格与余权格，并交换根与余根。

- {{card:bzg/concept/geometric-satake}} — 几何 Satake 等价 — 几何 Satake 断言 $\operatorname{Sph}_G\simeq \operatorname{Rep}(\check G)$ 为对称 monoidal 等价，从而由几何数据重构对偶群。

- {{card:bzg/concept/hecke-operators}} — Hecke 函子：在一点修改丛 — Hecke 函子在一点 $x$ 修改 $G$-丛，并用 $\check G$ 的表示给出一族作用在 $\operatorname{Shv}(\operatorname{Bun}_G)$ 上的算子。

- {{card:bzg/concept/picard-jacobian}} — $\operatorname{Pic}(C)$、$\operatorname{Jac}(C)$ 与度数 — Pic(C) ≅ Z × Jac(C)；Jac(C) 是复维 g 的阿贝尔簇（作为实拓扑群是环面 (S^1)^{2g}）。作为叠 Bun_{G_m} 还带 G_m 自同构，Z×Jac 是粗化层面的写法。

- {{card:bzg/concept/spherical-hecke-category}} — 球 Hecke 范畴 $\operatorname{Sph}_G$ — $\operatorname{Sph}_G=\operatorname{Shv}(\operatorname{Gr}_G)^{LG_+}$ 是 $LG_+$-等变层范畴，带卷积 monoidal 结构。

### 轨道 C — 谱侧、Hitchin 与谱作用（8 张）

- {{card:bzg/concept/abelianization}} — 阿贝尔化与 Arinkin 渐近 — 阿贝尔化把 $D$-模送到 Higgs 侧的拟凝聚层，再送到 $\operatorname{Loc}_{\check G}$；它解释了 GLC 的奇异支撑。

- {{card:bzg/concept/dolbeault-glc}} — Dolbeault 几何 Langlands — Dolbeault GLC：Higgs_G 与 Higgs_Ǧ 上的凝聚层等价，即 Hitchin 系统的 SYZ 镜像。

- {{card:bzg/concept/higgs-bundles}} — Higgs 丛与 $T^*\operatorname{Bun}_G$ — Higgs 丛是 $(E,\varphi)$，其中 $\varphi\in H^0(C,\operatorname{ad}E\otimes K_C)$；它参数化 $T^*\operatorname{Bun}_G$。

- {{card:bzg/concept/hitchin-fibration}} — Hitchin 纤维化与谱曲线 — Hitchin 纤维化 $h:\operatorname{Higgs}_G\to \mathcal A_G$ 把 Higgs 丛映到特征多项式，一般纤维是谱曲线的 Picard。

- {{card:bzg/concept/indicoh-nilpotent-support}} — $\operatorname{IndCoh}_{\mathcal N}$ 与幂零奇异支撑 — $\operatorname{IndCoh}_{\mathcal N}(\operatorname{Loc}_{\check G})$ 是允许“广义函数”的层范畴，只保留幂零方向上的奇异支撑。

- {{card:bzg/concept/loc-g-betti}} — Betti 特征簇 $\operatorname{Loc}_{\check G}$ — $\operatorname{Loc}_{\check G}(C)$ 是 $\pi_1(C)$ 到 $\check G$ 的表示模去共轭，等价于 $2g$ 个矩阵满足乘积关系。

- {{card:bzg/concept/loc-g-derham}} — de Rham 局部系统与平坦联络 — de Rham 侧用 $\check G$-平坦联络代替 Betti 表示；解析上两者相同，代数上不同。

- {{card:bzg/concept/spectral-action}} — 谱作用定理 — QCoh(Loc_Ǧ) 作用在 Shv(Bun_G) 上，特征值由 Ǧ-局部系统给出。

### 轨道 D — 因子化、相对 Langlands 与证明架构（8 张）

- {{card:bzg/concept/beilinson-bernstein}} — Beilinson–Bernstein 局部化 — Beilinson–Bernstein 局部化把 Lie 代数表示变成旗簇/$\operatorname{Bun}_G$ 上的 $D$-模，是 Kac–Moody 构造的执行机制。

- {{card:bzg/concept/eisenstein-series}} — Eisenstein 级数与抛物诱导 — Eisenstein 级数从 Levi 子群的抛物诱导构造，提供 GLC 的归纳步骤，把一般情形归约到尖点情形。

- {{card:bzg/concept/factorization}} — 因子化与 $E_n$ 结构 — Hecke 范畴在曲线上的不同点之间满足因子化/交换性，用 $E_n$-operad 与因子化同调组织。

- {{card:bzg/concept/feigin-frenkel}} — Feigin–Frenkel 定理 — 临界水平 Kac–Moody 代数的中心同构于 opers 上的函数，从而把表示论参数与 Langlands 参数连接起来。

- {{card:bzg/concept/kac-moody-opers}} — Kac–Moody 局部化与 opers — 用临界水平 Kac–Moody 表示与 Beilinson–Bernstein 局部化构造尖点层；其对偶参数是 opers。

- {{card:bzg/concept/relative-langlands}} — 相对 Langlands 与 periods — 相对 Langlands 研究自守形式上的“测量”（periods），并把它们与谱侧的对应测量匹配；L-函数只是其中一例。

- {{card:bzg/concept/theta-series}} — $\Theta$-级数与局部-整体兼容 — $\Theta$-级数把局部数据在整体对称群上平均，是 periods 满足局部-整体兼容/因子化的具体机制。

- {{card:bzg/concept/whittaker-period}} — Whittaker period 与白光 — Whittaker period 是 GLC 中的“白光”：它把单位元处的 δ-函数送到谱侧的常数函数，用来归一化并证明单射性。

### 轨道 E — 分歧、局部、函数域与物理（6 张）

- {{card:bzg/concept/function-field-langlands}} — 函数域 Langlands 与 Weil 罗塞塔 — 函数域 Langlands 通过 Frobenius 迹把几何 Langlands 的范畴分解退化为经典自守形式分解。

- {{card:bzg/concept/local-langlands}} — 局部 Langlands 与 Fargues–Scholze — 局部 Langlands 把 $G(F)$ 的表示范畴与 Langlands 参数联系起来；Fargues–Scholze 把它实现为 Fargues–Fontaine 曲线上的几何 Langlands。

- {{card:bzg/concept/low-genus}} — 低亏格与可积系统 — 在亏格 0/1 时 GLC 的两侧变成显式经典对象，并与 Gaudin、Calogero–Moser 等量子可积系统相连。

- {{card:bzg/concept/physics-s-duality}} — S-对偶、Kapustin–Witten 与 3-流形 — Kapustin–Witten 说明 GLC 来自 4d $\mathcal N=4$ 超 Yang–Mills 的 S-对偶，经扭曲与降维得到 2d TQFT 的边界条件范畴。

- {{card:bzg/concept/quantum-glc}} — 量子几何 Langlands — 量子 GLC 是 GLC 的形变：用扭曲 $D$-模/量子群替换通常层范畴，关于 $G$ 与 $\check G$ 对称。

- {{card:bzg/concept/ramified-glc}} — 分歧几何 Langlands — 分歧 GLC 允许局部系统在标记点有极点/分歧；Bezrukavnikov 的 tame 几何 Satake 给出部分框架，但一般情形仍 open。

### 轨道 O — 总览与背景（4 张）

- {{card:bzg/concept/categorical-harmonic-analysis}} — 范畴调和分析：从函数到层 — 把 Hilbert 空间换成导出范畴、算子换成函子、函数换成层，得到几何 Langlands 所需的“范畴调和分析”。

- {{card:bzg/concept/glc-overview}} — 几何 Langlands 对应：非阿贝尔的范畴 Fourier 变换 — 曲线 $C$ 上 $G$-丛的自守层范畴与对偶群 $\check G$ 的谱侧范畴之间的等价，是 Fourier 变换的非阿贝尔、范畴化版本。

- {{card:bzg/concept/glc-statement}} — 无分歧几何 Langlands 主定理（精确形式） — 无分歧情形下，Bun_G 上的层范畴等价于 Loc_Ǧ 上的 IndCoh_N，并保持 QCoh 作用。

- {{card:bzg/concept/proof-map}} — 五篇论文的证明架构 — 无分歧 GLC 的证明由五篇论文组成：构造 Langlands 函子、Kac–Moody 构造尖点层、Eisenstein 归纳、ambidexterity、重数一。


## 陈麟《几何 Langlands 理论导论》资料卡（154 张）

### 轨道 A — Hecke 特征层与几何类域论（4 张）

- {{card:glc/concept/deligne-gl1-existence}} — Deligne 定理：$\operatorname{GL}_1$ 的 Hecke 特征层 — 对 $X$ 上每个秩一局部系统 $\sigma$，$\operatorname{Pic}_{X/k}$ 上存在本质唯一以 $\sigma$ 为特征值的 Hecke 特征层 $\operatorname{Aut}_\sigma$。

- {{card:glc/concept/geometric-class-field-theory}} — 非分歧类域论（特征标形式） — $\ell\ne\operatorname{char}(K)$，$K^\times\backslash\mathbb{A}_K^\times$、$\operatorname{Gal}_{\overline K/K}$ 非分歧特征标几乎双射。

- {{card:glc/concept/gl1-trace-character}} — Hecke 特征层的迹函数是特征标 — 若特征值为 $\sigma$ 的 Hecke 特征层 $\mathcal{F}$ 在单位点常值，则 $f_{\mathcal{F}}(\mathcal{O}_X(v))=f_\sigma(v)$。

- {{card:glc/concept/hecke-eigensheaf-gl1}} — $\operatorname{GL}_1$ 的 Hecke 特征层 — 若 $\mathcal{F}$ 配同构 $\operatorname{add}^*\mathcal{F}\simeq\sigma\boxtimes\mathcal{F}$ 且修改交换，称以 $\sigma$ 为特征值的 Hecke 特征层。

### 轨道 B — Whittaker 与 Laumon（9 张）

- {{card:glc/concept/adelic-uniformization}} — $k$-点上的阿代尔一致化 — 在 $G$ 挠子都平凡时，$\operatorname{Bun}_G$ 的 $k$-点同构类等同于双商 $G(\mathcal{O}_X)\backslash G(\mathbb{A}_X)/G(K)$。

- {{card:glc/concept/affine-grassmannian}} — 仿射 Grassmann 簇的 ind-概形结构 — Beilinson–Drinfeld 仿射 Grassmann 簇 $\operatorname{Gr}_{G,X}$ 是 ind-局部有限型的 ind-概形；若 $G$ 约化，则它在 $X$ 上 ind-射影。

- {{card:glc/concept/bun-g-artin-stack}} — $\operatorname{Bun}_{G,X/S}$ 是 Artin 叠 — 设 $G/k$ 光滑仿射代数群、$p:X\to S$ 射影平坦有限表现，则 $\operatorname{Bun}_{G,X/S}=\operatorname{Maps}_S(X,B_{\mathrm{et}}G)$ 是 Artin 叠。

- {{card:glc/concept/global-hecke-stack}} — 整体 Hecke 叠 — $\operatorname{Hecke}_{G,X}$ 的 $S$-点是四元组 $(x,P,P',\beta)$：$x:S\to X$ 是修改点，$\beta$ 是 $P$ 与 $P'$ 在去掉 $x$ 的图像后的同构。

- {{card:glc/concept/hecke-eigensheaf-general}} — Hecke 特征层（一般 $G$） — 若 $\mathcal{F}\in D(\operatorname{Bun}_G)$ 对每个 $V$ 有同构 $H_V(\mathcal{F})\simeq V_E\boxtimes\mathcal{F}$，则称它以 $E$ 为特征值。

- {{card:glc/concept/minuscule-hecke-reduction}} — 归约到第一 Hecke 算子 — 若 $\mathcal{F}$ 满足第一 Hecke 同构与 $S_i$ 等变相容性，则 $H_n^i(\mathcal{F})\simeq\bigwedge^iE\boxtimes\mathcal{F}$（$0\le i\le n$）。

- {{card:glc/concept/prestack}} — 预叠 — $k$ 上的预叠是一个伪函子 $y:\operatorname{Aff}_k^{\mathrm{op}}\to\operatorname{Grpd}$：每个仿射 $k$-概形给出一个群胚，每个映射给出拉回函子，并满足通常的相容性条件。

- {{card:glc/concept/springer-sheaf}} — 长度 $i$ 修改的 Springer 层 — $\operatorname{Spr}_i=\varphi_!\operatorname{IC}_{\widetilde{\operatorname{Mod}}_n^{-i}}$ 是反常层、互异点轨迹的中间延拓，其直和项为微小核。

- {{card:glc/concept/tau-stack}} — $\tau$-叠 — 设 $\tau$ 为 $\operatorname{Aff}_k$ 上 Grothendieck 拓扑；预叠对 $\tau$-覆盖满足下降，即 $y(S)\to\lim y(S^\bullet)$ 是群胚的等价，则称它为 $\tau$-叠。

### 轨道 C — Fourier 变换与洁净性（20 张）

- {{card:glc/concept/b-lambda-ic}} — 局部 IC 层 $B_{\lambda,x}$（定义 4.8.1）与仿射 Grassmann 簇的比较 — $B_{\lambda,x}:=\operatorname{IC}_{\overline{\operatorname{Tor}_x^\lambda}}$ 与 Schubert 层 $A_\lambda$ 差光滑拉回与移位 $[dn]$。

- {{card:glc/concept/classical-hecke-eigenfunction}} — 经典 Hecke 特征函数 — 有限域上 GL_n 的球面自守函数在未归一化局部 Hecke 算子下按 ∧^d σ(Fr_x) 数乘本征，等价于按归一化 Satake 参数 γ_x 本征。

- {{card:glc/concept/coherent-compactification}} — 凝聚层紧化与 Fourier–Deligne 函子 — 把 Q_1-一般位置约化写成非零有理向量，得到 Bun'_n 与紧化叠 Coh'_m；Serre 对偶把下一次 Fourier 变换放到对偶空间上，逐次降秩到秩一即得 Whittaker 层。

- {{card:glc/concept/degenerate-whittaker-characters}} — 退化 Whittaker 特征标与抛物子群 — N(𝔸) 上在 N(K) 上平凡、经简单根商分解的特征标由 N(K)^⊥ ≃ K^{⊕(n-1)} 参数化，其 T(K)-轨道与含 B 的抛物子群一一对应，共 2^{n-1} 个。

- {{card:glc/concept/generic-reduction-whittaker}} — 一般位置约化与整体 Whittaker 层 — 用 B/N-一般位置约化的预叠与带色除子 Div_Λ 记录有理约化的缺陷除子，从而在 Bun_N 上以 Artin–Schreier 层定义整体 Whittaker 层。

- {{card:glc/concept/global-whittaker-function}} — 整体 Whittaker 函数 — 局部 W_{γ_x,x} 的限制乘积 W_σ：整体特征标 Ψ 在 Ṅ(F) 上平凡，W_σ 由 W(1)=1 与三条整体条件唯一刻画。

- {{card:glc/concept/irreducibility-laumon-sheaf}} — $\mathcal{L}_E^d$ 的几何不可约性（引理 4.6.2） — 若局部系统 $E$ 几何不可约，则 $\mathcal{L}_E^d$ 反常且几何不可约；证明用 Schur 引理与花环积 $\pi_1(X_{\bar k})^d\rtimes S_d$ 的自同态代数。

- {{card:glc/concept/iterated-fourier-transform}} — 沿 mirabolic 子群的迭代 Fourier 变换 — V(K)^⊥ 上 L_1(K) 只有两条轨道（开轨道与 {0}），Fourier 变换据此分解 C^∞(Q_1(K)\G(𝔸))，逐次降秩后只剩一般位置 Whittaker 系数。

- {{card:glc/concept/laumon-extension-theorem}} — Laumon 延拓定理（定理 4.6.1） — $\operatorname{Spr}_E^d$ 是反常层，等于从正则半单轨迹出发的中间延拓；循环正则轨迹 $\operatorname{Tor}^{(d)}$ 也确定同一对象。

- {{card:glc/concept/laumon-sheaf}} — Laumon 层 $\mathcal{L}_E$ 与 $\mathcal{L}_E^d$ — $\mathcal{L}_E^d:=\operatorname{Hom}_{S_d}(\mathrm{triv},\operatorname{Spr}_E^d)$ 是 $\operatorname{Tor}^d$ 上秩 $n^d$ 反常层。

- {{card:glc/concept/local-factorization}} — 局部化与不交支撑的因子化（引理 4.7.1） — 不交支撑处直和 $\operatorname{Tor}_x^a\times\operatorname{Tor}_y^b\simeq\operatorname{Tor}_{ax+by}^{a+b}$；单点支撑处即局部反常对象。

- {{card:glc/concept/local-laumon-formula}} — Laumon 层的局部公式（命题 4.9.1） — $\mathcal{L}_{E,x}^d[-d]$ 按幂零轨道 IC 层 $B_{\lambda,x}$ 分解，系数为 $E_x$ 的最高权表示加 Tate 扭转。

- {{card:glc/concept/local-whittaker-eigenfunction}} — 局部 Whittaker 特征函数（Casselman–Shalika） — 在 Ġ(K_x)/Ġ(O_x) 上存在唯一归一化 Whittaker 函数 W_{γ,x}，由 W(1)=1、右 O_x 不变、Ṅ 等变与 Hecke 本征性刻画，其值由 Casselman–Shalika 公式给出。

- {{card:glc/concept/mirabolic-whittaker-expansion}} — mirabolic Whittaker 展开（Piatetski-Shapiro–Shalika） — 沿 Ṅ(F)\Q̇_1(F) 求和把整体 Whittaker 函数送到 mirabolic 商上的尖点函数；对 W_σ 该函数实际 Ġ(F) 不变，即尖点 Hecke 特征函数 f_σ。

- {{card:glc/concept/springer-laumon-sheaf}} — Springer–Laumon 层 $\operatorname{Spr}_E^d$ — $\operatorname{Spr}_E^d:=\pi_!o_d^*(E^{\boxtimes d})[d]$ 是 $\operatorname{Tor}^d$ 上的复形，其 $S_d$ 作用是 Springer 单值作用。

- {{card:glc/concept/springer-resolution}} — $\operatorname{Tor}^d$ 的 Springer 解消与 Grothendieck–Springer 图 — 长度 $d$ 挠层的旗构成叠 $\widetilde{\operatorname{Tor}}^d$，$\pi$ 忘旗给出到 $\operatorname{Tor}^d$ 的解消；无重数支撑上它是标量胚叠，刚性化后为有序 $S_d$ 覆盖。

- {{card:glc/concept/torsion-sheaf-stack}} — 挠层叠 Tor 与按长度的分解 — 挠层叠 $\operatorname{Tor}$ 按长度分解为 $\operatorname{Tor}^d$；每个 $\operatorname{Tor}^d$ 是代数叠，以 Quot 概形开部分作图册。

- {{card:glc/concept/torsion-stratification}} — 挠层叠的按分拆分层（整体与局部） — $\operatorname{Tor}^d$ 按分拆分成局部闭子叠，循环层 $\operatorname{Tor}^{(d)}$ 是开的；局部地 $\operatorname{Tor}_x^\lambda$ 对应阶梯挠层。

- {{card:glc/concept/whittaker-category}} — Whittaker 范畴 — Wh(Ġr_{G,x}) ≃ Rep(Ĝ)；取手征积分后预期整体化为 Rep(Ĝ) 的手征积分，Whittaker 模型因而是 Hecke 特征层与 LocSys_Ĝ 上层的桥。

- {{card:glc/concept/whittaker-character}} — Whittaker 特征标（ρ 移位） — 由简单根坐标、留数与加性特征标 ψ 复合得到 Ṅ(K_x) 上的非退化特征标 Ψ_x；上点表示 ρ 移位。

### 轨道 D — 因子化与 Aut_E（19 张）

- {{card:glc/concept/averaging-functor}} — 平均函子 Av_E^d — 沿 Hecke 叠 Mod_k^d 先拉回、再乘 π^*L_E^d、再紧支撑推前定义的函子，带 [dk](dk/2) 归一化。

- {{card:glc/concept/base-case-torsion-free}} — 基础情形：无挠层的洁净性 — ℓ=0（无挠）时补集是零截面，收缩原理把洁净性化为 q_!j_{k,!}F_k=0，再由消失定理得零。

- {{card:glc/concept/base-whittaker-sheaf}} — 基础 Whittaker 层 W_k — 把 exp_ψ 从 Bun_{N_k} 直像到 Bun_k 得到的层；基础情形中 q_!j_{k,!}F_k 是 Av_E^d(W_k) 限制到 C_k^{tor=0} 上的层。

- {{card:glc/concept/cleanness-expected}} — 洁净性（第 5 章的预期陈述） — 第 5 章提出的预期：j_{k,!}F_k 在 Bun_k∩C_k 上洁净；若 F_k 单反常则延拓仍单，加条件后应扩到整个 C_k。

- {{card:glc/concept/cleanness-theorem}} — 洁净性定理 — 在 C_k 的三条条件下，F_k 跨非单射轨迹的延拓洁净：j_{k,!}F_k≃j_{k,*}F_k。

- {{card:glc/concept/drinfeld-clean-extension-gl2}} — Drinfeld 的 GL_2 洁净延拓定理 — Drinfeld 定理：E 几何不可约、秩 2 时，d>4(g−1) 保证 j_!q^*L_E^d 在线丛部分 Bun_1^d 上洁净。

- {{card:glc/concept/fiber-calculation-surjective}} — 满射情形的纤维计算 — 满射情形：纤维是普通修改叠，所需 !-推前为 Av_E^d 的茎，度数估计给出 d>nk(2g−2)，故为零。

- {{card:glc/concept/fourier-deligne-transform}} — 向量丛的 Fourier–Deligne 变换 — 对秩 r 向量丛 V→S，把 V 上的构造层与对偶丛 V∨ 上的层互换的函子；取 [r](r/2) 归一化后对反常 t-结构 t-正合。

- {{card:glc/concept/fourier-tower}} — Fourier 塔：F_k 的递归 — 逐层先作 j_{k,!} 延拓再作相对 Fourier 变换得到 F_k；F_n 在 Bun'_n∩C'_n 上等于 Aut'_E。

- {{card:glc/concept/gl2-fourier-description}} — GL_2 情形：Aut'_E 的 Fourier 描述 — G=GL_2 时把 Aut'_E 写成 j_!q^*L_E 的 Fourier 变换，从而在向量丛描述成立的开部分得到不可约反常层。

- {{card:glc/concept/induction-step-base-change}} — 归纳步与基变换 — 挠长 ℓ>0 时用基变换把分裂表现加入，得 Ỹ→Y_ℓ 与固定点轨迹 Z̃，收缩原理把归纳步化为 f̃_!j̃_!(F_k|_Ũ)=0。

- {{card:glc/concept/naive-fourier-iteration}} — GL_n 的朴素 Fourier 迭代 — 对一般 n 逐层作 Fourier 变换的朴素递归 F_k；只把中间叠限制到 Bun_k 会漏掉挠余核缺陷层。

- {{card:glc/concept/non-surjective-reduction}} — 非满射情形到满射情形的归约 — 非满射情形经仿射纤维化与因子化恒等式 (s,q)_!m^*L_E≃L_E⊠L_E 归约到满射情形。

- {{card:glc/concept/normalized-degree}} — 归一化次数 — C_k 第二个条件所用的次数：减去 O_X⊕Ω_X⊕…⊕Ω_X^{k−1} 的次数，并要求大于 nk(2g−2)。

- {{card:glc/concept/opens-c-k-conditions}} — 开子叠 C_k 与三个条件 — C_k 需满足的三条：Ext^1 消失（保证向量丛性）、归一化次数下界、商 M_k/Ω_X^{k−1} 仍属 C_{k−1}。

- {{card:glc/concept/preliminary-automorphic-sheaf}} — 初步自守层 Aut'_E — GL_n 情形下，用紧化 Hecke–Whittaker 叠 Q_n 上的紧支撑推前，在 Bun'_n 上定义的层 Aut'_E（分次数 d）。

- {{card:glc/concept/torsion-length-filtration}} — 按挠长过滤 — 按挠层长度 ℓ 分层 Coh_k^{tor,≤ℓ}，把洁净性定理归约为对 ℓ 的归纳。

- {{card:glc/concept/truncated-hecke-relation}} — 截断的最高次 Hecke 关系 — Aut_E 应满足的 Hecke 特征性质中最高次的一条：沿 M↦M(−x) 拉回，次数平移 n 并扭转 det(E_x)。

- {{card:glc/concept/vanishing-theorem}} — Gaitsgory 消失定理 — E 几何不可约、秩 n、k<n 且 d>nk(2g−2) 时 Av_E^d=0；更一般地界为 d>(2g−2)k·rank(E)。

### 轨道 E — 消失猜想、范畴猜想与 Shv_Nilp（18 张）

- {{card:glc/concept/affine-bundle-base-change}} — 归约到像：仿射丛基变换 — $a:M_k\to J$ 经像分解，$H\to\operatorname{Tor}^{\mathrm{ses}}\times_{\operatorname{Tor}\times\operatorname{Tor}}H'$ 为仿射丛可基变换。

- {{card:glc/concept/aut-e-cuspidal}} — $\operatorname{Aut}_E$ 的尖点性 — $\operatorname{Aut}_E$ 的真抛物常数项都消失：每个常数项函子经 $k<n$ 的 $\operatorname{Bun}_k$ 上平均操作分解，而几何不可约秩 $n$ 局部系统 $E$ 的平均定理使该贡献为零。

- {{card:glc/concept/aut-e-whittaker-laumon}} — $\operatorname{Aut}_E$ 的构造目标与下降陈述 — 第 5–7 章在 $C'_n$ 上造出不可约反常层 $\operatorname{Aut}'_E$；第 8 章沿 $p_C$ 把它下降到 $\operatorname{Bun}_n$ 并延拓为 $\operatorname{Aut}_E$。

- {{card:glc/concept/deligne-trace-constancy}} — Deligne 真推前不变性与迹恒定性 — 用 Deligne 真推前不变性把『$\chi(\operatorname{Aut}'_E)$ 沿纤维恒定』归约到与任一秩 $n$ 局部系统 étale 局部同构的自守函数：迹函数同，故恒定。

- {{card:glc/concept/descent-projective-bundle}} — 沿射影丛纤维下降局部系统 — 把 $\operatorname{Aut}'_E$ 认成局部系统后，因纤维 $\mathbb P^m$ 且 $\pi_1(\mathbb P^m_{\bar k})=1$，它沿 $p_V$ 唯一下降；关键是证 IC 延拓是局部系统。

- {{card:glc/concept/euler-characteristic-trace-test}} — 茎的 Euler 示性数判据 — 对构造出的不可约 IC 延拓，茎的 Euler 示性数 $\chi_{\mathcal K}$ 恒定且非零就足以排除边界贡献，迫使其为移位的局部系统；于是下降所需的两个条件化为两条 $\chi$ 的计算。

- {{card:glc/concept/extension-stack-vanishing}} — 扩张叠 $H$ 与紧支撑消失引理 — 参数化『$M_k$ 嵌入 $M$、商为固定挠层 $J$』的扩张叠，其上的紧支撑消失 $\mathrm{R}\Gamma_c(H,q_H^*\mathcal L_E)=0$ 是洁净性证明缺的最后一步。

- {{card:glc/concept/good-open-substack}} — 好开子叠 $C_k$ 的技术性加强 — 为使扩张逐纤维计算可行，给好开子叠 $C_k$ 加开条件 $\operatorname{Hom}(M,L^{\mathrm{est}})=0$，从而『$\mathring M\oplus J\in C_k$』推出『$M\in C_k$』。

- {{card:glc/concept/grothendieck-springer-parabolic-restriction}} — Grothendieck–Springer 层的抛物限制 — 命题 7.4.1 证明所引的标准几何输入：$\operatorname{Spr}_{\mathfrak g}$ 沿抛物对应 $!$ 推前再拉回，得到从『两块特征多项式正则且互不相交』轨迹出发的 IC 延拓。

- {{card:glc/concept/hecke-laumon-eigensheaf}} — Hecke–Laumon 特征层 — 若 $\mathcal K$ 配有同构 $\mathrm{HL}_k^d(\mathcal K)\xrightarrow\sim\mathcal L_E^d\boxtimes\mathcal K$，则称它以 $E$ 为特征值。

- {{card:glc/concept/hecke-laumon-stack}} — Hecke–Laumon 叠与函子 $\mathrm{HL}_k^d$ — $\mathrm{HL}_k^d$ 是『秩 $k$ 凝聚层的子层-商对，商为长度 $d$ 挠层』的叠；函子沿记 $M$ 的映射拉回、再沿记 $(\mathcal T,M')$ 的紧支撑推前，附移位 $[dk]$ 与扭转 $(dk/2)$。

- {{card:glc/concept/hecke-laumon-to-hecke}} — 命题 8.5.1：由 Hecke–Laumon 到通常 Hecke — 若 $\mathcal S$ 及对偶 $\mathbb D\mathcal S$ 分别以 $E$、$E^*$ 为 Hecke–Laumon 特征值，则 $\mathcal S$ 满足通常 Hecke 特征性质。

- {{card:glc/concept/laumon-factorization}} — Laumon 因子化（命题 7.4.1） — 把 Laumon 层沿挠层短正合列叠的 $!$ 推前拆成两个外积因子：$(s,q)_!m^*\mathcal L_E\simeq\mathcal L_E\boxtimes\mathcal L_E$，是洁净性证明最后一步的关键输入。

- {{card:glc/concept/perverse-quotient-lemma}} — 引理 8.5.2：向量丛经 $\mathbb G_m$-商的推前仍反常 — $\mathbb G_m$-等变反常层 $\mathcal K$，若 $\pi_!\mathcal K$、$\pi_*\mathcal K$ 反常，则下降后沿 $\bar\pi$ 的 $!$ 推前仍反常。

- {{card:glc/concept/surjective-case-av}} — 满射情形：化为 $\operatorname{Av}_E^d$ 的茎 — $H$ 化为修改叠时，$\mathrm{R}\Gamma_c(H,q_H^*\mathcal L_E)$ 等于 $\operatorname{Av}_E^d$ 在 $\mathring M$ 处的茎，由次数估计与消失定理得零。

- {{card:glc/concept/top-hecke-relation}} — 延拓到 $\operatorname{Bun}_n$ 与最高次 Hecke 关系 — $\operatorname{Aut}_E$ 中间延拓到各次数分支，用最高次关系（$M\mapsto M(-x)$ 降 $n$ 次）拼得 $\operatorname{Aut}_E\in D(\operatorname{Bun}_n)$。

- {{card:glc/concept/torsion-ses-stack}} — 挠层短正合列叠 $\operatorname{Tor}^{\mathrm{ses}}$ — 以挠层短正合列为对象的叠，带中间项、子对象、商三个映射；Laumon 因子化就是沿它比较 $\mathcal L_E$ 与外积。

- {{card:glc/concept/torsion-stack-local-model}} — $\operatorname{Tor}^d$ 的局部模型与抛物对应 — 在 $X=\mathbb A^1$ 上长度 $d$ 挠层即 $d$ 维向量空间带自同态，故 $\operatorname{Tor}^d\simeq\mathfrak{gl}_d/\operatorname{GL}_d$；分支化为抛物对应。

### 轨道 F — 谱分解与 LocSys^restr（30 张）

- {{card:glc/concept/all-sheaves-on-stack}} — 代数叠上的所有层 — 用光滑下降把「所有层」从仿射概形延拓到代数叠：取拉回过渡的极限，等价地取左伴随过渡的余极限。

- {{card:glc/concept/averaging-kernel}} — 平均核与 Cauchy 分解 — 把平均函子实现为 Ran 表示范畴中 $\operatorname{Sym}^d(\mathrm{St}_m\otimes E)$ 在 $X^{(d)}$ 上的部分，并用 Cauchy 分解读出其 Satake 含义。

- {{card:glc/concept/averaging-vanishing-theorem}} — 平均消失定理 — $E$ 不可约且秩 $r>m$ 时，修改次数一旦超过 $rm(2g-2)$，平均函子整体为零。

- {{card:glc/concept/betti-categorical-conjecture}} — Betti 与 \ell-进情形的范畴猜想 — 其他层论中自守范畴也须受奇异支撑限制：$\operatorname{Shv}_{\mathrm{Nilp}}\simeq\operatorname{IndCoh}_{\mathrm{Nilp}}$。

- {{card:glc/concept/betti-characteristic-variety}} — 解层的奇异支撑与特征簇 — 正则完整 $D$ 模的解层，其微局部奇异支撑恰是原模的特征簇；这把 Betti 层与 de Rham 侧的特征簇对应起来。

- {{card:glc/concept/betti-local-systems}} — Betti 局部系统与 de Rham 局部系统 — 谱参数在 de Rham 侧是带联络的挠子，在 Betti 侧是 $\operatorname{Map}(X^{\mathrm{top}},B\check G)$；后者只依赖 $X(\mathbb C)$ 的拓扑。

- {{card:glc/concept/betti-nilpotent-conjecture}} — 具有幂零支撑的 Betti 范畴猜想 — Betti 几何 Langlands 的幂零支撑版本：自守范畴取奇异支撑落于全局幂零锥的层，谱侧取幂零支撑的归纳凝聚层。

- {{card:glc/concept/categorical-langlands-conjecture}} — 范畴形式的几何 Langlands 猜想 — de Rham 情形下 $\operatorname{DMod}(\operatorname{Bun}_G)$ 与谱侧幂零奇异支撑的 ind-凝聚层范畴之间的等价（char 0 已证）。

- {{card:glc/concept/derham-betti-elliptic-mismatch}} — 椭圆曲线上 de Rham 与 Betti 局部系统的分歧 — 对 $G=\mathbb G_m$、$X=E$，de Rham 侧是 $E^\vee$ 上的 $\mathbb A^1$-丛，Betti 侧是 $\mathbb G_m^2$；Riemann–Hilbert 只识别复点。

- {{card:glc/concept/derived-satake}} — 导出 Satake 等价 — 把几何 Satake 提升到导出层：球面范畴 $\operatorname{Sph}_{G,x}$ 等价于谱 Hecke 叠上幂零支撑的 ind-凝聚层。

- {{card:glc/concept/eisenstein-functor}} — Eisenstein 函子与谱侧的幂零修正 — 自守侧 $\operatorname{Eis}_{P,!}=p_!q^*$ 有连续右伴随 $\operatorname{CT}_{P,*}=q_*p^!$；谱侧朴素函子没有，须改用幂零 ind-凝聚版本。

- {{card:glc/concept/elementary-vanishing-lemma}} — 初等消失引理 — 秩 $m$ 的 $E'$ 与不可约秩 $r>m$ 的 $E$ 作张量后，其对称积上的整体上同调在 $d>rm(2g-2)$ 时为零。

- {{card:glc/concept/gaitsgory-original-proof}} — Gaitsgory 最初证明：伴随归约与 Euler 示性数 — 用下修改函子作左右伴随把消失化到复合为零，再用 Euler 示性数与 Braverman 计算归约到平凡局部系统。

- {{card:glc/concept/generalized-vanishing-theorem}} — 广义消失定理 — Ran Hecke 幺半作用唯一地经 $\operatorname{QCoh}(\operatorname{LocSys}_{\check G})$ 分解，这是广义消失猜想的范畴形式。

- {{card:glc/concept/global-nilpotent-cone-higgs}} — 全局幂零锥 — Higgs 叠中每个点的 Higgs 场逐点取值于幂零锥的闭子叠，是通常幂零锥 $\mathcal N_{\mathfrak g^*}$ 的全局对应物。

- {{card:glc/concept/hitchin-fibration}} — Hitchin 纤维化与 Hitchin 基 — 把 Higgs 场按不变多项式取值，得到 $T^*\operatorname{Bun}_G\to\mathcal A_G$；全局幂零锥正是它的零纤维。

- {{card:glc/concept/ind-coherent-sheaves}} — ind-凝聚层与完美复形的差异 — 奇异导出叠上 $\operatorname{Perf}\subsetneq\operatorname{Coh}$，完备化后 $\operatorname{QCoh}\subsetneq\operatorname{IndCoh}$。

- {{card:glc/concept/microlocal-singular-support}} — 层的微局部奇异支撑 — 可构造层在余切丛中的闭锥形子集，度量该层不能局部常值的程度。

- {{card:glc/concept/nilpotent-cone-microsupport}} — 全局幂零锥与微局部奇异支撑 — $\operatorname{Bun}_G$ 的余切叠是 Higgs 叠，全局幂零锥 $\mathrm{Nilp}_{\mathrm{glob}}$ 截出微局部奇异支撑受限的层范畴。

- {{card:glc/concept/nilpotent-singular-support}} — 谱侧的幂零奇异支撑 — 由切复形定出 $\operatorname{Sing}(\operatorname{LocSys}_{\check G})$ 的点 $(E,\nabla,A)$，再要求 $A_x$ 逐点幂零得 $\mathrm{Nilp}$。

- {{card:glc/concept/quasi-lisse-sheaves}} — 拟光滑层（quasi-lisse sheaves） — 所有层中奇异支撑落在零截面的满子范畴；它是朴素 Betti 猜想在 $\mathrm{GL}_1$ 椭圆曲线情形失败后给出的正确替代。

- {{card:glc/concept/ran-hecke-action}} — Ran 空间与 Ran Hecke 作用 — 用 Ran 空间把逐点 Hecke 作用粘成因子化幺半作用，再由局部化函子落到谱叠的拟凝聚层上。

- {{card:glc/concept/restricted-local-systems}} — 受限局部系统叠 — de Rham 之外层论里替换 $\operatorname{LocSys}_{\check G}$ 的受限叠，用取值在 $\operatorname{QLisse}(X)$ 里的张量函子描述。

- {{card:glc/concept/scheme-of-singularities}} — 奇异概形与支撑子范畴 — 由 $H^1(T_Y)$ 定义拟光滑导出叠的 $\operatorname{Sing}(Y)$，并据此截出 $\operatorname{Coh}_N$ 与 $\operatorname{IndCoh}_N$。

- {{card:glc/concept/shv-nilpotent-support}} — 奇异支撑受控的层范畴 $\operatorname{Shv}^{\mathrm{all}}_N(S)$ — 由奇异支撑落在闭锥 $N$ 中的可构造层作 ind-完备化得到的余完备满子范畴；$N=0$ 时就是拟光滑层。

- {{card:glc/concept/spectral-action}} — 谱作用 — 预期谱侧的拟凝聚层作用在 $\operatorname{DMod}(\operatorname{Bun}_G)$ 上，$E$ 处纤维切出 $E$-Hecke 范畴。

- {{card:glc/concept/tempered-categorical-conjecture}} — 温和范畴猜想 — 温和部分的预期等价：自守范畴的温和子范畴应等同于谱叠上的拟凝聚层，补上 Eisenstein 生成即完整范畴猜想。

- {{card:glc/concept/tempered-object}} — 温和对象与 Færgeman–Raskin 定理 — 用球面 Hecke 作用经左完备化的谱 Hecke 范畴分解来定义温和对象；所得子范畴与所选点无关。

- {{card:glc/concept/tempered-quotient}} — $t$ 正合性背后的商范畴 — 为修补“$\operatorname{Av}_E^1$ 是 $t$-正合”这一错误陈述，构造 Verdier 商使其上 $t$-正合、继承反常 $t$-结构且在尖点对象上保守。

- {{card:glc/concept/upper-modification-averaging}} — 平均函子（上修改） — 沿秩 $m$ 丛的上修改对应，用 Laumon 层做拉回—张量—推前的自函子，$d$ 为修改次数。

### 轨道 G — 保守性、Hitchin 量子化与 FLE（20 张）

- {{card:glc/concept/aut-sigma-module}} — oper 对应的临界扭转 D 模 $\operatorname{Aut}_\sigma$ — 取 oper 对应的特征标 $k_\sigma$，把 $\mathcal D_{\mathrm{crit}}$ 沿 $A\to k$ 张量回 $\operatorname{Bun}_G$，得临界扭转 D 模。

- {{card:glc/concept/betti-local-to-global}} — Betti 局部到整体定理 — 谱范畴 $\operatorname{Perf}(\operatorname{Maps}(Y,B\check G))$ 在可对偶 DG 范畴上的作用，由与有限集映射相容的一族幺半函子编码。

- {{card:glc/concept/betti-spectral-stack}} — Betti 谱叠 $\operatorname{Maps}(Y,B\check G)$ — 由点函子 $S\mapsto\operatorname{Maps}(S\times Y,B\check G)$ 刻画的谱叠；$Y=X(\mathbb C)$ 时就是 Betti 局部系统叠。

- {{card:glc/concept/canonical-borel-torsor}} — 典范 $\check B$-挠子与到 $\operatorname{Bun}_{\check G}$ 的常值映射 — 主 $\mathfrak{sl}_2$ 三元组给出 $X$ 上典范 $\check B$-挠子 $\mathcal F^{\mathrm{op}}_{\check B}$，任何 oper 的底层 $\check B$-挠子都是其拉回。

- {{card:glc/concept/categorical-trace}} — 范畴迹 — 对可对偶 DG 范畴与自函子，仿向量空间迹的公式定义、落在 $\operatorname{Vect}$ 中的对象。

- {{card:glc/concept/derham-ran-construction}} — de Rham Ran 构造与 Betti 的比较 — de Rham 侧把局部 Hecke 范畴沿对角映射粘成 Ran 范畴；其到谱侧 QCoh 的幺半函子核很大，正是消失猜想来源。

- {{card:glc/concept/drinfeld-sokolov-gauge}} — Drinfeld–Sokolov 规范形式与 Kostant 切片 — 平凡化下 oper 联络形如 $d+(f+\rho(t))dt$，每个 $\check N((t))$-规范类有唯一代表 $d+(f+v(t))dt$，$v$ 取值于 $e$ 的中心化子——这就是 Kostant 切片。

- {{card:glc/concept/feigin-frenkel-center}} — Feigin–Frenkel 中心 — 临界水平仿射 Kac–Moody 代数的中心（及其真空模的自同态代数）典范地同构于 oper 空间上的函数；PBW 分次给出 $W(\mathfrak c_{\check G,\Omega})$。

- {{card:glc/concept/frobenius-twisted-trace}} — Frobenius 扭曲的迹与谱分解 — 把 $\operatorname{Fr}$ 与迭代 Hecke 变换复合后的范畴迹（取值于 $\operatorname{QLisse}(X^I)$）猜想为相应 shtuka 模空间的上同调。

- {{card:glc/concept/fundamental-local-equivalence}} — 基本局部等价（预期形式） — 临界 Kazhdan–Lusztig 范畴预期等价于 $\operatorname{Op}^{\mathrm{unr}}_{\check G,x}$ 上的 $\operatorname{IndCoh}$；§14.5 构造只用到真空生成部分。

- {{card:glc/concept/g-oper}} — $\check G$-oper — 相对 $X$ 的 $D_X$-概形 $Y$ 上的 $(\check B,\nabla)$ 二元组，其 $\check B$-约化的第二基本形式落在开轨道内（简单负根分量处处非零）。

- {{card:glc/concept/hecke-eigensheaf-oper}} — Beilinson–Drinfeld 定理：$\operatorname{Aut}_\sigma$ 是 Hecke 特征层 — 对每个 $V\in\operatorname{Rep}(\check G)$，$H_{V,x}$ 在 $\operatorname{Aut}_\sigma$ 上等于张量 $V_{\sigma,x}$，故它是 Hecke 特征层。

- {{card:glc/concept/hecke-lisse-sheaves}} — Hecke 光滑层与幂零奇异支撑 — 所有迭代 Hecke 变换都沿曲线方向局部常值的层；在 Betti 情形，这与幂零奇异支撑等价。

- {{card:glc/concept/hitchin-base}} — Hitchin 底空间 — Chevalley 商丛 $\mathfrak c_{\check G,\Omega}\simeq\bigoplus_i\Omega_X^{d_i+1}$ 的全局截面；经典上为 Hitchin 底空间，量子上为临界中心谱。

- {{card:glc/concept/locsys-on-homotopy-type}} — 同伦型上的局部系统 — 同伦型 $Y$ 上的局部系统范畴，等价于 $\operatorname{Fun}(Y,\operatorname{Vect})$，从而只依赖 $Y$ 的同伦型。

- {{card:glc/concept/opers-hitchin-torsor}} — oper 空间是 Hitchin 底空间上的挠子 — $\operatorname{Op}_{\check G}(X)$ 是 $\operatorname{Hitch}_{\check G}$ 的挠子，故 $\operatorname{gr}A\simeq A^{\mathrm{cl}}$。

- {{card:glc/concept/quantum-hitchin-map}} — 量子 Hitchin 映射 — 临界扭转微分算子层 $\mathcal D_{\mathrm{crit}}$ 的全局截面代数同构于 oper 空间上的函数代数 $A$，其相伴分次同构于 $T^*\operatorname{Bun}_G$ 上的函数。

- {{card:glc/concept/restricted-categorical-langlands}} — 受限范畴 Langlands 猜想 — 受限形式猜想：幂零支撑子范畴与受限谱叠上的 $\operatorname{IndCoh}$ 等价，可能需限制到直和因子。

- {{card:glc/concept/restricted-spectral-stack}} — 受限谱叠 $\operatorname{LocSys}^{\mathrm{restr}}_{\check G}$ — 由带右 $t$-正合条件的幺半函子给出的点函子所定义的谱叠，是可构造与 $\ell$-进情形中正确的谱对象。

- {{card:glc/concept/restricted-variant-formal-model}} — 受限变体的形式局部模型 — 在 $\mathbb C$ 上，受限变体以半单化处的形式完备化 $(\pi^{-1}(\bar\sigma))^\wedge$ 为局部模型；这只是形式局部描述，不是代数同构。

### 轨道 H — 整体猜想的证明（30 张）

- {{card:glc/concept/critical-kazhdan-lusztig-category}} — 临界 Kazhdan–Lusztig 范畴 — 临界水平 $\widehat{\mathfrak g}_{\mathrm{crit}}$ 的 $L^+G$-模范畴；FLE 把它等同于非分歧 oper 上的 IndCoh。

- {{card:glc/concept/critical-weyl-object}} — 临界 Weyl 对象与 Drinfeld–Sokolov 像 — 临界 Weyl 对象 $\mathbb W^{\check\lambda}_{\mathrm{crit}}$ 的 DS 像是正则 oper 分层上的函数，FLE 下对应 $(i_{\check\lambda})_*\mathcal O$。

- {{card:glc/concept/cuspidal-conservativity}} — 尖点函子的保守性 — 定理 16.7.1：$\mathbb L_{G,\mathrm{cusp}}$ 保守；配合左伴随，只需识别单子 $\mathbb L_{G,\mathrm{cusp}}\mathbb L^L_{G,\mathrm{cusp}}$ 为恒等。

- {{card:glc/concept/double-adjunction}} — 双伴随性与自对偶代数 — 定理 16.8.1：尖点函子的左、右伴随典范等价；由此 $\mathcal A_{G,\mathrm{irr}}$ 完美且自对偶。

- {{card:glc/concept/drinfeld-sokolov-reduction}} — Drinfeld–Sokolov 约化（半无限上同调） — $\Psi(M)=C^{\infty/2}(\mathfrak n((t)),M\otimes k_\chi)$：临界模的半无限上同调，也称 BRST 约化，是 FLE 的底层函子。

- {{card:glc/concept/eisenstein-compatibility}} — Eisenstein 函子的 Langlands 相容性 — 图表 (16.1)：自守 Eisenstein 函子 $\operatorname{Eis}_P$ 与谱侧 $\operatorname{Eis}^{\mathrm{spec}}_{\check P}$ 在 Langlands 函子下相容。

- {{card:glc/concept/eisenstein-reduction}} — Eisenstein 生成的子范畴与尖点归约 — 设真 Levi 的 Langlands 等价已成立，则 $\mathbb L_G$ 在 Eisenstein 直和因子上是等价 (16.5)，整体问题归约到尖点部分。

- {{card:glc/concept/factorization-fle}} — 因子化 FLE 与谱 Poincaré 函子 — 定理 15.2.1 的 Ran 空间版本：临界 KL 范畴在 Ran 上等价于非分歧 oper 上的 IndCoh，与局部化相容。

- {{card:glc/concept/generic-oper-coalgebra}} — 一般位置 oper 与有限 étale 代数 — $\mathcal B_{G,\mathrm{irr}}$ 是一般位置 oper 叠的 de Rham 直接像，故 $\mathcal A_{G,\mathrm{irr}}$ 是有限 étale 交换代数。

- {{card:glc/concept/geometric-casselman-shalika}} — 几何 Casselman–Shalika 公式 — 带除子 $D$ 的 Whittaker 系数等于把 $D$ 对应的表示 $V^D$ 经 Hecke 作用打到 $\mathcal F$ 上之后的普通系数。

- {{card:glc/concept/global-langlands-functor}} — 整体 Langlands 函子与重整化目标 — $\mathbb L_G$ 落在幂零支撑 IndCoh，粗影 $\mathbb L_G^0$ 落在 QCoh，且 $\mathbb L_G^0=\Psi\circ\mathbb L_G$（$\Psi$ 遗忘）。

- {{card:glc/concept/global-nilpotent-cone}} — 全局幂零锥 — 余切叠 $T^*\operatorname{Bun}_G=\operatorname{Higgs}_G$ 在 Hitchin 映射下零纤维；去掉正则轨迹的 $\mathrm{Nilp}_{\mathrm{irreg}}$ 恰对应反温和对象。

- {{card:glc/concept/hecke-moving-theorem}} — Hecke 移动定理 — 若奇异支撑不落在 $\mathrm{Nilp}_{\mathrm{irreg}}$ 内，则存在有效除子 $D$，使 Hecke 平移后 $\mathrm{Nilp}_{\mathrm{Kos}}$ 成为奇异支撑的不可约分支。

- {{card:glc/concept/km-whittaker-duality}} — Kac–Moody–Whittaker 对偶与常数项相容性 — 常数项相容性 (16.2) 需用 KM–Whittaker 对偶：临界 KL 范畴之间的函子由半无限上同调给出。

- {{card:glc/concept/kostant-component}} — Kostant 分支 — Kostant 截面在 Hitchin 零点的值给出正则幂零轨迹 $\mathfrak f^{\mathrm{glob}}$，唯一不可约分支 $\mathrm{Nilp}_{\mathrm{Kos}}$ 控制首个 Whittaker 系数。

- {{card:glc/concept/local-whittaker-category}} — 局部 Whittaker 范畴与双 Whittaker 范畴 — 带 $G(\mathcal K)$ 作用的 DG 范畴对 $N(\mathcal K)$ 取 $\psi$-等变部分得 $\operatorname{Wh}$；双 Whittaker 范畴充当重构映射的基环。

- {{card:glc/concept/microlocal-index-theorem}} — 特征圈与 Færgeman–Raskin 微局部指标定理 — 可构造层的特征圈在 $\mathrm{Nilp}_{\mathrm{Kos}}$ 上的整系数重数（带符号）等于 Whittaker 系数的 Euler 示性数，从而给出系数非消失的判据。

- {{card:glc/concept/multipoint-localization}} — 多点局部化与生成性 — 多点因子化把临界 KL 范畴写成各点临界模的张量积；局部化可加全局谱参数，点数够多时生成尖点部分。

- {{card:glc/concept/numerical-rank-one}} — 归约到数值秩 $n=1$ — 伴随型、$g_X>1$ 时 $\mathcal A_{G,\mathrm{irr}}\simeq\mathcal O^{\oplus n}$，由 $\operatorname{End}(W_i)=k$ 得 $n=1$。

- {{card:glc/concept/pointwise-fle}} — 临界 FLE（点态形式） — 定理 15.2.1：临界 KL 范畴等价于非分歧 oper 上的 IndCoh，且对 FG 的 $t$-结构 $t$-正合、与几何 Satake 相容。

- {{card:glc/concept/quantum-local-langlands}} — 量子局部 Langlands 与 FLE 的边界值 — 临界 FLE 是量子局部几何 Langlands 的边界值：水平由参数 $c$ 配对，$c\to0$ 的极限即 FLE。

- {{card:glc/concept/renormalized-whittaker-coefficient}} — 重整化 Whittaker 系数 — 由谱作用与 $\operatorname{coeff}$ 的对偶复合（余作用）得到、取值于 $\operatorname{QCoh}(\operatorname{LocSys}_{\check G})$ 的 Whittaker 泛函。

- {{card:glc/concept/semi-infinite-category}} — 半无限范畴与局部限制函子 — 负半无限范畴 $\operatorname{SI}^-_P$ 给出限制函子 $r^-_P$ 及其伴随 $J^-$，其谱描述为纤维积 (16.4)。

- {{card:glc/concept/spectral-pushforward-square}} — 谱方块：推前与 Ran 插入 — 引理 16.3.1：沿局部系统叠之间的推前与 Ran 插入 $\operatorname{inv}^+$ 使局部化方块 (16.3) 交换。

- {{card:glc/concept/spectral-satake-hecke}} — 临界球面 Hecke 范畴的谱描述 — 临界球面 Hecke 范畴等价于穿孔圆盘粘接局部系统的 Steinberg 叠上的 IndCoh，卷积变为对应作用。

- {{card:glc/concept/tempered-category}} — 温和范畴 — 使重构映射的像覆盖整个范畴的 $G(\mathcal K)$-范畴；它是保守性定理成立的子范畴，非分歧时用球面不变量到 Whittaker 不变量的保守性判定。

- {{card:glc/concept/unramified-oper}} — 非分歧 oper 空间 — 穿孔圆盘上底层局部系统可延拓到圆盘的 oper 组成的纤维积，是临界 FLE 的谱空间。

- {{card:glc/concept/whittaker-coefficient}} — 第一个 Whittaker 系数 — 把 $\mathcal F$ 拉回到 $N$-丛叠、以指数层扭转、再取紧支撑 de Rham 上同调得到的标量不变量，是 Whittaker 一侧全部构造的出发点。

- {{card:glc/concept/whittaker-conservativity}} — Whittaker 系数的保守性 — 限制到温和部分后，重整化 Whittaker 系数函子保守——系数为零则对象本身为零；de Rham 与受限（Betti／可构造）两种形式各有一条。

- {{card:glc/concept/whittaker-equivalence}} — Whittaker 形式与 oper 上的 IndCoh — 临界 Whittaker 范畴 $\simeq\operatorname{IndCoh}(\operatorname{Op}_{\check G}(D^\times))$；再加「局部系统延拓到 $D$」即得 FLE 的谱侧。

### 轨道 O — 总览（4 张）

- {{card:glc/concept/cuspidal-de-rham}} — 尖点 de Rham 形式（猜想） — de Rham 侧应在 $\operatorname{DMod}_{\mathrm{coh}}(\operatorname{Bun}_G)$ 尖点部分与 $\operatorname{Coh}$ 的不可约局部系统侧间有 $t$-正合等价。

- {{card:glc/concept/local-gl-schematic}} — 局部几何 Langlands（纲要形式） — 应有几乎等价 $LG\text{-}\mathrm{Mod}\simeq\operatorname{QCohCat}(\operatorname{LocSys}_{\check{G}}(D^\circ))$。

- {{card:glc/concept/quantum-local-gl}} — 量子局部几何 Langlands（猜想） — 扭曲 $D$ 模变形：应有几乎等价 $LG\text{-}\mathrm{Mod}_\kappa\simeq L\check{G}\text{-}\mathrm{Mod}_{\check\kappa}$，且关于 $G$ 与对偶群对称。

- {{card:glc/concept/unramified-global-gl}} — 非分歧整体几何 Langlands 对应（猜想） — 对每个几何不可约的 $\check{G}$-局部系统 $\sigma$，$\operatorname{Bun}_G$ 上应存在唯一以 $\sigma$ 为特征值的 Hecke 特征层 $\operatorname{Aut}_\sigma$。


## GLC I 资料卡（Gaitsgory–Raskin）（11 张）

### 轨道 A — 函子的构造（4 张）

- {{card:glc1/concept/automorphic-category}} — 自守范畴 $\operatorname{D\!-\!mod}^{1/2}(\operatorname{Bun}_G)$ — 几何 Langlands 的自守侧：$\operatorname{Bun}_G$ 上按 $\det_{\operatorname{Bun}_G}$ 的平方根 gerbe 扭曲的 D 模范畴，本篇的主要研究对象。

- {{card:glc1/concept/betti-automorphic-category}} — Betti 自守范畴 $\operatorname{Shv}^{\mathrm{Betti}}_{1/2,\operatorname{Nilp}}(\operatorname{Bun}_G)$ — Betti 侧的自守范畴：$\operatorname{Bun}_G$ 上按 $\det^{1/2}$ 扭曲、奇异支撑落在整体幂零锥内的层范畴，由 $i^L$ 紧生成。

- {{card:glc1/concept/half-twist}} — 半步扭曲（half-twist）与 $\det$ 归一化 — 把 D 模按 $\det_{\operatorname{Bun}_G}$ 的平方根 $\mu_2$-gerbe 扭曲一次的操作；$\omega_X^{1/2}$ 的选取使这个平方根存在。

- {{card:glc1/concept/hecke-action}} — Hecke 作用与 Hecke 函子 — 几何 Satake 与 Hecke 函子合成的 monoidal 作用，再经 $\operatorname{Loc}^{\operatorname{spec}}$ 下降。

### 轨道 B — Betti 与 de Rham 版本（4 张）

- {{card:glc1/concept/indcoherent-nilpotent-support}} — 幂零奇异支撑与 $\operatorname{IndCoh}_{\operatorname{Nilp}}$ — 谱侧的层范畴：$\operatorname{IndCoh}_{\operatorname{Nilp}}(\operatorname{LS}_{{}^LG})$，经 $\Psi$ 在最终余连通处等同于拟凝聚层。

- {{card:glc1/concept/nilpotent-cone}} — 幂零锥 $\operatorname{Nilp}\subset\operatorname{Sing}(\operatorname{LS}_{{}^LG})$ — 谱侧奇异支撑里的整体幂零锥：$G=T$ 时退化为零截面；自守侧同名的锥是 Hitchin 映射在 $0$ 处的纤维，特征闭链等于它。

- {{card:glc1/concept/spectral-action}} — 谱作用（spectral action）与局部化 $\operatorname{Loc}^{\operatorname{spec}}$ — 把 Hecke 作用经 $\operatorname{Loc}^{\operatorname{spec}}$ 下降为拟凝聚层在自守范畴上的 monoidal 作用，即谱分解。

- {{card:glc1/concept/spectral-stack}} — 谱栈 $\operatorname{LS}_{{}^LG}$ 与受限变形版本 — 谱侧底栈：$X$ 上带联络的 ${}^LG$-丛的模栈；其受限变形版本 $\operatorname{LS}^{\operatorname{restr}}$ 承载受限 GLC 的谱侧。

### 轨道 C — 谱作用（2 张）

- {{card:glc1/concept/coarse-langlands-functor}} — 粗化 Langlands 函子 $L_{G,\mathrm{coarse}}$ — 由真空 Poincaré 层经谱作用给出的 $L^L_{G,\mathrm{temp}}$ 的右伴随，取值于拟凝聚层而非归纳凝聚层。

- {{card:glc1/concept/langlands-functor}} — Langlands 函子 $L_G$ 与主定理 1.6.2 — 由粗化函子的余连通性造出的自守→谱函子 $L_G$，被 $\operatorname{QCoh}(\operatorname{LS}_{{}^LG})$-线性与真空系数函子唯一刻画。

### 轨道 E — 唯一性与等价（1 张）

- {{card:glc1/conjecture/glc-conjecture}} — 几何 Langlands 猜想（de Rham 与 Betti 两种陈述） — 断言 Langlands 函子 $L_G$ 是等价；de Rham 与 Betti 两个版本在本篇被证明互相等价。


## Kapustin–Witten 资料卡（67 张）

### 轨道 A — N=4 超对称 Yang–Mills 与 S-对偶（11 张）

- {{card:kw/concept/bps-state}} — BPS 态 — 质量等于中心荷模的态（$M=|Z|$），保持部分超对称；其质量受保护，因此 BPS 谱是检验 S-对偶、确定超荷相因子的精确工具。

- {{card:kw/concept/electromagnetic-duality}} — 电磁对偶 — 交换电场与磁场、把耦合常数取倒数并同时把规范群换成对偶群的对偶性；在 $\mathcal N=4$ 中它被提升为 S-对偶，是几何 Langlands 的物理源头。

- {{card:kw/concept/gno-dual-group}} — GNO 对偶群 — Goddard–Nuyts–Olive 对偶群：电核取 $G$ 的权格、磁核取对偶群 ${}^LG$ 的权格（即 $G$ 的余权格）；它把电磁对偶翻译成群论，也就是 Langlands 对偶群。

- {{card:kw/concept/langlands-dual-group}} — Langlands 对偶群 — 把 $G$ 的根数据取对偶（权格与余权格互换）得到的群 ${}^LG$：$\mathrm{SU}(N)\leftrightarrow\mathrm{PSU}(N)$、$E_8$ 自对偶；它同时是 GNO 对偶群，几何 Langlands 的右侧就出现它。

- {{card:kw/concept/n4-sym-theory}} — $\mathcal N=4$ 超对称杨–米尔斯理论 — 十维超对称杨–米尔斯降维得到的四维最大超对称规范理论：16 个超荷、$\mathrm{SU}(4)_R$ R-对称与复耦合 $\tau$；本文对它作拓扑扭化、紧化并读出几何 Langlands。

- {{card:kw/concept/s-duality}} — S-对偶 — 四维 $\mathcal N=4$ 的强弱对偶猜想：$\tau\mapsto-1/(n_g\tau)$，同时把 $G$ 换成 ${}^LG$、电换磁；它与 $T:\tau\mapsto\tau+1$ 生成离散群 $\Gamma$。

- {{card:kw/concept/supercharge}} — 超荷 — 超对称变换的生成元 $Q$，把玻色子映成费米子；$\mathcal N=4$ 中有 16 个，其反对易子给出四维平移；扭化的目标就是把某个超荷变成标量且 $Q^2=0$。

- {{card:kw/concept/theta-angle}} — $\theta$ 角 — 规范理论中 $\int\mathrm{Tr}\,F\wedge F$ 拓扑项的系数，以 $2\pi$ 为周期；它与 $1/e^2$ 组成复耦合 $\tau$，$T:\tau\mapsto\tau+1$ 就是把 $\theta$ 平移 $2\pi$。

- {{card:kw/deriv/gno-to-langlands}} — 从 GNO 对偶群到 Langlands 对偶群 — 从 GNO 关于电荷取权格、磁荷取对偶群权格的结果出发，经 Montonen–Olive 的耦合反演与群交换、Atiyah 的指认，得到 N=4 SYM 的 S-对偶是几何 Langlands 对偶的物理来源。

- {{card:kw/deriv/sdual-sl2z}} — S-对偶生成元、SL(2,Z) 与超荷的双覆盖 — 从 $\mathrm{SL}(2,\mathbb Z)$ 的生成元 $S,T$ 出发，经中心荷的协变变换得到超荷在 $S$ 下的相位；该相位的平方根使对偶群须由 $(-1)^F$ 双覆盖，并定出 $S$ 在扭化参数 $t$ 上的作用。

- {{card:kw/deriv/table1-and-ng}} — 非单边（non-simply-laced）群的 $n_g$ 修正与 Table 1 — 从 Table 1 的七行对偶出发，说明非单边群的 $S$ 变换是 $\tau\to-1/(n_g\tau)$：$F_4$ 取 $n_g=2$、$G_2$ 取 $n_g=3$；$\mathrm{Sp}(k)$ 与 $\mathrm{Spin}(2k+1)$ 因两边李代数不同构，须分别设 $\tau,\tau'$，归一化后也取 $n_g=2$。

### 轨道 B — 拓扑扭化与四维 TQFT（11 张）

- {{card:kw/concept/brst-operator}} — BRST 算子 — 扭化后得到的幂零标量超荷 $Q$（$Q^2=0$），作用像 BRST 微分：物理量取 $Q$-上同调，$Q$-恰当项视为零；本文的 $Q$ 来自扭化而非规范固定。

- {{card:kw/concept/cohomology}} — 上同调 — $Q$-闭模 $Q$-恰当得到的商空间；扭化理论的物理态与算子就是 $Q$ 的上同调类，$Q$-恰当的量视为零。

- {{card:kw/concept/instanton}} — 瞬子 — 四维欧氏规范场的有限作用量经典解，以第二陈数 $k=\frac1{8\pi^2}\int\mathrm{Tr}\,F\wedge F$ 分类；$k\ne0$ 时扭化方程在 $t\ne0,\infty$ 无解，瞬子只在退化极限出现。

- {{card:kw/concept/r-symmetry}} — R-对称 — 作用在超荷上的内部对称群；$\mathcal N=4$ 时为 $\mathrm{SU}(4)_R\cong\mathrm{Spin}(6)$，扭化就是把 $\mathrm{SU}(2)_\ell\times\mathrm{SU}(2)_r$ 对角嵌入自旋群，与之交换的 $U(1)_K$ 保留下来；其中心 $I$ 也标定 S-对偶的相因子。

- {{card:kw/concept/topological-qft}} — 拓扑量子场论 — 只依赖流形光滑结构、不依赖度规的量子场论；存在标量超荷 $Q$ 使 $Q^2=0$ 且 $T_{\mu\nu}=\{Q,b_{\mu\nu}\}$，故配分函数与度规无关。

- {{card:kw/concept/topological-twist}} — 拓扑扭化 — 把自旋群对角嵌入自旋群×R-对称群，重新分解超荷表示，使某个超荷成为标量并平方为零；不是截断，理论仍是同一个 $\mathcal N=4$。

- {{card:kw/deriv/canonical-parameter}} — 典范参数 Ψ：定义、S 作用与消去 t — 从拓扑项系数 eq (3.49) 出发，把 $t$ 与 $\tau$ 的组合定义为 $\Psi$ eq (3.50)；作用量写成 $I=\delta_tV+(i\Psi/4\pi)\int\mathrm{Tr}F\wedge F$，再用 $\delta'_t=\delta_t/\sqrt{1+t^2}$ 证明物理只依赖 $\Psi$，$S,T$ 在 $\Psi$ 上是 Möbius 变换。

- {{card:kw/deriv/one-parameter-family}} — 一族拓扑场论：t ∈ CP¹ 与 Q² = 0 — 从 GL 扭化留下的两个不变超荷出发，把 $Q=uQ_\ell+vQ_r$ 射影化为 $t=v/u\in\mathbb{CP}^1$；$Q$-不变方程化为 eq (3.29) 的椭圆方程组，$t=\pm i$ 给平坦联络、实 $t$ 给实椭圆族，故得到一整族 TQFT。

- {{card:kw/deriv/psi-special-points}} — Ψ 的特殊点与为什么必须是 GL 扭化 — 从 $\Psi$ eq (3.50) 读出特殊点：$t=\pm i$ 给 $\Psi=\infty$ 且与 $\tau$ 无关，$t=\pm1$ 给 $\Psi=\mathrm{Re}\,\tau$，$|t|=1$ 给实 $\Psi$；逆式 eq (3.52) 说明弱耦合下 $t\to\pm1$，定向反转给 $\Psi\to-\Psi$。

- {{card:kw/deriv/twist-construction}} — GL 扭化的构造：选哪个 Spin(4) — 从弯曲四维流形上需要标量超荷出发，选同态 $\kappa$ 把 $\mathrm{Spin}(4)$ 嵌入 $\mathrm{Spin}(6)$，使 4 与 6 按 $(2,1)\oplus(1,2)$ 与 $(2,2)\oplus(1,1)\oplus(1,1)$ 分解，得到不变旋量 $\varepsilon_\ell,\varepsilon_r$ 与标量超荷 $Q=uQ_\ell+vQ_r$。

- {{card:kw/deriv/vanishing-theorem}} — Q-不变方程与消失定理 — 从 eq (3.29) 出发，用恒等式 eq (3.32) 与 eq (3.33)、(3.34) 证明：紧致无边四维流形上若 $\int\mathrm{Tr}F\wedge F\neq0$，则除 $t=0,\infty$ 外无解；且在一个 $t$ 有解则对所有 $t$ 有解，解为平坦 $G_{\mathbb C}$ 联络。

### 轨道 C — 紧化与 Hitchin 模空间（14 张）

- {{card:kw/concept/complex-structure}} — 复结构 — 切丛上满足 $I^2=-1$ 且可积的自同态；B-模型只依赖一个复结构，而 $M_H$ 上有一整族由 $S^2$ 参数化的复结构，扭化参数正是选它的参数。

- {{card:kw/concept/higgs-bundle}} — 希格斯丛 — 曲线 $C$ 上的对 $(E,\varphi)$：$E$ 是 $G$-丛，希格斯场 $\varphi\in H^0(C,K_C\otimes\mathrm{ad}E)$；稳定对构成 $M_H$ 在复结构 $I$ 下的模型。

- {{card:kw/concept/higgs-field}} — 希格斯场 — 紧化后在 $C$ 上留下的 $(1,0)$-形式场 $\varphi$，即 $K_C\otimes\mathrm{ad}E$ 的全纯截面；它与联络 $A$ 一起编码 Hitchin 方程，并在复结构 $J$ 下与 $A$ 合成平坦 $G_{\mathbb C}$ 联络。

- {{card:kw/concept/hitchin-fibration}} — Hitchin 纤维化 — 把 $(E,\varphi)$ 送到 Casimir 不变量的映射 $\pi:M_H\to B$：底与一般纤维的复维都占一半、一般纤维是复环面，使其成为完全可积系统，也是 SYZ 镜像的几何基础。

- {{card:kw/concept/hitchin-moduli}} — Hitchin 模空间 — Hitchin 方程 $F-\varphi\wedge\varphi=0,\ D\varphi=0,\ D\star\varphi=0$ 的解模规范群得到的空间 $M_H(G,C)$：复维 $(2g-2)\dim G$ 的超凯勒流形，是紧化后二维 sigma 模型的靶空间。

- {{card:kw/concept/hyperkahler-manifold}} — 超凯勒流形 — 带三个复结构 $I,J,K$（满足四元数关系）与相容度量、且三个辛形式都闭的流形；超凯勒性使同一流形上有一整族复结构，是二维 A/B 模型可以互换的几何前提。

- {{card:kw/concept/hyperkahler-quotient}} — 超凯勒商 — 对超凯勒流形取三个矩映射同时为零、再模去群作用，得 $X/\!/\!/H=\vec\mu^{-1}(0)/H$；它自动继承超凯勒结构，$M_H=\mathcal W/\!/\!/G$ 是主要例子。

- {{card:kw/concept/integrable-system}} — 可积系统 — 有足够多（半维数）两两 Poisson 交换的 Hamilton 量的辛流形；$M_H$ 在复结构 $I$ 下完全可积，等值面就是 Hitchin 纤维，一般纤维是紧复环面。

- {{card:kw/concept/moment-map}} — 矩映射 — 群作用在辛流形上给出的守恒量映射 $\mu:X\to\mathfrak h^*$，由 $\iota_{V(\epsilon)}\omega=\delta\mu_\epsilon$ 定义；Hitchin 方程正是三个矩映射同时为零。

- {{card:kw/concept/riemann-surface}} — Riemann 面 — 紧致的一维复流形（复代数曲线）；本文取亏格 $g>1$，使半单群 $G$ 的平坦联络一般不可约，它是 Hitchin 方程与几何 Langlands 的共同舞台。

- {{card:kw/deriv/compactify-to-hitchin}} — 紧化到 Hitchin 方程：M = Σ×C — 从 $M=\Sigma\times C$ 与尺度分层出发，用 §3.4 的平方和论证说明极小解在 $C$ 上满足 Hitchin 方程 $F-\varphi\wedge\varphi=0$、$D\varphi=D^*\varphi=0$；由此低能有效理论是以 $M_H$ 为靶的二维 sigma 模型。

- {{card:kw/deriv/hitchin-integrability}} — Hitchin 系统的完全可积性与 Lagrange 纤维 — 从 Hitchin 纤维化 $\pi:M_H\to B$ 出发，用 Casimir 多项式次数算出 $\dim B=\frac12\dim M_H$；再构造 $\frac12\dim M_H$ 个对 $\Omega_I$ Poisson 对易的 $I$-全纯哈密顿量 $H_a$，证明 $M_H$ 在 $I$ 中完全可积、纤维一般为复环面。

- {{card:kw/deriv/hyperkahler-quotient}} — 超凯勒商与三个复结构 I, J, K — 从场空间 $W$ 的平坦超凯勒度规出发，写出复结构 $I,J,K$ 与矩映射 $\mu_I,\mu_J,\mu_K$；$\mu_I=\mu_J=\mu_K=0$ 模去规范群即 $M_H=W///G$，而 $I$、$J$ 中的全纯条件分别给出 Hitchin 对与平坦 $G_{\mathbb C}$ 联络。

- {{card:kw/deriv/mh-sigma-data}} — M_H 上的 sigma 模型数据与维数公式 — 从二维有效理论出发，确定 $M_H$ 上的度规与 $B$-场：物理度规是 $\mathrm{Im}\,\tau$ 倍的自然度规 eq (4.15)，$B$-场是 $-\mathrm{Re}\,\tau\,\omega_I$ eq (4.19)；并得到复维 $(2g-2)\dim G$ 与 Hitchin 纤维化的半维数公式。

### 轨道 D — 二维 TQFT 与镜像对称（14 张）

- {{card:kw/concept/a-brane}} — A-膜 — A-模型的边界条件：支撑上保留 A-型超荷；Lagrange 情形（$\omega|_N=0$，维数恰为中维）配平坦 Chan–Paton 丛；支撑也可以余各向同性（维数高于中维），但原文只处理 $Y=X$、秩一的情形，此时要求 $(\omega^{-1}F)^2=-1$。

- {{card:kw/concept/a-model}} — A-模型（A 扭化 sigma 模型） — 把二维 sigma 模型按一对复结构 $(J_+,J_-)$ 扭化、取 $J_+=-J_-=J$ 得到的拓扑模型；它只依赖辛形式 $\omega_J$，在本文 $\Psi=0$ 处出现。

- {{card:kw/concept/b-brane}} — B-膜 — B-模型的边界条件：支撑是复子流形、Chan–Paton 丛全纯；一般情形下它与 A-膜在 S-对偶下互换（$I$ 中的自对偶除外），零膜与空间充满全纯丛都是 B-膜。

- {{card:kw/concept/b-model}} — B-模型（B 扭化 sigma 模型） — 取 $J_+=J_-=\hat J$ 的扭化；方程合成 $(1-\mathrm i\hat J)\mathrm{d}\Phi=0$ 故映射为常数，模型只依赖复结构 $\hat J$，在 $\Psi=\infty$ 处出现。

- {{card:kw/concept/eigenbrane}} — 特征膜（eigenbrane） — 线算子的特征膜：存在向量空间 $V$ 使 $XB\simeq B\otimes V$；特征值是向量空间而非数，交换的算子可同时有特征膜，$V$ 随基点连成平坦丛。

- {{card:kw/concept/mirror-symmetry}} — 镜像对称（本文版本） — 二维 sigma 模型的等价：A-模型与 B-模型互换。本文中 S-对偶把它实现为 $B_J(M_H(G))\cong A_K(M_H({}^LG))$，再复合 $I$ 得 $J$ 中的镜像对。

- {{card:kw/concept/thooft-operator}} — 't Hooft 算子 — 规范理论的 disorder 算子：指定经典场奇点再积分；$U(1)$ 时按磁荷 $m$ 分类，一般群按 $^L G$ 的不可约表示 $^L R$ 分类，记 $T(^L R,S)$。

- {{card:kw/concept/wilson-operator}} — Wilson 算子 — 规范理论的 order 算子 $\mathrm{Tr}_R P\exp(-\oint(A+\mathrm i\phi))$，在 $\Psi=\infty$ 处拓扑不变；作用在膜上即把 Chan–Paton 丛扭上 $E_q(R)$。

- {{card:kw/deriv/eigenbranes}} — 特征膜：XB ≅ B ⊗ V 与同时对角化 — 线算子 $X$ 贴近边界把 $B$ 变成 $XB$；若 $XB\cong B\otimes V$ 就称 $B$ 为特征膜。不同点的算子自动交换，这使同时对角化成为可能；Wilson 与 't Hooft 侧的 OPE 分别生成 $\mathrm{Rep}(G)$ 与预期的 $\mathrm{Rep}({}^LG)$。

- {{card:kw/deriv/folding}} — 折叠：线算子变成边界条件 — 线算子 $S=S''\times q$ 在二维有效理论中把它在 $\Sigma$ 上的投影分成 $Y$、$Z$ 两个区域；翻转 $Z$ 的定向并折叠后，线成为 $Y\otimes Z$ 中的 $(Y,Z)$-膜即新的边界条件，两边界之间的态空间 $H_{B_1,B_2}$ 是双模，$H_{B,B}$ 则是边界局部算子代数。

- {{card:kw/deriv/generalized-complex}} — 广义复几何：A/B 与 B-场的统一语言 — 用广义复结构 $\mathcal I$ 统一两类拓扑模型：$I_J$ 给 B-模型、$I_\omega$ 给 A-模型；$B$-场是 $M(B_0)$ 的共轭作用，约化族的 $I_t$ 只依赖 $J,\omega_I,\omega_K$，复化 Kähler 类写成 $-[\omega_I]\Psi$。

- {{card:kw/deriv/line-operators}} — Wilson 与 't Hooft 线算子及其分类 — 把 Wilson 与 't Hooft 线算子统一为保半超对称的算子：Wilson 由表示 $R$ 标号、't Hooft 由 $\rho:U(1)\to G$ 即 ${}^L\!R$ 标号；它们把边界 $B$ 变成 $XB$，OPE 分别生成 $\mathrm{Rep}(G)$ 与（预期）$\mathrm{Rep}({}^LG)$。

- {{card:kw/deriv/sdual-mirror}} — S-对偶 = 镜像对称（全文心脏） — $S$ 在参数 $\Psi$ 上作用为 $\Psi\mapsto-1/(n_g\Psi)$，交换 B-模型与 A-模型并把 $G$ 换成 ${}^LG$；复合复超凯勒旋转 $I:\varphi\mapsto\mathrm{i}\varphi$ 后得到镜像对称，几何上是 SYZ 的纤维 T-对偶，膜层面交换零膜与 type F 膜。

- {{card:kw/deriv/two-d-theories}} — 二维理论：B-模型、A-模型与不变量 q — 四维规范理论在 $\Sigma\times C$ 上约化得到一族二维理论，由 $CP^1_h\times CP^1_h$ 中一点标记；其不变量 $q=w_+/w_-=-t^2$ 区分 B-模型、A-模型与退化点。

### 轨道 E — 线算子、本征膜与 't Hooft 算子（17 张）

- {{card:kw/concept/affine-grassmannian}} — 仿射 Grassmannian — 把丛在一点外固定平凡化后，Hecke 修改的空间就是仿射 Grassmannian $\mathrm{Gr}_G=G_{\mathbb C}((z))/G_{\mathbb C}[[z]]$；权 $^Lw$ 标号其 Schubert 胞腔。

- {{card:kw/concept/bogomolny-equation}} — Bogomolny 方程 — 三维单极子方程 $F=\star\mathrm{d}_A\phi$；在 $\mathbb R\times C$ 上给定左右边界条件后，其解空间模规范等于 Hecke 修改空间。

- {{card:kw/concept/canonical-coisotropic-brane}} — 典范余各向同性膜（c.c. 膜） — 空间充满的 rank-1 A-膜，曲率由几何确定：$F=(\Im\tau)\omega_J$（或反号），$(\omega^{-1}F)^2=-1$；开弦代数是微分算子，是 §11 的翻译器。

- {{card:kw/concept/d-module}} — D-模 — 微分算子层上的模，几何 Langlands 的右端。本文论证 $K$ 中每张 A-膜给出 $\mathcal D_{K_M^{1/2}}$ 的模层，$\Psi=h$ 时就是普通 D-模。

- {{card:kw/concept/geometric-langlands}} — 几何 Langlands 对应 — 曲线 $C$ 上的几何对应：$^L G$ 的局部系统对应 $\mathrm{Bun}_G$ 上的 Hecke 特征 D-模；本文用扭化 $\mathcal N=4$ 的膜范畴给它一个物理来源。

- {{card:kw/concept/hecke-eigensheaf}} — Hecke 特征层 — $\mathrm{Bun}_G$ 上的层 $\mathcal F$，被 Hecke 算子作用后满足 $\mathbb H_x^V(\mathcal F)\cong V_E|_x\otimes\mathcal F$（族形式 $\mathbb H^V(\mathcal F)\cong V_E\boxtimes\mathcal F$）；它是几何 Langlands 中局部系统那一端的像。

- {{card:kw/concept/hecke-operator}} — Hecke 算子 — Hecke 算子：在曲线一点 $z$ 处把丛按权 $^Lw$ 修改，对应 $\mathrm{Bun}_G\times\mathrm{Bun}_G$ 中的 Hecke 对应；本文说明 't Hooft 算子的作用就是它。

- {{card:kw/concept/local-system}} — 局部系统 — 曲线 $C$ 上的局部常值层，等价于基本群表示 $\pi_1(C)\to G_{\mathbb C}$；电特征膜的特征值 $V_p$ 正拼成这样的局部系统。

- {{card:kw/deriv/a-to-dmod}} — c.c. A-膜、开弦代数与 A-膜→D-模 — c.c. 膜是 $(A,B,A)$ 型自对偶 A-膜；$K$ 中 A-膜与它之间的开弦态是 $D_{K^{1/2}}$ 模，于是每个 $K$ 中 A-膜给出一个 D-模：无世界面瞬子，例中平坦 $(B,A,A)$ 膜给 $K_M^{1/2}$ 的全纯截面。

- {{card:kw/deriv/back-to-4d}} — 三类膜回到四维：§12 检查表 — 回到四维半空间 $\mathbb R^2_+\times C$：用对合 $T$ 猜费米子边界条件，由 $\delta\lambda$ 推出玻色条件，再检验超流法向消失，得到 $(B,B,B)$ 零膜、$(B,A,A)$ Hitchin 纤维与 $(A,B,A)$ c.c. 膜三类边界条件。

- {{card:kw/deriv/bubbling-ope}} — 单极子冒泡、辛商与 OPE 代数 — 把 Hecke 修改空间实现为 Bogomolny 方程的辛商 $Z=C_0/G_\mathbb C$；单极子冒泡使权退化 $(m+1,m-1)\to(m,m)$ 并给出 OPE 的额外项，几何上是卷积分解 $\pi_*(IC(w)\star IC(w'))=IC(w+w')\oplus\oplus_\alpha\tilde N_\alpha\otimes IC(w_\alpha)$。

- {{card:kw/deriv/center-and-flux}} — 中心 Z、离散 flux 与 S-对偶的作用 — 中心 $Z$ 上的完美配对 $\Upsilon$ 把闭流形上的离散电、磁 flux 配对起来；在 $M=S^1\times W$ 上 $\xi(E)=a\oplus m$，$S$ 作用为 $(e,m)\mapsto(-m,e)$，把纯电扇区与纯磁扇区互换。

- {{card:kw/deriv/electric-eigenbranes}} — 电特征膜 = 平坦 ^LG_C 联络 — 用 universal Higgs bundle 拉回的联络 $A+\mathrm{i}\varphi$ 构造电特征膜；关键等式 $U_x\otimes E_q(R)=U_x\otimes E_q(R)|_x$ 说明零膜是电特征膜，其特征值是 $C$ 上的平坦 ${}^LG_\mathbb C$ 丛在 $x$ 的纤维。

- {{card:kw/deriv/grassmann-schubert}} — Hecke 修改空间、仿射 Grassmannian 与 Schubert 胞腔 — Hecke 修改空间是仿射 Grassmannian $Gr_N=GL(N,\mathbb C((z)))/GL(N,\mathbb C[[z]])$ 中对应的 Schubert 胞腔，维数 $\Delta_{{}^Lw}=\sum_{i<j}(a_i-a_j)$；紧化需加入关联表示，minuscule 权给光滑紧空间。

- {{card:kw/deriv/psi-lambda}} — Ψ ≠ 0：λ-连接与扭化 D-模 — 实 $\Psi$ 时 Hitchin 纤维不再是合法 A-膜；扭化后的 c.c. 膜把全纯结构旋转 $q$，纤维坐标变成 $\lambda=\mathrm{i}\tan(q/2)$ 的 λ-连接，于是 D-模按 $\Psi$ 加权并写成 $D_{L^{\Psi-h}}$。

- {{card:kw/deriv/toofty-hecke}} — 't Hooft 算子的 Hecke 修改：U(1) 到 U(N) — 't Hooft 算子在 Higgs 丛上实现 Hecke 修改：$U(1)$ 时 $L_+\cong L_-\otimes O(p_0)^m$，$U(N)$ 时逐 $L_i\mapsto L_i\otimes O(p_0)^{m_i}$；磁荷数组 ${}^L\!w$ 同时是 Hecke 权与仿射 Grassmannian 中 Schubert 胞腔的标号。

- {{card:kw/deriv/twisted-bundles}} — universal bundle 的障碍与 twisted 丛 — universal bundle 的粘接障碍由 $\zeta=\xi(E_{ad})\in H^2(M_H(G_{ad},C),Z)$ 度量；$\xi(E)=(\Phi\times1)^*\zeta$ 按 Künneth 分解为三部分，$m_0$ 决定 $M_H(G_{ad})$ 的分支、$e_0$ 给出平坦 $B$-场与 twisted Chan-Paton 丛，$S$ 交换 $(e_0,m_0)$。


## Raskin 射影曲线讲义资料卡（18 张）

### 轨道 A — 整体几何 Langlands（1 张）

- {{card:raskin_glc/concept/deligne-gl1-construction}} — Deligne 的 $\mathbb{G}_m$ 几何类域论构造 — 给秩 $1$ 局部系统 $\sigma$，先在 $\operatorname{Sym}^d X$ 上造 $\sigma^{(d)}$，再沿 Abel–Jacobi 映射的单连通纤维下降，得到 $\operatorname{Bun}_{\mathbb{G}_m}$ 上满足 Hecke 性质的 lisse 层 $\chi_\sigma$。

### 轨道 B — 局部几何 Langlands（11 张）

- {{card:raskin_glc/concept/coefficient-functor}} — $\operatorname{coeff}_D$：把层变成向量空间的系数函子 — 在 $\operatorname{Bun}^{\Omega(-D)}_N$ 上取 $!$-拉回、与 $\exp$ 层做 $\otimes^!$、再取紧支集积分，得到向量空间 $\operatorname{coeff}_D(\mathcal{F})$；$D=0$ 对应模形式的常数项。

- {{card:raskin_glc/concept/cuspidal-sheaf}} — 尖点层与常数项函子 — 用 Hecke 对应 $\operatorname{Bun}_{\mathrm{PGL}_2}\xleftarrow{p}\operatorname{Bun}_B\xrightarrow{q}\operatorname{Bun}_{\mathbb{G}_m}$ 定义常数项 $\mathrm{CT}_*:=q_*p^!$；$\mathrm{CT}_*\mathcal{F}\simeq 0$ 即 $\mathcal{F}$ 为尖点层。

- {{card:raskin_glc/concept/pgl2-geometric-langlands}} — $\mathrm{PGL}_2$ 的几何 Langlands 对应 — 对不可约 $\mathrm{SL}_2$ 局部系统 $\sigma$，存在 $\operatorname{Bun}_{\mathrm{PGL}_2}$ 上 perverse、尖点、在每个连通分支上不可约的 Hecke 特征层 $\mathcal{F}_\sigma$，其所有系数为 $\operatorname{Sym}^n(\sigma_x)$ 的张量积。

- {{card:raskin_glc/correction/abel-jacobi-fiber}} — Abel–Jacobi 纤维被写成 $\Gamma(X,L)\setminus\{0\}$ — 原文说 $\mathrm{AJ}_d$ 在 $L$ 处的纤维是 $\Gamma(X,L)\setminus\{0\}$；正确者应为射影空间 $\mathbb{P}\Gamma(X,L)$。前者比后者多一维；二者在 $d>2g-2$ 时都单连通，真正的区别是维数与「按除子而非按截面」的定义。

- {{card:raskin_glc/correction/b-vs-e-borel-sequence}} — Borel 正合列中的 $B$ 应为 $\cE$ — 命题 2.1.5 的证明写 $0\to L\to B\to\cO\to0$ 分裂，其中 $B$ 应为秩 2 向量丛 $\cE$。$B$ 在同页是 Borel 子群，不能充当正合列的中项；同页定义 2.1.1 与脚注都用 $\cE$。

- {{card:raskin_glc/correction/bh1-vs-bh0}} — 常数项证明中的 $BH^1$ 应为 $BH^0$ — 命题 2.1.5 的证明说 $q_d$ 的纤维是 $BH^1(X,L)$，又说 $H^1(X,L)$ 可缩；但 $d>2g-2$ 时 $H^1=0$，正确纤维是 $R\Gamma(X,L)[1]\simeq H^0(X,L)[1]$，即 $BH^0(X,L)$。把 $H^1$ 与 $H^0$ 混为一谈会让读者以为扩张空间平凡，实际上扩张仍有 $H^0$ 的自同构。

- {{card:raskin_glc/correction/holonomic-vs-holomorphic}} — 「holonomic 模形式」应为「holomorphic 模形式」 — 原文写「a (holonomic) modular form」，括号里的 holonomic 应为 holomorphic（全纯）。holonomic 是 D-模的有限性条件，与模形式的全纯性无关；上下文正在定义权 k、级 1 的模形式，只能是全纯。

- {{card:raskin_glc/correction/perverse-lisse-swap}} — $\sigma^{(d)}$ 与 $\mathcal{F}_\sigma$ 的 perverse/lisse 性质被互换 — 原文说 $\sigma^{(d)}$ 是 perverse 但非 lisse；实际上 $\sigma^{(d)}$ 是 $\operatorname{Sym}^d X$ 上的秩 $1$ 局部系统，因而是 lisse；真正 perverse 但非 lisse 的是 $\mathcal{F}_\sigma$。

- {{card:raskin_glc/correction/rep-g-vs-rep-gdual}} — $\Gd$-局部系统的函子定义误写 $\Rep(G)$ — 原文把 $\Gd$-局部系统定义为右 t-正合对称幺半函子 $\Rep(G)\to\Shv(X)$；按上下文（$\Gd$-局部系统、$V_\sigma$、下一句 $V\in\Rep(\Gd)$）应为 $\Rep(\Gd)\to\Shv(X)$。$\Rep(G)$ 是 $G$-丛的表示，方向正好相反。

- {{card:raskin_glc/correction/vilonon-spelling}} — 作者名 Vilonen 被拼成 Vilonon — 定理 5.1.7 的标题把作者之一 Vilonen 拼成 Vilonon。这是人名排印错误，不影响定理内容；正确拼写见 FGV 的两篇原始论文。

- {{card:raskin_glc/derivation/cuspidal-vanishing}} — 尖点层在 $d>2g-2$ 的 $!$-消没：命题 2.1.5 的拆解 — 把命题 2.1.5 拆成四步：扩张分裂、纤维识别为 $B H^0$、$B\mathbb{G}_a$ 的层范畴平凡、由 $q_{d,*}$ 等价推出 $p_d^!\mathcal{F}=0$。

### 轨道 C — 证明工具（1 张）

- {{card:raskin_glc/concept/fourier-deligne-transform}} — Fourier–Deligne 变换与 $\operatorname{coeff}_d$ 的改写 — 在 $V\times V^\vee$ 上用 $\exp$ 核做「$!$-拉回—$!$-张量—推前」，得到 Fourier 变换；它把 $\operatorname{coeff}_d$ 改写成向量丛 $E_d^\vee$ 上的限制，从而把命题 3.1.4 化到零截面的消没。

### 轨道 D — 应用与背景（3 张）

- {{card:raskin_glc/concept/geometric-satake}} — 几何 Satake 等价 — 局部 Hecke 叠 $L^+G\backslash LG/L^+G$ 上的反常层范畴与 $\operatorname{Rep}(\check G)$ 等价，$V\mapsto\mathcal{S}_V$；整体 Hecke 函子 $\mathrm{H}_V$ 用它定义。

- {{card:raskin_glc/concept/hecke-eigensheaf}} — Hecke 特征层 — 以 $\sigma$ 为特征值的 Hecke 特征层是 $\operatorname{Rep}(\check G)_{\mathrm{Ran}}$-线性函子 $\operatorname{Vect}\to\operatorname{Shv}(\operatorname{Bun}_G)$，等价于对所有 $V$ 有 $\mathrm{H}_V(\mathcal{F})\cong\mathcal{F}\boxtimes V_\sigma$；2024 年定理给出存在性、半单性与特征圈。

- {{card:raskin_glc/remark/generic-rank-convention}} — 通用秩公式中的指数 $d_i$ — 原文写通用秩为 $\prod_i d_i^{(2d_i-1)(g-1)}$，称 $d_i$ 为 $G$ 的指数。按此约定，$\mathrm{GL}_2$ 的指数为 $1,2$，公式给 $2^{3g-3}$；$\mathrm{PGL}_2$ 的指数为 $1$，公式给 $1$，都与各自已知的通用秩一致。

### 轨道 E（2 张）

- {{card:raskin_glc/concept/categorical-geometric-langlands}} — 范畴化几何 Langlands — $\mathrm{LG}:\operatorname{DMod}(\operatorname{Bun}_G)\to\operatorname{IndCoh}_{\mathrm{Nilp}}(\operatorname{LS}_{\check G})$ 是等价；粗版 $\operatorname{QCoh}$ 陈述只在尖点子范畴成立，全局需 Arinkin–Gaitsgory 的幂零修正。

- {{card:raskin_glc/concept/whittaker-coefficient}} — Whittaker 系数与几何 Casselman–Shalika — 用 $\operatorname{Bun}^{\Omega}_N\to\mathbb{A}^1$ 与 $\exp$ 层定义 $\operatorname{coeff}_D$；FGV 的几何 Casselman–Shalika 定理把它写成「先做 Hecke 作用、再取 $\operatorname{coeff}_0$」。


## Laumon Bourbaki 906 资料卡（14 张）

### 轨道 几何 Langlands（14 张）

- {{card:sy0246/concept/aut-prime-E}} — 复形 $\Aut'_E$ 的定义 — 在 $\Fib'_n(X)$（带 $s:(\Omega^1_X)^{\otimes(n-1)}\hookrightarrow\cL$ 的向量丛）上，定义 4.1 用函子 $M'^d_{n,E}$ 逐分支定义复形 $\Aut'_E$，它是定理 2.2 证明第一阶段的产物。

- {{card:sy0246/concept/betti-setting}} — Betti 三元组与 $D^b_c$ 的工作框架 — 本篇的技术底座：底域 $k=\C$、系数域 $C$ 特征 $0$ 代数闭，用解析叠上的可构造导出范畴$\Dbc(\cS)$，从而绕开 $\ell$-进情形对 $\operatorname{char} k>0$ 的额外要求。

- {{card:sy0246/concept/descent}} — 下降：由 $\Aut'_E$ 得到 $\Aut_E$ — §7 用 Euler–Poincaré 示性函数 $\chi$ 完成下降：引理 7.1（Deligne）说明 $\chi$ 在紧合前推下不变，命题 7.3 给出可表紧合态射 $\tilde f$，引理 7.4 把 $\Aut'_E$ 写成 $\tilde f_*N^d_{n,E}(\Phi)$，从而 $\chi_{\Aut'_E}$ 不依赖 $E$，再由引理 7.2 得 $\Aut_E$。

- {{card:sy0246/concept/drinfeld-langlands-correspondence}} — Drinfeld–Langlands 对应（几何 Langlands 对应） — 全篇总纲：X 上 G-丛模空间的自守侧对象应与 X 上 Ĝ-局部系统对应；G=GL(1) 是几何类域论，G=GL(n) 的主定理由 FGV 给出。

- {{card:sy0246/concept/fundamental-diagram}} — 基本图与引理 5.2 — 对 $i=0,\dots,n$ 的向量丛 $\cV_i,\cV_i^\vee$ 与开集 $\cV_i^\circ,\cV_i^{\vee\circ}$ 经 $\Gm$ 取商后构成基本图，并用 Fourier 变换递推定义 $K_{E,i}\in\Dbc(\bar\cV_i^\circ)$；引理 5.2 把它与 $M'^d_{i,E}(L_i)$ 对齐。

- {{card:sy0246/concept/gl1-aut-e}} — GL(1) 情形：几何类域论与 $\Aut_E$ — $G=\GL(1)$ 的 Drinfeld–Langlands：Abel–Jacobi 定理 1.1 与定理 1.2。秩 $1$ 局部系统 $E$ 在 $\Pic^0(X)$ 上有唯一自守对应 $\Aut_E$，且 $\phi^*\Aut_E=E$。

- {{card:sy0246/concept/hecke-operator}} — Hecke 叠、Hecke 算子与 Hecke 性质 — Hecke 对应 $\Hck_n(X)\to X\times\Fib_n(X)$ 给出算子 $H(K)=(q,p')_*p^*K[n-1]$；定义 2.1 用 $H(K)\cong E\boxtimes K$ 及 $H\circ H$ 的 $S_2$-等变性定义 Hecke 性质。

- {{card:sy0246/concept/homogeneous-fourier}} — 齐次 Fourier 变换 $\Four_{V/S}$ — $\Gm$-等变复形上的 Fourier 变换：由公式 (0.1) 定义，是导出范畴的等价、与对偶交换、关于反常 $t$-结构 $t$-正合；它是 §5 构造 $\Aut'_E$ 的主要工具（还要配合 $j_!$、$(j^\vee)^*$、$(\iota_i)_*$ 与 $\sL^d_E$）。

- {{card:sy0246/concept/main-theorem-fgv}} — 主定理（FGV）：$\Aut_E$ 的存在性 — 定理 2.2：任意秩 $n$ 不可约局部系统 $E$ 都有 $\Fib_n(X)$ 上的反常层 $\Aut_E$，在各连通分支上不可约，且相对 $E$ 有 Hecke 性质。证明分「构造 $\Aut'_E$」与「下降」两步。

- {{card:sy0246/concept/perverse-LdE}} — 反常层 $\sL^d_E$ 与中间延拓 — 在秩 $0$ 长 $d$ 凝聚层叠 $\Coh^d_0(X)$ 上，由 $\sL^d_{E,rss}=\det^*E^{(d)}$ 出发作中间延拓，得到 $\sL^d_E$；引理 3.1 说明 $E^{(d)}[d]$ 也是同一类中间延拓。

- {{card:sy0246/concept/proper-perverse}} — proper 反常层与 Radon 变换 — $P(\cV)$ 上反常层「proper」的定义 (0.2)、判据 (0.3)，以及 (0.4)：proper 性使 $\Four(j_!L)$ 仍 proper，且在 $P(\cV^\vee)$ 上化为 Radon 变换。

- {{card:sy0246/concept/vanishing-theorem}} — 消没定理（定理 6.1） — 定理 6.1（Gaitsgory）：$E$ 秩 $n$ 不可约时，对 $i=1,\dots,n-1$ 与 $d>in(2g-2)$，函子 $M^d_{i,E}$ 恒为零。它是定理 2.2 证明的核心输入；命题 6.3 与推论 6.4 是其推论。

- {{card:sy0246/concept/very-unstable}} — 非常不稳定的向量丛（引理 5.1） — 引理 5.1：当次数足够大且 $\Hom(\cL,(\Omega^1_X)^{\otimes n+1})\neq 0$ 时，$\cL$ 有非平凡直和分解 $\cL=\cL_1\oplus\cL_2$ 使 $\Ext^1(\cL_1,\cL_2)=0$。它保证 $\cC_i$ 上的 Serre 对偶消没。

- {{card:sy0246/correction/b-l-year}} — 参考文献 [B-L] 的出版年：1974 应为 1994 — 原文参考文献 [B-L] 把 LNM 1578 的出版年写成 1974；该书实为 1994 年出版。译文照录原文，此处登记勘误。


---

合计：306 张卡。
