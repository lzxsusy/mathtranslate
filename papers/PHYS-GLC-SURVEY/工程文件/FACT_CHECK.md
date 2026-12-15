# 独立审校清单（reviewer 按此逐项报告）

> 只报告，不改稿。每条 issue 给：ID｜severity（blocker/major/minor）｜章节+原文引用｜问题｜源依据（简称 §/p. 或外部 URL）｜建议改法。

## A. 全局

- [ ] 每个数学/物理关键判断是否标明类型：数学定理 / 物理推导 / 猜想。KW06、W08、W15、G16、GW21 的物理论证不得写成已证数学定理。
- [ ] 是否误称「物理证明了 GLC」「2024 证明验证了 KW 的物理推导」。
- [ ] 引用简称是否都在 SOURCES.md / PAGE_RULES.md；是否误用 SCH26/BZ26/旧编号。
- [ ] 页码是否符合 PAGE_RULES：KW06=PDF−1（1–230）、W08=PDF、F09=PDF、W09N=PDF、W09-6D=PDF、K08QGL=PDF−1（0–17）、GW08B=PDF−1、W15=PDF−2（1–77）、G16=PDF−3（1–54）、GW21=PDF−1（1–111）、G21=PDF−1（1–32）、K10=PDF、GW08SD=PDF−1、W07=PDF、KSV10=PDF−1。
- [ ] 是否有抄袭：与 `datasets/encyclopedia/pages/geometric-langlands.md`、`kapustin-witten.md`、各译本正文的 40 字以上连续重合。
- [ ] 图版是否 36 张（glp-01 至 glp-36）都被正确引用；图注是否与图内容一致；是否把 Kienzle 讲义称 W21。
- [ ] 2024 前后文献状态是否过时；2024 证明范围是否准确（char 0、处处非分歧、全局；de Rham/Betti/étale；char p 部分；ramified 未证；数域不适用）。
- [ ] 文风是否不是逐篇摘要拼贴；每章是否有「结论先行—推导—边界—易错点」。

## B. 分章高风险点

### §1–§3（W1）
- [ ] Atiyah 1977 只是口头提示（据 Witten 2021 追述），不是 GNO 或 Atiyah 的已发表定理；W21 第 1 章有原话。
- [ ] GNO 1977（Goddard–Nuyts–Olive）与 Montonen–Olive 1977 的先后/内容；1979 Osborn 才指出 N=4 的理论满足对偶所需性质（不要把 1977 年猜想直接写成 N=4）。
- [ ] GNO 对偶群 = Langlands 对偶群的对应关系正确；列举对偶群表准确（SU(N)↔PSU(N)，Sp(k)↔SO(2k+1)，SO(2k)↔SO(2k)/?，E8 自对偶，G2/F4 对偶；非单边 n_g 取 2/3）。
- [ ] τ 公式、S/T 变换、n_g 作用、全局形式（SU(N) vs PSU(N)）准确；S-对偶的地位（物理对偶、string/BPS 证据，非数学定理）。
- [ ] KW06 六个主要想法与两个 gap（仅非分歧；未阐明 2d CFT）逐条正确。
- [ ] GL twist 的构造（三种 twist；第三种的 spin(4) 嵌入；两个标量超荷 Q_l,Q_r；t∈CP^1）；「部分拓扑场论」的注记是否出现。
- [ ] Ψ 公式、特殊值（t=±i→Ψ=∞ 与 τ 无关；t=±1→Re τ；|t|=1→实；弱耦合 t→±1；逆式）无误；Ψ 不是 τ；S 对 Ψ 的 Möbius 作用正确。
- [ ] Ψ=∞/0 与 A/B-模型、复结构 I/J/K 的对应；是否误写成同一复结构的 A/B 模型。

### §4–§5（W2）
- [ ] 紧化设置 M=Σ×C；Hitchin 方程三种写法；场 φ 是 ad(E)⊗K_C 的 1-形式（不是标量）。
- [ ] 模空间复维 (2g−2)dim G；超凯勒 I/J/K 与基本群；非阿贝尔 Hodge；G 是紧群/复化约定。
- [ ] Hitchin 纤维化基维数、一般纤维复环面、完全可积；谱曲线；$M_H \simeq T^*Bun_G$ 仅开集/启发式，不是等同；奇点/非紧。
- [ ] S-对偶在二维给出 B_J(M_H(G)) ≅ A_K(M_H(^LG))（或源中形式）；再复合 I 回 J；不要把镜像说成数学定理；Hitchin 纤维对偶是数学事实，SYZ/HMS 是物理/猜想。
- [ ] 术语「同调镜像对称」「SYZ」使用是否准确；不要夸大为已证。

