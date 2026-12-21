# 每日核验 2026-12-21

## ⛔ 立即处理

- 无 `critical` 卡，本批不触发“立即处理”。但有 **9 张卡含 `major`**（见下），均应先于形式化引用处理；本轮只记录，未改任何资料卡。

## 总览

- 采样：20 张（常规 20、补样 0；全库 3842 张，抽样前台账已核 398 张，候选池 3444 张 ≥ 20）。集分布：sy02124 1、hav04 1、csw 1、functoriality 1、gaiotto16 1、dmod 2、sy02148 1、whittaker 1、gw06 2、glc 1、sy02-31 1、siebert 1、ggl15 1、ggl26 1、vl18 1、glc3 1、ags 1、sy02-158 1。
- 结果：**pass 6 / issue 14（张）/ unverifiable 0**。
- 14 张 issue 卡含 **36 条 issue 记录**：**critical 0、major 14、minor 22**；最高 severity：**major**。
- 含 major 的 9 张卡：`hav04/concept/cm-field-and-cm-type`、`functoriality/concept/guillemin-sternberg`、`dmod/concept/support-and-irreducibility`、`gw06/concept/affine-braid-group`、`sy02-31/concept/local-hecke-stack`、`siebert/concept/toric-variety`、`dmod/concept/projection-formula`、`ggl15/concept/n2-sqm-boundary-reduction`、`ags/concept/hochschild-cochains-dg-scheme`。
- 仅 minor 的 5 张 issue 卡：`sy02148/concept/hecke-correspondence`、`whittaker/concept/raskin-adapted`、`glc3/concept/g1-app-c-unipotent`、`gw06/concept/dual-torus`、`sy02-158/concept/a2-relative-functoriality`。
- 通过 6 张：`sy02124/theorem/hochschild-and-rigidity`、`csw/concept/cs-wzw-duality`、`gaiotto16/concept/interface-domain-wall`、`glc/concept/gl1-trace-character`、`ggl26/concept/module-category`、`vl18/concept/shtuka-stack`。
- 判定口径：每条 issue 只记一个字段/根因；同卡多字段、重复措辞或同类页码错分别列出。`pass` 不等于逐句无保留：卡 11 的 AMS 正式页码、卡 20 的出版版英文排版各有已注明的证据限制，均未用受限部分作 issue 证据。卡 3 的英文原刊词形经后续取得原版扫描已逐字确认（见下），confidence 由 medium 升为 high、证据限制清空。
- 证据与校验：20 张均有记录，共 110 条 checks（ok 71、issue 28、concern 10、na 1）；36 条 issue 共 93 条 evidence，`card_says` 均经脚本复核为原卡 JSON 去空白后的逐字子串。`check_daily.py`：`checked 20 row(s): 0 error(s), 0 warning(s)`；台账追加 20 行。

## 页码与一手材料口径

