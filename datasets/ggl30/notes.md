# 30 · Mirković–Vilonen：仿射 Grassmannian 上的反常层与 Langlands 对偶

## 书目与版本

| 项 | 内容 |
|---|---|
| 标题 | Perverse sheaves on affine Grassmannians and Langlands duality |
| 作者 | Ivan Mirković, Kari Vilonen |
| arXiv | math/9911050v1，1999-11-09，12 页；abs 页无 journal-ref |
| 期刊版 | Math. Res. Lett. **7** (2000), no. 1, 13–24 |
| DOI / MR / Zbl | 10.4310/MRL.2000.v7.n1.a2 / MR1748284 / Zbl 0987.14015 |
| 机构库 | Brandeis 机构库，handle 20.500.14394/34872；PDF p001 是封面（handle 页） |
| 页序 | 正文从 PDF p002 开始，p002 页脚为印刷页 1 ⇒ **PDF 页 = 印刷页 + 1** |
| 前身 | alg-geom/9703010（1997-03-09，10 页），标题作 “Perverse Sheaves on Loop Grassmannians and Langlands Duality” |
| 详细版 | math/0401222，*Ann. of Math.* **166** (2007) 95–143 |

版本关系：math/9911050 的摘要自述它是 alg-geom/9703010 的 expanded version，细节与任意交换环上的推广留待另文；math/0401222 就是那篇长文（geometric Satake、任意交换环系数、对偶群的分裂形式）。本文 12 页，§1–§7 非常紧凑，多处只给证明 outline：Thm 2.7 的证明指到 Remark 4.11，Prop 5.2 只给论证梗概，§6 的既约性论证也只给要点。因此本包把“原文陈述”和“标准补证”分开标注，推导卡里凡属补证的步骤 provenance 记 B。

## 一句话内容

仿射 Grassmannian 上 G(O)-等变反常层的卷积张量范畴，配上 Drinfeld 的交换约束，经整体上同调的权分解（Theorem 4.4）证明纤维函子正合，从而用 Tannakian 形式重构出 Langlands 对偶群；同一套论证把系数推广到任意交换环，并在有限域上退回经典 Satake 同构。

## 章节地图

| PDF 页 | 印刷页 | 内容 |
|---|---|---|
| p002 | 1 | §1 Introduction：主定理预告、与 Ginzburg 的区别、各节分工 |
| p003 | 2 | §2 仿射 Grassmannian、G(O)-轨道、反常层范畴、卷积图 (2.2) |
| p004 | 3 | §2 分层半小/小映射 (2.4)(2.5)、Lemma 2.6、Theorem 2.7、结合约束 |
| p005 | 4 | §3 整体 Grassmannian、整体卷积 (3.3)–(3.7) |
| p006 | 5 | §3 整体卷积 (3.9)、图 (3.10)、Lemma 3.11 |
| p007 | 6 | §3 交换约束 (3.12)、Remark 3.13；§4 纤维函子与 (4.1)(4.2) |
| p008 | 7 | §4 Prop 4.3、Theorem 4.4、Corollary 4.5、(4.6)(4.7) |
| p009 | 8 | §4 (4.8)、Remark 4.9–4.11；§5 单位、对偶 (5.1)、Tannakian |
| p010 | 9 | §5 Prop 5.1/5.2、V_λ 对应、(5.3)(5.4) |
| p011 | 10 | §6 任意交换环、P^{proj}、Prop 6.1、Theorem 6.2、Conjecture 6.3 |
| p012 | 11 | §7 经典 Satake、Theorem 7.1、(7.2)、Remark 7.3、参考文献 |

## 核心结果

1. **Theorem 2.7 + Lemma 2.6**：乘法映射 m 关于轨道分层是分层半小映射，故两个反常层的卷积仍是反常层；三重重卷积给出结合约束。
2. **Lemma 3.11 + (3.12)**：把卷积整体化到 X=A¹ 的 Grassmannian 上，在 U=X²−Δ 上交换两个因子，再 specialize 到对角线，得到交换约束 A1∗A2≅A2∗A1。
3. **Theorem 4.4**：对 A∈P，H^k_c(S_ν,A)=0（k≠2ht(ν)），且 H^*≅⊕_ν H^{2ht(ν)}_c(S_ν,−)；Corollary 4.5 得 H^* 正合。
4. **Prop 5.1/5.2**：P≅Rep(Ǧ)，且 Ǧ≅^L G；于是得到几何 Satake 等价。
5. **(5.3)/(5.4)**：V_λ=H^*(G,V_λ)=⊕_ν k[Irr(S_ν∩G_λ)]，MV 圈给出典范基。
6. **Theorem 6.2**：任意交换环 k 上 Ǧ≅^L G_k；新点是 Ǧ 的既约性。
7. **Theorem 7.1 + (7.2)**：有限域上 P≅Rep(^L G_{\bar Q_ℓ})，取 Grothendieck 群得球 Hecke 代数同构，即经典 Satake。

## 核对与勘误

### 外部来源