### §6（W3）
- [ ] A/B-膜定义；I/J/K 下的类型；实际出现的类型与不可能的类型；W15 的膜范畴说明。
- [ ] Wilson（按 G 表示）与 't Hooft（按 ^LG 表示/磁荷）分类；S-对偶交换；线算子折叠为边界条件。
- [ ] 本征膜定义 $X_p B\simeq B\otimes V_p$；本征值是向量空间/局部系，不是标量。
- [ ] 电本征膜住在 M_H(^LG,C)（零维/平坦 ^LG 丛）；磁本征膜住在 M_H(G,C)（F 型/B,A,A，Hitchin 纤维上的平坦线丛）；不要写反。
- [ ] KW06 膜类型冲突：采用 F=(B,A,A)、c.c.=(A,B,A)；并明确原文 p.77/p.184/p.198 的冲突（据 EXTERNAL §4.1）。
- [ ] 't Hooft 算子与 Hecke 修改/仿射 Grassmannian 的对应；U(N) 例子；非分歧限制与 CFT gap。

### §7–§8（W4）
- [ ] c.c. 膜类型 (A,B,A)、支撑/线丛/曲率；开弦代数与 D-模；F09 §5.3 的“未严格化” caveat；Nadler–Zaslow 替代路线。
- [ ] 几何 Langlands 猜想等价式方向：DMod(Bun_G) ≃ IndCoh_Nilp(LocSys_{^LG})；de Rham/Betti 区分；Nilp 条件；Bun 是叠。
- [ ] Hecke 特征层是点层/摩天层的像；不是整个范畴等价；不要把「每个局部系统 → 特征层」等同于完整定理。
- [ ] U(1) 例中 Pic/Jac 的维数（复维 g/实维 2g）、平坦 C* 局部系统、几何类域论；不要混淆 Bun_{G_m} 的叠自同构。
- [ ] W15 的直接验证是否准确；W15 不假设 S-对偶；W09N 的主 SL(2)/Nahm 只作接口。
- [ ] 不要把 c.c. 膜路线说成 2024 证明的路线。

### §9–§10（W5）
- [ ] 量子 Langlands 的物理参数（K08：纯虚数、与 Planck 常数倒数相关）；Ψ 与 q 的区分；不要写未核公式。
- [ ] W09-6D 的六维起源：T^2 紧化、SL(2,Z)、轴子/复结构；这是物理图像，不是证明。
- [ ] GW08B/GW08SD/G16 边界条件与 S-对偶；G16 的 GL 对象；不夸大为定理。
- [ ] GW21 自我定位为「gauge-theoretic interpretation」；Hilbert 空间/算子图像；不是 2024 证明；期刊版 2024。
- [ ] 2024 证明：GLC I–V arXiv 号/主题；char 0 全局非分歧；de Rham/Betti/étale；char p 部分（p 足够大、LocSys'）；ramified 未证；数域不适用；2025–2026 修订状态；证明不依赖物理。
- [ ] 是否把 G21/GW21 的猜想写成定理；是否处理 EFK 猜想/正定性等未决。
- [ ] 2024–2026 新物理文献：GT24/GW21b/AFO25 等只作有标注的补充，不混同。

### §11 + 附录 A–C（W6）
- [ ] W07 wild ramification 的年份/arXiv/pages；驯顺/野分歧的数学/物理定义（单极点 vs 高阶极点/非正则奇点）。
- [ ] Nahm 极点、Bogomolny 方程、主 SL(2)、't Hooft 算符；W09N 的准确贡献。
- [ ] KSV10（曲面算子，1002.0385）题名/年份/页规则；不要与 KS07 混淆。
- [ ] 纽结/Khovanov（Witten 2011/2012）与 GL 的关系是平行物理方向，不是 GL 证明。
- [ ] T11 的正确书目 (1111.0691v3, 2013)；不要写 2024/2408.13879。
- [ ] 年表日期与术语表准确性；「几何 Langlands」等拼写。

### 附录 D–F（W7）
- [ ] 路径存在；`sources.tsv` 条目数 35；图版 36；作者署名与 hash；不要虚构「作者未知」。
- [ ] 不用 `sch26` 旧简称而不给对照；最终参考文献完整、与正文引用一致。
- [ ] F 的审校记录/未解决项与 lead 实际记录一致。

## C. 外部核验重点（scout 已核）
- GLC I v3 2025-09-30、GLC V v3 2026-01-16；GW21 v4/期刊 2024；G21 v2/期刊 2024；W15 v3/期刊 2018；K08 无期刊。
- 2024 证明的数学来源为 Scholze 1252、Ben-Zvi 2026、GLC I–V 摘要；不要用新闻稿。