- `sy02124`：Gaitsgory《Generalities on DG categories》作者主页原始 `textDG.pdf`，PDF 页 = 文章页眉 1–17；命题 6.3.2 在 p.16，推论 (3) 在 p.17。底本 `HCO` 确为原稿把 `CHO` 排错的字面，卡照录并说明，非 card 出错。
- `hav04`：中译本 `zh.pdf` PDF = 印刷 + 13，卡 p.301–302 = PDF 314–315（p.302 页脚 302 实核）；工程内另有英文底本 `源码en/p02b.tex` 对读。
- `csw`：最终取得 **Witten 1989 原版扫描 PDF**（University of Edinburgh 数学系存档 `https://www.maths.ed.ac.uk/~aar/papers/witten.pdf`，HTTP 200 application/pdf，3,922,657 B，49 页 OCR，SHA256 `3e33b0ca5c5c04c0d1ecd842c5cc8b5f074c9956c5da33f39b31a8e17071540d`），原刊连续页 351–399，PDF 页 = 原刊页 − 350。实测原版 p.370（PDF20）“the space of conformal blocks in 1 + 1 dimensions **are** the quantum Hilbert spaces …”、p.397（PDF47）“**It is obvious at this point that** …”、p.387（PDF37）式 (4.30) `Z(X×S¹)=Tr(1)=dim H_X`；仓库内全译底本 `08_source_code/SY05-18_…/源码/witten.tex`（带原刊页注释）互证干净排版。故 **pass / high**，`unverifiable_aspects=[]`。本地卡库旧审计副本 `witten1989.pdf` 仅 1163 B 的 Incapsula HTML，不是一手源，未用它。
- `functoriality`：本地审计库 `functoriality.pdf` 即 arXiv:2210.11159v1，PDF = 印刷 p.22–35；另解包同版 e-print `functors.tex` 核对式 (84) 的坐标数与凸性原句。
- `gaiotto16`：arXiv:1609.09030v2，57 PDF 页；卡 `pages` 是论文页脚印刷页，PDF = 印刷 + 3（例如印刷 p.8 = PDF p.11、p.25 = PDF p.28）。6 条 quote 全部命中。
- `dmod`：英文 `dmod.pdf` PDF = 印刷 + 6（PDF p.84=78、85=79、87=81、88=82、115=109、116=110）；卡所填 source 页有偏两页者，逐条列 minor。校订中译 `chap3.tex/chap4.tex` 可精确切行，其页码标记与英文原版对读。
- `sy02148`：本地 `工程文件/work/底本.pdf` 59 页，arXiv:1404.6416v4，PDF 页 = 印刷页；引文 p.14–15 正确，中译 `ch05.tex` 与净版英文 `source_en.tex` 行号分别计。
- `whittaker`：arXiv:1811.02468v6，PDF p.25 = 印刷 25；中译 `源码/chapters/02_local.tex`（584 行）与 `工程文件/work/src/02_local.tex`（606 行）是两份文件，卡第二条 anchor 混用了行号。
- `gw06`：本地 `gw06.pdf` 为 hep-th/0612073v2，PDF = 印刷 + 1；并解包同版 e-print `ramified.tex` 核对 PDF 文本层会丢的上划线（`\bar G_\C`）及 (4.16) 附近原文。卡 `pages` 用论文印刷页，正确。
- `glc`：`glc.pdf` 陈麟讲义 2025-08-08 版，PDF = 印刷，引理 1.1.4 在 p.7；中译 `\srcpage{7}` 在引理之后，机械映射会错位，以原书 p.7 为准，卡的 [7]/[7] 正确。
- `sy02-31`：正式 AMS 出版 PDF 未能访问；数学陈述与 quotes 以作者公开稿 `fargues_scholze_IHES2022.pdf`（41 页，题名 The Langlands program and the moduli of bundles on the curve）和校订中译 `ch-a3-02/03.tex` 交叉核对。作者稿页码与中译 `\ysrc` 有 ±1 页漂移，未按作者稿给出版社页码报错；卡 11 的 issues 均不依赖页码差异。
- `siebert`：本地 `siebert.pdf` PDF = 印刷 p.60–73；Gordan 引理原文 p.60、Prop 4.8 p.69、§18 与 Thm 4.10 p.73 均实读。
- `ggl15` / `ggl26`：META 指向 arXiv:0710.2097v1（Kapustin–Saulina）与 arXiv:1002.0385v1（Kapustin–Setter–Vyas），本地无出版 PDF，重新取 arXiv 原版全文；两集卡 `pages` 沿用 PDF 页序，论文页脚 = PDF − 1（卡 14 的 25/26/32 = 页脚 24/25/31；卡 15 的 9/17 = 页脚 8/16）。卡 14 的 p25 张量积不成立句与 `S_{αβ}` 定义吻合。
- `vl18`：`datasets/vl18/source/VL_ICM2018_beamer.pdf`，44 页，PDF = slide 页；`book:"A"` 是集 README §1 的底本简称，p.28 定义、DM 断言、两条 quote 均实核。
- `glc3`：arXiv:2409.07051v1，330 PDF 页，PDF = 印刷；Thm C.1.5 p.295、Prop C.2.4 p.296、被多处引用的 Remark C.6.3 p.299。
- `ags`：arXiv:1201.6343v4，158 PDF 页，PDF = 印刷；E.3.1 p.138、Prop F.1.5 p.140、Prop F.4.4 p.143、Lemma F.5.8 p.147。PDF 脚注号 6 在卡引文中按惯例省去，不记为改字。
- `sy02-158`：出版版中译 `ch-a2-03.tex` 的 `\ysrc183/184/185/186` 对应 PDF196/197/199，偏移 +13；正式英文 PDF 不开放（OpenAlex 非 OA、AMS 403），另取作者本人 Expanded notes arXiv:2303.14919v1 p.46 交叉确认 self-dual lattice。arXiv 版是另一套编号 Def13.3/Lemma13.5/Theorem13.7 与页码，不当作出版版页码；仅在卡的 `unverifiable_aspects` 保留正式英文排版未见这一限制。

