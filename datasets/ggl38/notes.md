# 第 38 篇 · 规范理论与朗兰兹对偶（Bourbaki 讨论班 no 1010）

- 作者：Edward Frenkel（Berkeley），Séminaire Bourbaki no 1010（2008–2009）
- arXiv:0906.2747v1（2009-06-15），32 页；期刊版见 Astérisque 332 (2010)（XREF 记录，未直接核对原刊）
- 卡片：9 张概念卡 + 3 张推导卡，见 `cards/concepts/`、`cards/derivations/`

## 0. 页码约定

PDF 页 = 印刷页：p001 为篇首页（无页脚），p002 起页脚为 1010–NN，NN 即 PDF 页号。卡片 `sources[].pages` 与 `anchor`、下文的「p.N」都用这个页码；式号一律用原文编号。

## 1. 一句话

本稿把几何朗兰兹对应（Hecke 特征层的范畴化版本）解释为四维 N=4 超 Yang–Mills 的 S-对偶：扭化后紧化在 Σ×X 上，S-对偶变成 Hitchin 模空间 M_H(G) 与 M_H(^LG) 的镜像对称；Wilson 函子对应 Hecke 函子，'t Hooft 算子对应分歧与内窥的边界条件，于是 Langlands 对偶与电磁对偶被放进「Weil 大图」的同一张表里。

## 2. 文章骨架

| 节 | PDF 页 | 一句话 |
|---|---|---|
| 0 引言 | 1–3 | 从 U(1) 电磁对偶到 Montonen–Olive S-对偶 (0.1)，与 Langlands 对偶并置；2004 年 IAS 会议与 [KW] |
| 1 Langlands 纲领及其三种风味 | 3–6 | Weil 大图三栏；对偶群由根数据对换；自守表示与 L-函数；GL_n 的 Drinfeld/Lafforgue 定理 |
| 2 几何 Langlands 对应 | 6–9 | 无分歧情形：平坦 ^LG-丛 E ↔ Bun_G 上 Hecke 特征 D-模 F_E；GL_1、GL_n 的例子 |
| 3 范畴化 | 9–11 | 猜想 (3.1)：Loc_{^LG} 上 O-模导出范畴 ↔ Bun_G 上 D-模导出范畴；Wilson 函子 (3.2) 与相容性 (3.3) |
| 4 进入物理 | 11–14 | N=4 SYM；S-对偶 (4.1)；扭化 Q=uQ_l+vQ_r 与 t=v/u、(4.2)；M_4=Σ×X 紧化 |
| 5 Hitchin 模空间的镜像对称 | 14–22 | 紧化得到靶 M_H(G) 的二维 σ-模型；对偶 Hitchin 纤维化 (5.1)；A/B-膜；HMS (5.2)；(5.4) |
| 5.1 对偶 Hitchin 纤维化 | 15–17 | B=⊕H⁰(X,K^{d_i})、d_i=指数+1；一般纤维 T-对偶；SYZ；[HMS] |
| 5.2 膜 | 17–19 | B-膜=Coh，A-膜含 Fukaya；三角 (5.3)；Loc 与 Y 的差别 |
| 5.3 零膜与 't Hooft 算子 | 19–20 | A_cc 的自同态给出微分算子层；'t Hooft 算子是 4D 圈算子的二维影子；零膜 ↔ (F_b,∇_E) |
| 5.4 分歧 | 20–22 | 驯/野分歧；曲面算子；M_H(G,x) 与参数 (α,β,γ) |
| 6 更一般的膜 | 22–29 | 几何内窥、分数膜、一般边界条件、DG 栈、六维解释 |
| 6.1 内窥的例子 | 22–23 | ^LG=PGL_2、O_2=Z_2⋉C^×、Rep(Z_2) 的两个不可约对象；对偶 Hitchin 纤维的两个分支 |
| 6.2 分数膜 | 23–25 | (6.1)/(6.2)；只有 B_+⊕B_- 是本征膜；分数 Hecke 性质；F_1,F_2 |
| 6.3 更一般的边界条件 | 25–29 | BPS 方程 (6.3)；Nahm 极点与 Arthur SL_2；常层与平凡表示；增强模空间 \tilde M_H 为 DG 栈 |
| 参考文献 | 29–32 | [KW]、[FW]、[GW1]、[GW2]、[HT]、[Wi4]、[Wi5] 等 |

## 3. 主命题清单