| # | 来源 | 定位 | 核对内容 | 结论 |
|---|---|---|---|---|
| 1 | arXiv abs | https://arxiv.org/abs/math/9911050 | 标题、作者、1999-11-09、12 页、摘要自述 expanded version of alg-geom/9703010 | 与 PDF 封面/正文一致 |
| 2 | zbMATH / Scopus / AMS 书目 | Zbl 0987.14015；DOI 10.4310/MRL.2000.v7.n1.a2；MR1748284 | 期刊卷页 Math. Res. Lett. 7 (2000) 13–24 | 三处一致；arXiv abs 页确无 journal-ref |
| 3 | Ginzburg, alg-geom/9511007 | https://arxiv.org/abs/alg-geom/9511007 | 用 loop group 上反常层张量范畴内在构造 ^L G 的有限维表示 | 独立先例；本篇 §5 明确借用其部分论证 |
| 4 | Mirković–Vilonen, math/0401222 | https://arxiv.org/abs/math/0401222 | geometric Satake、任意交换环系数、对偶群分裂形式 | 本篇自述的“细节另文”即此长文 |
| 5 | Zhu, arXiv:1603.05593 | Thm 5.3.9 与 MV 圈定义（§5.3） | 权分解的次数 (2ρ,λ)、纯维数 (ρ,λ+μ)、k[Irr(S_λ∩Gr_{≤μ})] 基 | 独立复述本篇 Thm 4.4 与 (5.3)/(5.4)，次数与维数完全对应 |
| 6 | nLab | https://ncatlab.org/nlab/show/geometric+Satake+equivalence | DMod(Gr_G)^{L^+G}≃Rep(^L G)；交换约束是 additional data | 支撑 §3 把交换约束当额外结构的做法 |

补充：nLab 的 `affine+Grassmannian` 页把 Gr_G 定义为 (E,β)（D_R 上 G-torsor 加 D_R^* 上平凡化），与 (3.1) 的函子定义一致；`geometric+Satake+correspondence` 是 404，正确页名是 `geometric+Satake+equivalence`。

### 五项外部校正动作回填

1. **主定理陈述与符号**：Theorem 4.4 的 S_ν=N(K)·ν、ht(ν)=⟨ν,ρ⟩、k≠2ht(ν) 的消灭，经 p008 页面图与 Zhu Thm 5.3.9(2) 双向核对，一致。唯一问题是 §1 把它引作 “Theorem 4.3”，见 E1。
2. **关键公式的系数/符号/指数**：(5.3) 的 shift 2ht(λ+ν)、(4.6a/b) 的 ±ht(ν+λ)、(4.12) 的 ht(λ+μ+ν) 均经页面图逐字核对。与 Zhu 的写法对照：Zhu 用 (2ρ,λ) 与 (ρ,λ+μ)，因 ht(ν)=⟨ν,ρ⟩，本篇的 2ht(ν) 即 ⟨ν,2ρ⟩，两套记号一致。
3. **命题编号与交叉引用**：全文交叉引用逐条核对。§1 的 “Theorem 4.3” 是唯一不一致处（E1）；Remark 4.11 确实承担 Thm 2.7 的证明；Lemma 3.11a 确实引用 Lemma 2.6；§6 引 §5 的 Tannakian 论证也一致。
4. **数值/维数一致性**：dim G_λ=2ht(λ)（λ 支配）；dim(S_ν∩G_λ)=ht(ν+λ)≤2ht(ν)（λ≼ν）；(4.7) 的单边消灭与 (4.8) 的等式互相配套；(4.12) 的上界在 λ=μ=0、ν=0 时取等。未见数值矛盾。
5. **记号前后是否同义**：V_λ 在 §5 同时指不可约表示与 IC 层（p010 明写 V_λ=H^*(G,V_λ)），需按上下文区分；T_ν 是 \bar N(K)-轨道，不是环面 T 的轨道；Ǧ 是 Tannakian 重构所得的仿射群概形，Prop 5.2 才证它同构于 ^L G。三处均非笔误，但都是读时的陷阱，已写进相应卡片的 pitfalls。

### 勘误

| 序 | 位置 | 原写法 | 订正 | 依据1 | 依据2 | 置信度 | 影响卡片 | 状态 |
|---|---|---|---|---|---|---|---|---|
| E1 | p.2 §1 | Theorem 4.3 | Theorem 4.4 | p.8 的权分解定理编号为 4.4；p.8 的 4.3 是 Proposition 4.3（H^* 为张量函子），全文无 Theorem 4.3 | - | low | ggl30/concept/weight-decomposition | open |
| E2 | p.10 §5 | the the group algebra | the group algebra | 同句只需一个定冠词；同页“the group algebra of the dual group”单数出现 | - | low | - | open |
| E3 | p.11 §6 | subcatgeory | subcategory | 同页后文“the subcategory of even objects”拼写正确；标准拼写 | - | low | - | open |
| E4 | p.12 §7 | Grothendick / Groethendieck / isomophism | Grothendieck / Grothendieck / isomorphism | 同页“Taking Grothendieck groups”拼写正确，与前文不一致；标准拼写 | - | low | - | open |