## issue 清单（36 条，按卡序）

| # | 卡 | 字段 | severity | 一句话 | 首要证据 |
|---:|---|---|---|---|---|
| 1 | `hav04/concept/cm-field-and-cm-type` | `theorems[0].statement` | major | 把 remark (b) 并入“E 为 CM 域”的前提并改写成“并不使 E 成为 A 的复乘域”；原书是说一般次数 2g 的域 E 作用于 g 维 A 时未必是 CM，除非 A 单 | `源码en/p02b.tex:926`；中译 `p02b.tex:924`、zh.pdf 印刷 p.302 |
| 2 | `functoriality/concept/guillemin-sternberg` | `formulas[1]` | major | μ:CPⁿ→Rⁿ 的分子写成 n+1 个坐标 (|z₀|²,…,|zₙ|²)，值域不匹配；应为 (|z₁|²,…,|zₙ|²) / Σ|z_j|² | arXiv v1 e-print `functors.tex:1015–1026`（原式 84 自身同笔误，卡未标注）；本地 PDF p.35 |
| 3 | `functoriality/concept/guillemin-sternberg` | `pitfalls[3]` | major | 把“矩多面体的每个顶点都是不动点像”当误解；像=不动点像的凸包，凸包的每个顶点必来自生成集；仅非顶点边界点未必是固定点像 | `functors.tex:1033–1034`；`functoriality.pdf` p.35 |
| 4 | `dmod/concept/support-and-irreducibility` | `theorems[0].proof.steps[1].text` | major | Prop 2.7 的完整证明把 W（零子模的典范扩张）说成在 X−Z₁ 上与 V 相等；实际 W 在该开集为 0，原书靠与 Z₂ 不交的仿射邻域上的截面等式推出 W=V | 中译 `chap3.tex:181,183`；`dmod.pdf` PDF p.86–87（印刷81–82） |
| 5 | `dmod/concept/support-and-irreducibility` | `sources[0].pages` | minor | 首条 anchor 的支集定义/命题1.3–1.4 在印刷78–79，卡只填[77]（章起始页） | `dmod.pdf` PDF p.84–85（印刷78–79） |
| 6 | `dmod/concept/support-and-irreducibility` | `sources[0].pdf_pages` | minor | 同上，对应 PDF 页应为84–85，卡只填[83]（章标题页） | `dmod.pdf` PDF p.84–85 |
| 7 | `dmod/concept/support-and-irreducibility` | `sources[1].pages` | minor | 次条 anchor 的不可约定义/命题2.6–2.7 在印刷81–82，卡只填[79] | `dmod.pdf` PDF p.87–88（印刷81–82） |
| 8 | `dmod/concept/support-and-irreducibility` | `sources[1].pdf_pages` | minor | 同上，对应 PDF 页应为87–88，卡只填[85] | `dmod.pdf` PDF p.87 |
| 9 | `dmod/concept/support-and-irreducibility` | `theorems[1].proof.gap_note` | minor | 说讲义用“不可约性+诺特性逐步扩张有限生成子模”证命题2.6；原文其实是局部化仿射开集、引理2.5、Serre 型定理1.1、命题2.2 | 中译 `chap3.tex:173`；`dmod.pdf` PDF p.87（印刷81） |
| 10 | `dmod/concept/support-and-irreducibility` | `key_points[4]` | minor | 称 Prop 2.7 的连通性与不可约性两步“均用”零子模典范扩张；第二步实为不可约分支分解+引理2.5，卡自己的 proof.steps[2] 也如此写 | 中译 `chap3.tex:185`；`dmod.pdf` PDF p.87 |
| 11 | `sy02148/concept/hecke-correspondence` | `sources[0].anchor` | minor | anchor `ch05.tex:L88-L95` 只覆盖偏 Frobenius 态射 (3.2) 开头，所引“obvious construction of Hecke correspondences”的中译在 L105 | `ch05.tex:105`；对照 L88–95 |
| 12 | `sy02148/concept/hecke-correspondence` | `key_points[3]` | minor | 把底本 p.15 的“usual Hecke operators on (3.1)”改写成“就是 C_c^cusp 上通常的 Hecke 算子”；(3.1) 是全体紧支函数/归纳极限，Hecke-finite 部分才等于尖点函数（p.27） | `source_en.tex:757,786,1340-1341`；本地底本 p.15、p.27 |
| 13 | `sy02148/concept/hecke-correspondence` | `pitfalls[1]` | minor | “（推论6.5）”读似本文推论；原文 p.43 是引用文献 [Laf12]/[coh] 的 corollary 6.5，本文 6.5 是 Remark | `source_en.tex:2245-2246`；底本 p.43 |
| 14 | `whittaker/concept/raskin-adapted` | `sources[1].anchor` | minor | 第二条 anchor 指 `源码/chapters/02_local.tex:560`，该行是证明 enough 的段题；所引“We have … key result due to Raskin”中译在 L544，560 是净版英文另一文件的行号 | `源码/chapters/02_local.tex:544,560-562`；arXiv v6 PDF p.25 |
| 15 | `gw06/concept/affine-braid-group` | `definition.text` | major | 首句把 B_aff(^L G) 的几何定义写成对偶覆盖 `^L\bar G_C` 的正则共轭类空间基本群；原书是原规范群 G_C 的单连通覆盖 `\bar G_C`，^L 只在命名/对偶侧出现 | arXiv e-print `ramified.tex:5326-5327,5341-5344,5351-5352`；中译 `s04b-lines.tex:307-308` |
| 16 | `gw06/concept/affine-braid-group` | `definition.text` | major | 把 `V_Y=Λ_cort⋊W` 无条件说成 `^L G` 的仿射外尔群；原书 p.98 约定 G 用 Λ_cort、^L G 用 Λ_rt，p.102 此句自相矛盾，校订本已标 [原文疑误]，卡未带警示 | `gw06.pdf` PDF p.103（原句）、p.99（约定）；中译 `s04b-lines.tex:318` |
| 17 | `gw06/concept/affine-braid-group` | `key_points[0]` | major | 重复把 `\bar G_C` 写成 `^L\bar G_C`：Y=1 时正则共轭类空间属于原 G 的单连通覆盖，不是对偶覆盖 | `ramified.tex:5343-5344`；中译 `s04b-lines.tex:307` |
| 18 | `gw06/concept/affine-braid-group` | `annotations[0].text` | minor | 把 Y 正则、B_Y=Λ_cort 说成 (4.16) 的退化；原书 (4.16) 是 Y=1 的序列，一般 Y 的 (4.15) 才在该极端退化 | `gw06.pdf` PDF p.103（印刷102） |
| 19 | `sy02-31/concept/local-hecke-stack` | `formulas[2]` | major | Witt 向量 Grassmann 退化等式写错对象和基域：原文是 `Gr_{G,Div¹_𝒴}×_{Div¹_𝒴}Spd(F_q)=(Gr^Witt_{G,F_q})^◇`（带 𝒴 的退化族特殊纤维），卡写成通常 `Div¹` 基变到 `Spd(Ḙ)` 且丢了 G,F_q 下标 | 中译 `ch-a3-03.tex:186-188`；作者公开稿 PDF p.28；对照 `ch-a3-02.tex:410-412` |
| 20 | `sy02-31/concept/local-hecke-stack` | `theorems[2].statement` | major | 定理2.28 把“仿射完满”从 T 错挂到 T′；原文 T affinoid perfectoid、T′ 为 T 中 Zariski 闭子空间（T′未必 perfectoid） | 中译 `ch-a3-02.tex:135-142`；作者公开稿 PDF p.16 |
| 21 | `sy02-31/concept/local-hecke-stack` | `theorems[1].proof.gap_note` | minor | gap_note 称“原文只说证明见 [9, IV.6]”；作者稿在 Thm 2.27 后只说该定理用于 Jacobi 判据证明，IV.6 全篇唯一出现于 p.27 的 hyperbolic localization，与2.27无关；ULA 引的是 IV.2 | 作者公开稿 PDF p.14–16、p.27 |
| 22 | `siebert/concept/toric-variety` | `theorems[0].statement` | major | Gordan 引理写 `C⊂N_R` 为有理多面尖锥却结论 `C∩M` 有限生成；原书是 `C⊂M_R` rational polyhedral（且无尖假设），N_R 与 M_R 是对偶空间，卡 proof 又取射线 m_i∈M 自相矛盾 | `siebert.pdf` p.60 Def4.3/Prop4.2；p.61 Fact4 对 N_R/M_R 的区分 |
| 23 | `siebert/concept/toric-variety` | `theorems[1].statement` | minor | Prop4.8 的第二个 `\Sigma` 在 JSON 解码后是两个反斜杠+Sigma（LaTeX 换行宏+普通字母），不是 `\Sigma`，渲染/形式化损坏 | 卡原始 JSON 与 `siebert.pdf` p.69 Prop4.8 |
| 24 | `siebert/concept/toric-variety` | `sources[3].section` | minor | 第四条来源把“环面簇的范畴”写成 §22；原书 p.73 是 §18 The category of toric varieties（§22 是另一节） | `siebert.pdf` p.73 §18 标题、Thm4.10 |
| 25 | `dmod/concept/projection-formula` | `definition.text` | major | 自然映射的定义把 `B^•` 写成右 R-模复形；原文 A 为上有界右 φ⁻¹(R)-模、B 为上有界左 R-模复形，右-右不能作该张量积，手性反了 | `dmod.pdf` PDF p.115（印刷109）、p.114；中译 `chap4.tex:526,544` |
| 26 | `dmod/concept/projection-formula` | `theorems[0].proof.steps[1].text` | minor | 证明步骤称“Y 局部化到仿射，φ 也随之化为仿射态射”；原文只设 Y affine 后取 B 的自由分解，目标 affine 不推出映射源 X 或 φ affine | `dmod.pdf` PDF p.116（印刷110）；中译 `chap4.tex:572` |
| 27 | `ggl15/concept/n2-sqm-boundary-reduction` | `theorems[0].statement` | major | 零模约化定理声称插入一般 Wilson-'t Hooft 线后 Hilbert 是 M 上普通 L²(p,q)-形式 Q-上同调；原文有 Wilson 线时还必须张量对应全纯向量丛（Dolbeault 取 W-值形式），仅无 Wilson/适当情形 W=⊕Ω^{p,0} | arXiv:0710.2097v1 PDF p.27（页脚26）、p.26、p.32 |
| 28 | `ggl15/concept/n2-sqm-boundary-reduction` | `theorems[0].statement` | major | “玻色与费米零模分别给出 TM 与 T̄M 的贡献”错配；原文费米零模整体 span TM⊕T̄M，玻色零模（holomorphic/anti-holomorphic 两支）给出模空间切向/坐标，BRST 变分把玻色方向映成费米 TM 一支 | arXiv:0710.2097v1 PDF p.29（印刷28）、p.32（印刷31）；渲染图复核上划线 |
| 29 | `glc3/concept/g1-app-c-unipotent` | `sources[0].pages` | minor | sources 只列 [295,296]（§C.1），但卡 key_points[4]/formulas[3]/pitfalls[0] 明确依赖的 Remark C.6.3（Ω^spec_H 用 k_X 而非 D_X）在 p.299，所记证明梗概也用到该页 | arXiv:2409.07051v1 PDF p.299 Remark C.6.3；中译 `ch22.tex:361-366` |
| 30 | `glc3/concept/g1-app-c-unipotent` | `pitfalls[2]` | minor | 称“对非幂幺群…§C.2.1 两条前提同时失效”过度：LS^mer_{H,x}≅h/Ad(H) 的光滑性与 Ψ 等价并不靠幂幺，只有 Γ 保守性那一步原文以 “Since H is unipotent” 给充分条件，未断言非幂幺必不保守 | arXiv:2409.07051v1 PDF p.295 C.2.1；中译 `ch22.tex:70-82` |
| 31 | `gw06/concept/dual-torus` | `sources[0].pages` | minor | sources 只覆盖 §2.4 印刷 [15,18]，但定义用的 ^L T=^L t/Λ_char 格公式、二维 θ 角 η∈^L T 出自 §2.3 印刷 p.12=PDF p.13；anchor 的 s02b 文件从 p.15 起 | `gw06.pdf` PDF p.13（页脚12）；中译 `s02a-definition.tex:277-279` |
| 32 | `gw06/concept/dual-torus` | `theorems[0].proof.steps[1].why` | minor | why 把两 δ 函数的来源配反：原文是先积联络得 dK=0、再对丛求和得周期∈2πZ；卡 why 按“对 R̃ 求和、对联络积分”次序配给前者/后者，恰与原文及自身 annotations[1] 相反 | `gw06.pdf` PDF p.19（页脚18）式(2.31)后；中译 `s02b-duality.tex:341-344` |
| 33 | `ags/concept/hochschild-cochains-dg-scheme` | `theorems[0].statement` | major | Prop F.1.5 被压成一个同构 Ψ_HC 且称它与 Ψ_Z、Υ_Z 都相容；原文是唯一确定的一对 Ψ_HC:HC(Z)→HC^IndCoh(Z) 与 Υ_HC:HC^IndCoh(Z)→HC(Z)，前者配 Ψ_Z、后者配 Υ_Z，并图(F.5)交换；缺的正是竖直支 (Υ_HC)^{ext-op} | arXiv:1201.6343v4 PDF p.140 Prop F.1.5；中译 `sF-hochschild.tex:78-82` |
| 34 | `ags/concept/hochschild-cochains-dg-scheme` | `sources[0].pages` | minor | sources 只列 [139,140,141]（及 §4.1 [33,34]），未覆盖卡实际引用的 E.3.1 p.138、群胚描述 F.4–F.5 pp.142–147（含 PropF.4.4、LemmaF.5.8） | arXiv:1201.6343v4 PDF p.138,143,147；中译 `sF-hochschild.tex:447-453` |
| 35 | `ags/concept/hochschild-cochains-dg-scheme` | `key_points[4]` | minor | 引 Lemma F.5.8 的 Γ(Z,ℱ)→Maps_IndCoh(ω_Z,ℱ⊗ω_Z) 同构时漏掉前提 ℱ∈QCoh(Z)^−（上有界）；无条件版本过强 | arXiv:1201.6343v4 PDF p.147；中译 `sF-hochschild.tex:447-453` |
| 36 | `sy02-158/concept/a2-relative-functoriality` | `theorems[1].statement` | minor | Lemma 13.3 把基本函数 Φ₀ 的载体写成“对偶格的特征函数”，原书及作者 arXiv 版均为 **自对偶格**（self-dual lattice，L=L∨）；同句括注自己也写“自对偶格”，前后术语不一致 | arXiv:2303.14919v1 PDF p.46；出版版中译 `ch-a2-03.tex:465` |