| 编号 | 位置 | 命题 |
|---|---|---|
| S1 | p.4 | Langlands 对偶群由根数据对换得到：(X^*,X_*,\Delta,\Delta^\vee) ↦ (X_*,X^*,\Delta^\vee,\Delta)；表列 GL_n↔GL_n、SL_n↔PGL_n、Sp_{2n}↔SO_{2n+1}、E8↔E8 |
| S2 | p.8 (2.4) | 无分歧几何 Langlands 对应：平坦 ^LG-丛 E=(E,\nabla) ↔ Bun_G 上带 Hecke 特征性的 D-模 F_E |
| S3 | p.9 | 猜想：任意平坦 ^LG-丛 E 存在非零 F_E；E 不可约时 F_E 在各连通分支上不可约、唯一，且 holonomic、有正则奇点 |
| S4 | p.10 (3.1) | 谱分解猜想：Loc_{^LG} 上 O-模导出范畴 ≃ Bun_G 上 D-模导出范畴，O_E ↦ F_E（[FW] §10 的 Z_2-gerbe 修正见脚注 7） |
| S5 | p.11 (3.2)–(3.3) | Wilson 函子 W_V(F)=V_T⊗p^*F；与 Hecke 函子相容：\mathcal C(W_V(F))≃H_V(\mathcal C(F))；由 W_V(O_E)=V_E⊠O_E 推出 F_E 的 Hecke 特征性 |
| S6 | p.12 (4.1) | S-对偶：(G_c,τ)↔(^LG_c,−1/(n_gτ))，n_g 为花边数（单边 1、B_n/C_n/F_4 为 2、G_2 为 3）；另有 τ→τ+1 |
| S7 | p.14 (4.2) | 扭化参数 t=v/u 在 S-对偶下变为 (τ/|τ|)t |
| S8 | p.14 | 取 M_4=Σ×X 并把 X 变小，4D 拓扑规范理论约化为 Σ 上靶为 M_H(G) 的二维拓扑 σ-模型 |
| S9 | p.14 | S-对偶（对特定 τ、t）变成 M_H(G) 与 M_H(^LG) 的镜像对称；边界条件→膜，膜范畴等价=HMS |
| S10 | p.16 (5.1) | 对偶 Hitchin 纤维化：M_H(G) 与 M_H(^LG) 双纤维化到同一底 B；一般纤维是互相 T-对偶的环面（SYZ）；d_i=指数+1 |
| S11 | p.18 (5.2)–(5.3) | HMS：Y(^LG) 上 B-膜 ↔ M_H(G) 上 A-膜；三角：两侧膜范畴与 Bun_G 上 D-模范畴；(5.4) 由 A_cc 给出函子 A↦Hom(A_cc,A) |
| S12 | p.19–20 | 't Hooft 算子是 4D 't Hooft 圈算子的二维影子；S-对偶交换 't Hooft 与 Wilson；零膜 O_E ↔ (F_b,∇_E)，∇_E 为平坦酉线丛 |
| S13 | p.21 | 一阶极点（正则奇点）对应驯分歧、高阶对应野分歧；[GW1] 用支撑在 Σ×x 的曲面算子实现驯分歧，得到 M_H(G,x)，参数 (α,β,γ) |
| S14 | p.22–23 | 几何内窥：^LG=PGL_2，O_2=Z_2⋉C^×；约化到 O_2 的平坦丛给轨形点，Rep(Z_2) 有两个不可约对象；对偶 Hitchin 纤维有两个分支 |
| S15 | p.24 (6.1)–(6.2) | W_x·B_±=(B_∓⊗U_E|_x)⊕(B_±⊗det U_E|_x)：单膜非本征，只有 B_+⊕B_- 是；镜像侧 A_1⊕A_2 是 't Hooft 本征膜；F_1,F_2 满足分数 Hecke 性质 |
| S16 | p.26–28 | 一般边界条件由 BPS 方程 (6.3) 描述；Neumann 的 S-对偶对应 σ 在边界的极点与 Nahm 方程（Arthur SL_2）；常层 C 是 Hecke 特征层，H^•(P^{n−1}) 给出分级；增强模空间为 DG 栈（ghost number 2） |

## 4. 与库内已译文献的接口