E1 只按“内部不自洽”判 low：不能排除 §1 沿用了前身 alg-geom/9703010 的旧编号，但本稿内部确实找不到 Theorem 4.3，故按本稿订正为 4.4，并在 weight-decomposition 卡加 `corrections: [{"id":"E1",...}]`。E2–E4 是纯文字问题，不改数学，也不影响任何卡片。

### 未入 errata 的文本问题

- **p.007 (3.12) 的 i^0→i^* 未标 shift**：第一行用 i^0，第二行改写成 i^*，但同页 Remark 3.13 明写 i^0=i^*[−1]；第二行没有显式写出 [−1]。这可能是排版简写（把 shift 隐含在等号里），不足以判为笔误，故不入 errata；读 (3.12) 时应按 i^0=i^*[−1] 自行核对次数。相关提示已写进 `commutativity-constraint` 与 `commutativity-from-global-family` 的 pitfalls。
- **p.10 Prop 5.2 证明中的脱句**：原文作 “...of the same size as the the group algebra of the dual group. have certain non-trivial self extensions of objects and this can easily be ruled out (this argument is due to Soergel).” 第二句缺主语/条件从句，无法从上下文唯一补全。它不影响 Prop 5.2 的陈述，本包只在卡片的 gap_note 里注明“原文此处有脱句，论证按 Soergel 论证的通行版本理解”，不单列 errata（没有两处独立出处可依据）。
- **p.008 的 `k̸ = 2 ht(ν)`**：页面图确认是 `k ≠ 2ht(ν)` 的排版，不是笔误。
- **p.010 的 V_λ 同名**：表示与 IC 层共用 V_λ，原文如此；卡片用“表示 V_λ / 层 V_λ”区分。
- **拼写**：除 E2–E4 外，§7 还有 “Grothendick”“isomophism” 等，已并入 E4 一行，不重复计数。

### 外部证据文件

`external/` 下仅存核对用材料，不进发布仓：`p004.png`、`p006.png`、`p007.png`、`p008.png`、`p009.png`、`p010.png`（200 dpi 页面图），`zhu_1603.05593.html`（Zhu 一文的 HTML 抓取）。

## 与库内旧卡的关系

术语撞名沿旧卡定名，不另造新译名：

- 仿射 Grassmannian：旧卡 `bzg/concept/affine-grassmannian`、`ggl15/concept/affine-grassmannian-schubert`；本包用 `ggl30/concept/affine-grassmannian`，related 不强行跨包（lint 只允许包内）。
- 几何 Satake：旧卡 `bzg/concept/geometric-satake`、`grassmann/concept/geometric-satake-correspondence`；本包不单列 geometric-satake 卡，相关内容拆进 weight-decomposition 与 tannakian-dual-group。
- 反常层：旧卡 `satake17/concept/perverse-sheaf`；本包用“反常层”统一 perverse sheaf。
- Langlands 对偶群：旧卡 `bdh/concept/langlands-dual`、`bzg/concept/dual-group`；本包用 `ggl30/concept/tannakian-dual-group`。
- 卷积：旧卡 `grassmann/concept/local-convolution-grassmannian`；本包用 `ggl30/concept/convolution-product`。
- 经典 Satake：`goresky04/concept/satake-parameter` 的别名「Satake 同构」指 Satake 参数化，与本篇的球 Hecke 代数同构不是同一概念；本包别名改用「球 Hecke 代数同构」以免混淆。
- 另外两处撞名是同一概念的合法复用：本包 `ggl30/concept/affine-grassmannian` 的别名 `affine Grassmannian Gr_G` 与 `ggl15/concept/affine-grassmannian-schubert` 同名，按旧卡定名，不另造译名。

## 遗留与不确定

1. §1 的 “Theorem 4.3” 是否只是前身论文的旧编号残留，无法从本稿内部判定；按 E1 订正为 4.4，置信度 low。
2. Prop 5.2 证明中脱句的原始条件无法唯一恢复；卡片只按 Soergel 论证的通行版本给 sketch，未把补全内容写成 A 类事实。
3. §4 把 G 分成 G+∪G− 以得到 Z/2-分次，原文只说按轨道维数奇偶分；这一步与 Beilinson–Drinfeld 的交换约束微调之间的一一对应，本包只按原文陈述，未展开验证。

### 术语与撞名处理

`term_index.py check` 初检 1 处、复检又暴露 1 处：`affine-grassmannian` 的 alias「affine Grassmannian Gr_G」与 ggl15 的 `affine-grassmannian-schubert` 卡同名；「仿射格拉斯曼流形」又与 `grassmann` 集合同名。本包讲的是 G(K)/G(O) 的 ind-概形与 G(O)-轨道分层（不是 Schubert 胞腔/Hecke 对应），故标题改为「仿射 Grassmannian 的 ind-概形结构与轨道分层」，aliases 改为「affine Grassmannian (ind-scheme)」「仿射 Grassmannian（ind-概形）」「仿射格拉斯曼流形（ind-概形）」，id 与内容不动。复检 0 撞名。