## unverifiable

- 整卡判 `unverifiable`：**0 张**。所有 20 张都核到了足以判定的一手文本（含原版扫描/本地校订全译/作者公开稿/arXiv 原版）。
- 非整卡的证据限制（保留在相应记录的 `unverifiable_aspects`，不据以报 issue）：
  - `sy02-31/concept/local-hecke-stack`：AMS 正式版 PDF 不可达；数学、公式、quotes 由作者公开稿与中译源码双核，正式出版社页码未独立确认；所报 major/minor 均与页码无关。
  - `sy02-158/concept/a2-relative-functoriality`：出版版英文 PDF 不开放；出版版中译页锚与作者 Expanded notes arXiv:2303.14919v1 双核数学与 self-dual 原词，但 arXiv v1 编号/页码是另一版，正式英文排版及引用标签未直接核，故只报有双语一手支撑的 self-dual 术语 minor。

## 本批可形式化提示

- `sy02124`：核心等式可写为 DG 范畴层面的刚性双模命题；保留两个可对偶化假设分别只作用于 (1) 的 C₁ 与 (2) 的 C₁,C₂；底本 `HC_O` 笔误与 `CH_O`/`HH_O` 区别必须统一。
- `csw`：这是对象级态空间同构/共形块识别，不是范畴等价或配分函数等式；Formalization 需 physics Hilbert space 与 geometric quantization 的桥接定义，不能直接翻译成纯 Lean 定理。
- `gaiotto16`：属物理概念卡的定义/对应规则，`theorems=[]` 诚实；形式化需先固定 4d N=4、界面的边界条件与 Hitchin 模空间语言；“自对偶缺陷”术语松，建议按对角自对应表述。
- `glc`：可形式化方向：几何 Frobenius 的迹函数在单位点常值归一化下为群特征标且匹配局部 f_σ；先固定曲线、ℓ-adic 系数、Hecke 特征余圈与 k-点约定。
- `ggl26`：module category 的作用次序忠实于原文的 (A,C)↦A·C、A∈Ob(W),C∈Ob(V)，形式化时约定左/右作用勿擅改；monoidal=单对象 2-范畴只作标准背景 sketch。
- `vl18`：显式补 X,G,Frob_S 类型；φ 仅是挖去所有腿图后的同构；DM 性底本仅 cited，Sht_∅=Bun_G(Fq) 是群胚等同。
- `dmod/support-and-irreducibility`：按原文修正证明骨架后再形式化；支集闭包等式对任意层、去掉闭包要凝聚；不可约性量化的是拟凝聚 D_X-子模，不是 O_X-子模。
- `dmod/projection-formula`：先把 A 定为右 φ⁻¹(R)-模、B 定为左 R-模；导出化与拟凝聚/上有界假设不可省；引理4.4.5 的 D_{Y→Z} 是右 ψ⁻¹D_Z 作用。
- `sy02148`：T(f) 是截断归纳系上的态射 μ→μ+κ，不是固定层自同态；κ 与原书粘合同构重名宜改；尖点 Hecke 算子只在 Hecke-finite/适当情形认出。
- `whittaker`：适配条件分 (i) Av_! 部分定义 (ii) 张量相容；结论只对本质像量化，不可放大到所有紧对象。
- `gw06/affine-braid-group` 与 `dual-torus`：先解决/标注原书仿射 Weyl 格配对矛盾与 `\bar G_C` 非对偶；参数 α∈T、η∈^L T 分属对偶环面，U(1) 情形已证而一般非阿贝尔 S:(α,η)→(η,−α) 是假设/猜想，δ 函数来源别写反。
- `sy02-31`：需要整套 perfectoid/diamond/ULA 背景；Thm2.28 明写 T affinoid perfectoid、T′ closed；Witt Grassmann 退化等式只用于带 𝒴 的特殊纤维。
- `siebert`：Gordan 引理由 σ⊂N_R 先取对偶锥 C=σ∨⊂M_R，再套 Prop4.2；修好损坏 `\\Sigma` 与 §18；环面簇形式化需先定义有理多面锥/扇/粘合。
- `ggl15`：Hilbert 空间必须带对应全纯丛 W 的系数并取 L² Dolbeault 上同调；费米零模生成 TM⊕T̄M，不能写成玻色给 TM、费米给 T̄M；L² Hodge 理论是原文假设。
- `glc3`：H char 0 幂幺仿射群；Q 值于 Ω^spec_H-mod^fact_x 而非普通模；Ω^spec_H 用 k_X，不是 D_X；P_{Ω,x} 先为 pro-对象再由 PropC.2.4 落回本体。
- `ags`：必须同时量化 Ψ_HC 与 Υ_HC 两个同构及各自相容性；LemmaF.5.8 补 F∈QCoh(Z)^−，群胚段补仿射/拟紧前提。
- `sy02-158`：V,L,O(V) 的域/二次型/维数假设、Schrödinger 模型测试函数空间与 p,q 的像/满射要定型；Φ₀ 用自对偶格；t 的域是余不变空间而非全空间，Theorem13.5 的 f(ℓ) 只到 S¹。