| 库内篇 | 接口点 | 差别 |
|---|---|---|
| 01（KW06，hep-th/0604151） | 全篇骨架：S-对偶↔几何 Langlands、M_H(G) 与 Y(^LG) 的镜像、A_cc、(3.1)(5.2)(5.4) | 本篇是综述，省略 KW06 的推导与谱序列；KW06 §11.2 的 D_{K^{1/2}} 正是本篇脚注 11 的依据 |
| 02（Gukov–Witten，hep-th/0612073） | §5.4 曲面算子实现驯分歧；M_H(G,x) 与参数 (α,β,γ) | 本篇只复述结论，不构造曲面算子；02 有完整规范场论推导 |
| 06（Witten，0802.0999） | 镜像对称、Hitchin 方程与 Langlands 的进一步联系；(5.2) 的 HMS 陈述 | 本篇未展开 opers 侧；06 把镜像与 Hitchin 系统的对偶纤维联系得更细 |
| 11（Witten，1009.6032） | 无直接引用；A-膜的量子化视角 | 时间上晚于本篇（2009），只能作 §5.2 A-膜定义的背景对照 |
| 16（FW，0710.5939） | §6 内窥与分数膜的来源；A_cc 的 K^{1/2} 表述（E1 二证） | 本篇 (6.2)、分数 Hecke 性质与 E1 的读法都取自 16；16 有 F_q 上的验证 |
| 23（Gaiotto–Witten，1106.4789） | 无直接引用（晚于本篇）；纽结不变量 | 本篇 §6.3 讨论的是 [GaW1] 0804.2902 的 Neumann 边界条件与 Nahm 极点，不是 23 |
| 28（Beilinson–Drinfeld） | Hecke 特征层的范畴化与 opers；本篇引 [BD] 说明 (2.1)(2.2) 的形式化 | 本篇未给 BD 的全局 nilpotent 变体与量子化细节 |
| 36（Frenkel，hep-th/0512172） | 几何 Langlands 的 CFT 起源；即本篇的 [F2] | 本篇 §2 的表述与 36 的 §4.4 同源，但更简略 |

## 核对与勘误

### 外部来源

| 来源 | 定位 | 核了什么 | 结论 |
|---|---|---|---|
| KW06（hep-th/0604151） | §11.2，印刷 p.184、p.196 | A_cc 的自同态 = Bun_G 上作用在 K^{1/2} 的 D-模；D-模构造在 Bun_G | 支持 E1，本篇正文的 M_H(G) 是笔误 |
| KW06 | §3.5，印刷 p.36（3.13） | S-对偶把 t 送到 ±tτ/\|τ\|，符号依赖 S 的提升，且 Ψ 在 t→−t 下不变 | (4.2) 与之一致（差 ±，可吸收），不判错 |
| FW（0710.5939） | §2–§3（库内 16 的译本 s02-duality.tex） | 分数膜 B_± ↔ A_1,A_2；A_cc 沿 Y 层化得到 K_Y^{1/2} 上微分算子层 | 支持 (6.1)(6.2) 与 E1 的 Bun_G 读法 |
| Hausel–Thaddeus（Invent. Math. 153 (2003)） | 定理 3.7 | 对偶 Hitchin 纤维的维数与 T-对偶（SYZ）构造 | 支持 (5.1) 与 p.17 的 T-对偶断言 |
| Gukov–Witten（0804.1561） | §2–§3 | 曲面算子与 M_H(G,x)、参数 (α,β,γ) | 支持 §5.4（p.21）的复述 |
| Witten（0905.2720） | §2–§4 | 六维 (0,2) 理论在 Σ×X 上紧化给出 Hitchin 镜像 | 支持 p.29 的六维解释 |
| Ngô（0801.0446） | 引言、§1 | 内窥自同构群与 Hitchin 纤维分支的对偶 | 支持 p.25 的「π_0(P_b) 与自同构群对偶」 |

### 勘误

- **E1（high，已订正）**：p.19 正文写「the corresponding sheaf of rings Hom(A_cc, A_cc) is nothing but the sheaf of differential operators on M_H(G)」，但同页脚注 11 明说这些算子作用在 **Bun_G** 的典范线丛平方根上；KW06 §11.2（p.184、p.196）与 FW §2 都支持 Bun_G（严格说是 Bun_G 的稳定部分 M）。这是本篇内部自相矛盾加一处外部独立出处，判 high；卡片 `ggl38/concept/a-brane-to-d-module` 按 Bun_G 写并记 corrections。
- **E2（medium，存疑）**：p.8 Hecke 特征层定义句「…(or with “eigenvalue” E) is we have a collection of isomorphisms」应为「if we have」；纯语法，不影响数学，无独立第二出处，记 open。
- **E3（medium，存疑）**：p.24「an eigenbrane of the ’t Hoof operators」应为「’t Hooft」；本篇他处与 KW06 全文都拼作 ’t Hooft，属排版笔误。
- **E4（medium，存疑）**：p.19「the rank of this local systems」应为「these local systems」。
- **E5（medium，存疑）**：p.21「with a connections」应为「with a connection」。

### XREF 五项动作回填

| 编号 | 动作 | 核了什么 | 结论 |
|---|---|---|---|
| 1 | 主定理陈述与符号 | (3.1)(5.2)(5.4) 与 KW06 §11.2、Witten 0802.0999 §2 对照；M_H(G) vs M(G,C) 的写法 | 同一对象两种写法；A-膜→D-模方向一致，无需改卡 |
| 2 | 关键公式系数/符号 | (4.1) 的 n_g、(4.2) 的 τ/\|τ\|、(6.1)(6.2) 的表示分解；对照 KW06 (3.13)(3.54) | n_g 两处一致；(4.2) 的符号只差 ±，可被 t~−t 吸收，不判错 |
| 3 | 命题编号交叉引用 | 正文引用 (2.3)(3.1)(5.2) 处回查原文 | (2.3) 在 p.8、(3.1) 在 p.10、(5.2) 在 p.18，均指向正确条目 |
| 4 | 数值/维数一致性 | dim M_H(G)=2 dim Bun_G；d_i=指数+1；一般纤维维数 ℓ 与 [HT] 定理 3.7 对照 | 维数与次数一致；无改卡 |
| 5 | 记号前后定义 | M_H(G) 与 Y(G)（p.15）；Loc_{^LG} 与 Y(^LG)（p.18） | p.15 明确 Y(G) 是复结构 J 的写法，全文一致；唯一例外是 E1，已订正 |

## 6. 不懂 / 存疑

1. (5.3) 三角里 Loc_{^LG} 与 Y(^LG) 的差别：原文只说「为简化」就把 Loc 当成 Y 处理（p.18），D-模在奇异点、非约化自同构处的行为没交代。
2. 猜想 (3.1) 的 Z_2-gerbe（脚注 7）与 p.19 选 K_X^{1/2} 的平凡化，是不是同一个 twist？原文未说明。
3. 增强模空间 \tilde M_H(G) 的 DG 栈构造（p.28）只引 [LafV]，ghost number 2 从哪来没展开。
4. 分数膜的导出范畴（p.23 脚注 12）说「更复杂」，但没给定义；(6.2) 在导出范畴里是否仍成立，不明。
5. p.19 明说「this argument has not yet been made mathematically rigorous」，4D 't Hooft 算子与 2D 零膜的对应还只是物理推导。
6. p.20 的零膜对应 (F_b,∇_E) 只要求 ∇_E 平坦酉，一般 b-纤维（非紧）上是否也如此，未讨论。
7. 期刊版 Astérisque 332 (2010) 与 arXiv v1 的差异未核；本篇所有判断都基于 arXiv v1。
8. 「lacing number」的中译未定：KW 译本保留英文，本表暂作「花边数（保留 lacing number）」，待术语表统一。

## 7. 术语与译名

- 以 `terms.tsv` 为准；「Langlands dual group=朗兰兹对偶群」「Hecke eigensheaf=Hecke 特征层」「Wilson functor=Wilson 函子」「't Hooft operator='t Hooft 算子」「fractional brane=分数膜」「endoscopy=内窥」「ramification=分歧」沿用库内旧卡译名。
- 撞名处理（term_index 共报 3 处，均以限定词区分，不删卡、不重复造卡）：
  - 「canonical coisotropic brane」旧卡 `gaiotto16/concept/canonical-coisotropic-brane` 已收；本篇卡只做 (5.4) 的函子，故别名限定为「coisotropic brane to D-module functor」，中文名仍用「典范余各向同性膜」。
  - 「categorical geometric Langlands」旧卡 `raskin_glc/concept/categorical-geometric-langlands` 已收；本篇卡讲 (3.1) 的谱分解形式，故别名限定为「spectral decomposition of derived category」。
  - 「A-brane to D-module functor」旧卡 `gw06/concept/b-model-category` 已用作别名；本篇卡标题改为「从 A-膜到 D-模：典范余各向同性膜」，别名限定为「A-brane to D-module via A_cc」，避免与 gw06 的 B-模型范畴卡重复。
- 「lacing number」暂保留英文（花边数），与 KW 译本一致；「enhanced moduli space」作「增强模空间」，指 \tilde M_H(G) 的 DG 栈版本。