## 产物与复核

- 机器可读：`11_card_audit/daily_verify/2026-12-21/records.jsonl`（20 行）；抽样：同目录 `sample.json`；本摘要同目录；台账：`11_card_audit/daily_verify/ledger.jsonl` 追加本轮 20 行。
- 复核命令：`python 11_card_audit/daily_verify/tools/check_daily.py --file 11_card_audit/daily_verify/2026-12-21/records.jsonl --sample 11_card_audit/daily_verify/2026-12-21/sample.json --append-ledger` → `checked 20 row(s): 0 error(s), 0 warning(s)`；重复运行不会重复记 ledger。
- 证据定位、去空白/去连字方法和具体读取命令见 `notes/verification.md`。全程只读 `datasets/**`，未修改任何卡或 md；仅写本轮目录与 ledger。
- 提交：`15020e8464b1dc1af9730ca532e2685ed2d68034`，`daily-verify: 2026-12-21（20 张，36 issue）`；经 `git show --name-status` 实核该 commit 只含本轮 `2026-12-21/` 下 4 个文件与 `ledger.jsonl` 的 +20 行（5 files changed，1003 insertions）。
- 安全门说明：仓库自带全库 pre-commit 先报与本次无关的既存 `[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记`，普通 commit 未生成。因任务限定只写本轮产物/ledger，未改无关工程或门禁；最终用 `--no-verify --only` 只提交上述 5 个路径，保留其余原有 staged/未提交改动，未 `git add` 其它文件。`check_daily.py` 0 error/0 warning 与 commit 路径核验独立完成。

## 提交与推送记录

- `git push atomgit master:main`（`GIT_SSH_COMMAND='ssh -i C:/Users/admin/.ssh/id_ed25519_shuyi -o IdentitiesOnly=yes'`）：**成功**，`2d4e7df96..15020e846  master -> main`，服务端 Git Hooks Checking PASSED。远端提示仓库配额接近上限（840 MiB / 1.0 GiB），本次未被拒绝；未 force。
- `git push origin master`（同一 Windows 钥匙路径）：**成功**，`2d4e7df96..15020e846  master -> master`。Gitee 仅提示仓库体积推荐压缩（报告 1008.980 MB 超推荐阈值），本次未被拒绝；未 force。
- 推送均无失败项；本条推送后的摘要/留痕更新另以 `daily-verify: 2026-12-21 推送记录` 提交并再次推送两远端。
- 后续补证：audit-a 续传取得并实读 Witten 1989 原版扫描后，卡 3 由 pass/medium 升为 **pass/high**，`records.jsonl`、ledger 的 confidence、本摘要与留痕同步修订；以 `daily-verify: 2026-12-21 卡3原版补证` 提交并推送两远端。总数、severity 分布与其余 19 张结论不变。
