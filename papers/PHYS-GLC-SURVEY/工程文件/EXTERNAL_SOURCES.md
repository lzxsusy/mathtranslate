# 外部文献核验档案（EXTERNAL SOURCES）

工程：PHYS-GLC-SURVEY　｜　核验：scout　｜　访问日期：**2026-12-15**　｜　状态：**初版**（后续可补细节，但不改动已核结论）

## 0. 使用纪律与可信等级

- 本文件只记录我在 2026-12-15 实际打开并核到的内容；**不把网页摘要当原始论文证据**。凡写「核到」都说明核的是 arXiv abstract、arXiv/期刊 PDF 正文，还是会议/作者页面。
- 等级：**A**＝官方 arXiv/期刊（含正式 DOI、会议论文集）；**B**＝作者主页、会议/演讲官方页、机构页；**C**＝其他（nLab、百科、新闻、博客）——本档案主要用 A/B，C 只在明确标注时作线索。
- 每节「可校对」列的是建议用于回查本文哪一章、哪类断言；不是本文已有正文，正文尚未写。章号按 `PLAN.md` §2（§1–§11、附录 D/F）。
- 页数陷阱总览：arXiv 页数与期刊页数常不同，**不得把 arXiv 页数当期刊页码**。详见 §4。

## 0.1 先给 lead 的结论摘要

1. **Kapustin 的量子几何 Langlands 文章真实标题带 "A Note on"**：`A Note on Quantum Geometric Langlands Duality, Gauge Theory, and Quantization of the Moduli Space of Flat Connections`，arXiv:0811.3264，2008-11-20 v1，18 pages；不是 2007 年，也未检索到期刊正式发表信息。原先的任务标题少了 "A Note on" 且年份易误。
2. **2024 年证明的准确范围（据 Scholze 2026 与 Ben-Zvi 2026）**：特征 0、处处非分歧、全局、范畴化几何 Langlands 猜想已证，且 de Rham、Betti、étale 三种设定均成立（Scholze, Thm 2.11）；特征 p 只有**部分**结果（p 大于依赖 G 的常数，某个开闭子集 \(\mathrm{LocSys}'\)；\(\mathrm{SL}_n\) 已知 \(\mathrm{LocSys}'=\mathrm{LocSys}\)），见 GR 2025。**全局分歧情形未证；数域情形不适用**（Scholze §1 Remark 1.9 明确说数域第一步就断裂）。不要把「证明」写成「全部 Langlands」。
3. **39 页手绘讲义已查到公开署名：Elliot Kienzle**（当时 UMD 学生，现 UC Berkeley 博士生）。依据是他个人站点的演讲条目（题目、Apr 2021、UMD RIT in geometry and physics, Spring 2021、视频链接、同一 PDF 文件链接），以及 PDF 元数据完全一致；不是猜图风。详见 §3。**该 PDF 在本次工作过程中从 `工程文件/` 消失（应是 lead 重组目录），所以我没能在最后一步对仓库副本重算 hash。**
4. **KW06 的 \((A,B,A)\)/\((B,A,A)\) 确有版本内部冲突，且 v1–v3 都在**：v3 印刷页 p.77 说 S 把 \((A,B,A)\) 送到「同型」，但同节 Table 2 实际给出 \((A,B,A)\to(A,A,B)\)；p.125 说磁本征膜/F 型膜为 \((B,A,A)\)，p.184 又说磁本征膜为 \((A,B,A)\)，p.198 又说 F 型膜为 \((A,B,A)\)。见 §4.1 的逐页定位。**不要按简介或讲义图直接写膜类型，必须注明采用哪一处并指出原文冲突。**
5. **KW06 页数**：arXiv 评论仍写 "225 pp"，但 v3 PDF 实际 231 页（印刷页码到 230）；v1 226 页（印刷到 225），v2/v3 231 页；期刊版 236 页。引用页码必须锁定版本。已核。
6. **2024 证明五篇的最终篇在 2026 年仍有修订**（GLC V v3，2026-01-16；I v3，2025-09-30）；**Gaiotto 2021 解析 GL 文章 v2 在 2024-10-25 修订并正式发表于 JHEP 12 (2024) 139**；**Witten 2021 解析 GL 文章 2022 年 v3 新增附录、v4 小改，2024 年发表于 Ann. Henri Poincaré 25 (2024) 557–671**。这些都是「2021 年文章不是终稿」的证据。
7. **Witten 2021 INI 演讲**：题目、2021-09-23 16:30–17:30、OOEW02、摘要、视频均已核到；**「54 张幻灯片」在 INI 演讲页/短信媒体页未找到可下载 slides，未能独立确认**。列为不可核实事项。

---

## 1. 核心原始文献（2006–2016）

访问日期均 2026-12-15。表中「可校对」只列章节号+建议核对点。

| 简称 | 链接 | 核验结果（版本/日期/页数/期刊） | 可校对（章/断言） | 等级 |
|---|---|---|---|---|
| **KW06** | https://arxiv.org/abs/hep-th/0604151 ；期刊 https://doi.org/10.4310/CNTP.2007.v1.n1.a1 | v1 2006-04-21；v2 2006-12-15；**v3 2007-01-16**。Comments 写 "225 pp; further clarifications"（v3 实际 PDF 231 页，见 §4）。期刊：Commun. Num. Theor. Phys. **1 (2007) 1–236**。无 arXiv erratum/replacement 提示。 | §1（六条主要想法、非分歧/二维 CFT 两个 gap、物理推导定位）；§2（τ、S/T、\(n_g\)）；§3（GL twist、t、Ψ）；§4–§6（Hitchin、S-对偶↔镜像、膜/线算子/本征膜）；§7.1（D-模/c.c. 膜接口）；§11 接口。**膜类型必须并用 §5.6、Table 2、§12，且指出 p.77/125/184/198 冲突。** | A |
| **W08** | https://arxiv.org/abs/0802.0999 ；期刊章节 https://doi.org/10.1093/acprof:oso/9780199534920.003.0007 | v1 2008-02-07，15 pp，仅 v1；期刊为 *The Many Facets of Geometry: A Tribute to Nigel Hitchin*（OUP, 2010）第 VII 章，**pp. 113–128**（16 pp）。未找到 erratum。 | §2/§3（边界条件、规范理论/拓扑场论的地位）；§5（镜像对称的拓扑表述、Hitchin 方程、stack/奇点 caveat）；§6（膜）。**不要以 arXiv 15 页引 OUP 页码。** | A |
| **F09** | https://arxiv.org/abs/0906.2747 ；正式版 http://www.numdam.org/item?id=AST_2010__332__369_0 | v1 2009-06-15，32 pp；Bourbaki 报告（2009-06-13），Séminaire Bourbaki **exp. 1010**，Astérisque **332 (2010), pp. 369–403**（Numdam PDF 共 36 页，正文 35 页）。公开文本未发现 "Erratum/Note added"；章节结构（6 节）一致。 | §1（Weil 三栏、几何 GL 中心断言）；§5（镜像三角的物理图像）；§7（膜/线算子）。**可校对「物理启发不是数学证明」；注意 arXiv 32 页 vs 出版 35 页。** | A |
| **W09N** | https://arxiv.org/abs/0905.4795 ；期刊 https://doi.org/10.1017/S0308210509000882 | v1 2009-05-29；**v2 2009-11-06**，37 pp；期刊 Proc. Roy. Soc. Edinburgh A **140 (2010) 857–895**（39 pp）；CERN-TH-PH/2009-071。内容基于 Atiyah 80 演讲（2009-04）。 | §8/§11（Nahm 极点、Bogomolny 方程、主 SL(2) 的作用、U(1)/SU(2) 计算）。**arXiv 37 页 ≠ 期刊 39 页。** | A |
| **W09six** | https://arxiv.org/abs/0905.2720 ；期刊章节 https://doi.org/10.1090/crmp/050/23 | v1 2009-05-17，30 pp；期刊 *A Celebration of the Mathematical Legacy of Raoul Bott*, CRM Proc. Lect. Notes **50 (2010), pp. 281–310**（30 pp），AMS。 | §9（6d (2,0) 起源、边界条件、复曲面类比）；§10 背景。 | A |
| **K08** | https://arxiv.org/abs/0811.3264 | **正确标题：A Note on Quantum Geometric Langlands Duality, Gauge Theory, and Quantization of the Moduli Space of Flat Connections**；v1 2008-11-20，18 pages，仅 v1；未检索到期刊 ref/DOI。 | §9（量子 GL 的纯虚量子参数、Planck 常数、ramified 版本）。**修正任务原题名/年份；不要把 18 页预印本当已发表论文。** | A |
| **GW08a** | https://arxiv.org/abs/0804.2902 ；期刊 https://doi.org/10.1007/s10955-009-9687-3 | v1 2008-04-17；v2 2008-07-16，88 pp；期刊 J. Statist. Phys. **135 (2009) 789–855**（67 pp）。 | §9（半 BPS 边界条件、Nahm 方程模空间、电-磁对偶预备）；§11（Nahm 数据）。 | A |
| **GW08b** | https://arxiv.org/abs/0807.3720 ；期刊 https://doi.org/10.4310/ATMP.2009.v13.n3.a5 | v1 2008-07-23，170 pp，仅 v1；期刊 Adv. Theor. Math. Phys. **13 (2009) 721–896**（176 pp）。 | §9（S-对偶对边界条件的作用、与三维镜对称的关系）；§6 膜范畴背景。**arXiv 170 页 ≠ 期刊 176 页。** | A |
| **W15** | https://arxiv.org/abs/1506.04293 ；期刊 https://doi.org/10.1016/j.aim.2017.06.021 | v1 2015-06-13；v2 2016-11-28；**v3 2017-07-28**，79 pp。Comments 明确：v2 minor corrections，v3 更详细描述 electric eigenbrane。期刊 Adv. Math. **327 (2018) 624–707**（84 pp）。 | §4/§5（Hitchin 纤维化与电本征膜直接验证）；§6（A-膜为何是本征膜、't Hooft 作用）；§7（D-模/量子化接口）；§8（"more on" 文章定位）。**v1 与 v3 有作者补充，应引 v3 或期刊版。** | A |
| **G16** | https://arxiv.org/abs/1609.09030 ；期刊 https://doi.org/10.1090/pspum/098/01721 | v1 2016-09-28；v2 2016-11-08，54 pages；期刊 Proc. Symp. Pure Math. **98 (2018) 139–180**（42 pp）。 | §9（从 S-对偶的半 BPS 边界条件得到 GL 对偶对象）；§11（分歧/边界条件接口，仅到原文范围）。 | A |
| **K10** | https://arxiv.org/abs/1004.2307 ；期刊 https://doi.org/10.1142/9789814324359_0133 | v1 2010-04-14；v2 2010-04-22，22 pages；ICM 2010 Proceedings, **pp. 2021–2043**。 | §6.1（2d TQFT 的边界条件范畴、高阶范畴视角）；§7（几何 GL 的范畴化接口）。**只作补充，不展开高阶范畴。** | A |

**补充书目说明**

- F09 的 Bourbaki 编号是 **1010**（不是 1003）；Astérisque 332 页码 369–403，已从 Numdam 首页与正文页眉核对。
- W08 所在书为 OUP 的 *The Many Facets of Geometry: A Tribute to Nigel Hitchin*（eds. Garcia-Prada, Bourguignon, Salamon），章节 pp. 113–128；**不是 arXiv 15 页的页码**。
- K08 在 INSPIRE 上也没有 journal ref；不要把它写成 2009/2010 年已发表论文。
- 以上期刊 DOI 与页码通过 INSPIRE API/Crossref 及出版社 DOI 交叉核对；**未逐字比对 arXiv 与期刊正文**（除 F09 已下载出版 PDF 查看结构外），见 §5。

## 2. 2020–2026 新进展与综述（只列实际打开核实的）

| 简称 | 链接 | 核验结果（版本/日期/页数/期刊） | 可校对（章/断言） | 等级 |
|---|---|---|---|---|
| **GW21** | https://arxiv.org/abs/2107.01732 ；期刊 https://doi.org/10.1007/s00023-022-01225-6 | v1 2021-07-04；v2 2021-08-09；**v3 2022-07-22**（新增附录，更完整论述为何经典 Hitchin Hamiltonians 可量子化）；**v4 2022-08-22**（minor corrections），111 pp；期刊 Ann. Henri Poincaré **25 (2024) 557–671**（115 pp）。 | §10（解析几何 Langlands 的规范论解释）、§9（Hitchin Hamiltonians/Hecke 算子作为 Hilbert 空间上的算子）。**引用时须注明 v4/期刊页，不能把 v1 当最终版。** | A |
| **G21** | https://arxiv.org/abs/2110.02255 ；期刊 https://doi.org/10.1007/JHEP12(2024)139 | v1 2021-10-05；**v2 2024-10-25（minor edits）**，30 pp；期刊 JHEP **12 (2024) 139**。 | §10（genus zero 的 chiral algebra/vertex algebra 构造、"multiplication kernels"与 Gaudin Hamiltonians 接口）。**证明 2021 年预印本在 2024 年仍在修订。** | A |
| **GW21b** | https://arxiv.org/abs/2107.12251 | v1 2021-07-26；v2 2021-08-09（small corrections），101 pp。题目 *Probing Quantization Via Branes*。 | §9/§10（膜量子化与几何量子化的关系；2021 analytic/quantum 路线的 Gaiotto–Witten 后续，虽非 GL 专文）。**可校对「Gaiotto–Witten 2021 后有后续」——有，但主题是 brane quantization。** | A |
| **GT24** | https://arxiv.org/abs/2402.00494 ；期刊 https://doi.org/10.21468/SciPostPhys.18.4.144 | v1 2024-02-01，88 pp；期刊 SciPost Phys. **18, 144 (2025)**。题目 *Quantum Analytic Langlands Correspondence*。 | §9/§10（解析 GL 的一参数形变；H3+ WZNW 配分函数作为球向量波函数；Verlinde 线算子、skein algebra；作者自述与 S-对偶/N=4 的关系）。**内容属「猜想/构造」，不得写成定理。** | A |
| **AFO25** | https://arxiv.org/abs/2510.20948 | v1 2025-10-23，13 pp；ICBS 2025 Proceedings（to appear）。题目 *Two-parameter Langlands Correspondence*。 | §9/§10（量子/parameters 变形 Langlands、deformed W-algebra 与量子仿射代数、6d little string、非单边推广猜想）。**是 2025 年综述，属 proposal/survey，不是证明。** | A |
| **GLC I** | https://arxiv.org/abs/2405.03599 | v1 2024-05-06；v2 2024-09-11；**v3 2025-09-30**，43 pp；作者 Gaitsgory–Raskin。题目 *Proof of the geometric Langlands conjecture I: construction of the functor*。摘要：在特征 0（de Rham 与 Betti）构造 automorphic→spectral 方向的 Langlands 函子，证明多种形式等价。 | §10（2024 证明的范围、构造的函子、de Rham/Betti/受限/非受限/tempered 变体等价）；§8（Witten 计算与数学证明的逻辑独立）。 | A |
| **GLC II** | https://arxiv.org/abs/2405.03648 | v1 2024-05-06；v2 2024-05-23；v3 2024-09-11，448 pp；作者 Arinkin–Beraldo–Campbell–Chen–Færgeman–Gaitsgory–Lin–Raskin–Rozenblyum。 | §10（Kac–Moody localization、critical level FLE；技术细节本文不做，只用于定位）。 | A |
| **GLC III** | https://arxiv.org/abs/2409.07051 | v1 2024-09-11，330 pp；作者 Campbell–Chen–Færgeman–Gaitsgory–Lin–Raskin–Rozenblyum。 | §10（与 parabolic induction/Eisenstein series 的兼容性）。 | A |
| **GLC IV** | https://arxiv.org/abs/2409.08670 | v1 2024-09-13，64 pp；作者 Arinkin–Beraldo–Chen–Færgeman–Gaitsgory–Lin–Raskin–Rozenblyum。摘要：deduce GLC for GL_n、classical groups，ambidexterity。 | §10（对 GL_n/经典群的推进、ambidexterity）。 | A |
| **GLC V** | https://arxiv.org/abs/2409.09856 | v1 2024-09-15；v2 2025-09-30；**v3 2026-01-16**，62 pp；Gaitsgory–Raskin。题目 *...V: the multiplicity one theorem*。摘要：证明 GLC，重数一（唯一到张量向量空间）。 | §10（最终篇、重数一定理；2024 proof 在 2026 年仍有修订）。**这是"五部曲"官方汇总页所列的第 V 篇。** | A |
| **GR25** | https://arxiv.org/abs/2508.02237 | v1 2025-08-04，77 pp；Gaitsgory–Raskin。题目 *Geometric Langlands in positive characteristic from characteristic zero*。摘要：对正特征 ℓ-adic 层建立 GLC 的**部分**陈述：automorphic sheaves (nilpotent singular support) 与参数栈某些连通分支并上的 ind-coherent sheaves 等价。 | §10（特征 p 的部分结果；不能写成 char p 全域已证）。**与 Scholze Thm 2.12 合读。** | A |
| **Sch1252** | https://www.bourbaki.fr/seminaires/2025-26/Sem-mar-26/resumes-nb.pdf ；报告 PDF：https://people.mpim-bonn.mpg.de/scholze/Exp1252_Scholze.pdf | Bourbaki 第 78 年（2025–26）**n° 1252，2026-03-28，IHP**；作者 Peter Scholze；题目 *Geometric Langlands [after Gaitsgory, Raskin, ...]*。报告 PDF 56 pp（2026-04-13 生成）；摘要页写明 16:00 报告。 | §10 的**范围/限制**权威入口：Thm 2.11（char 0：de Rham、Betti、étale 三种均成立）；Thm 2.12（char p：p 充分大，开闭子集 LocSys'，SL_n 已知）；Remark 1.9（数域情形不能用此策略）；§1 说全局非分歧已证但未覆盖分歧。 | B（Bourbaki 官方/作者主页；非 A 类期刊） |
| **BZ26** | https://arxiv.org/abs/2605.23167 ；作者 PDF https://web.ma.utexas.edu/users/benzvi/CurrentEvents021426.pdf ；AMS CEB 2026 https://www.ams.org/meetings/lectures/CEB-2026-ePDF.pdf | v1 2026-05-22，34 pp；作者 David Ben-Zvi；插图 Elliot Kienzle。作者 PDF 标题页标 "Current Events Bulletin, 2026"；AMS CEB-2026 日程含此报告。arXiv 摘要称 "brief survey"，"unramified GLC"；正文明确 de Rham/Betti 两版本，以及 étale 作为 common core（[AGK+20]）。 | §10（2026 年公众/研究生综述；术语、动机、de Rham/Betti 对偶、为什么需要 IndCoh_N、char p 现状、与物理的关系 §6.2）。**不能把 Ben-Zvi 的"unramified GLC"写成"全部 GLC"；正文 §2.5 脚注还强调定理陈述需改 QCoh→IndCoh_N。** | A |
| **BZN16** | https://arxiv.org/abs/1606.08523 ；期刊 https://doi.org/10.1090/pspum/097.2/01698 | v1 2016-06-28，32 pp；期刊 Proc. Symp. Pure Math. **97.2 (2018), pp. 3–41**（Algebraic Geometry: Salt Lake City 2015）。摘要明确说 Betti 形式受 Kapustin–Witten 超对称规范理论启发，并有 ramified/quantum/integral 变体与 4d TQFT 期望。 | §5/§9（Betti 与 de Rham/Dolbeault 的并列；物理启发的数学版本；Betti 的 TQFT 对称性）。**适合作为"Betti/Dolbeault 方向权威综述"，但记住它是数学文献，不是物理推导。** | A |
| **Zhu25** | https://arxiv.org/abs/2504.07502 | v1 2025-04-10，26 pp；标题 *Arithmetic and Geometric Langlands Program*；作者 Xinwen Zhu；Comments："Survey article for the author's ICM 2022 talk. It might be slightly different from the published version"。目录覆盖 geometric Satake、tamely ramified local geometric LC、global GLC、categorical arithmetic local LC、function-field global arithmetic Langlands、Jacquet–Langlands、Shimura 变体等。 | §10 后续/算术应用：从几何 GL 到经典算术 Langlands 的「反哺」；可校对「2024 证明并不自动给出数域结论，但几何方法对函数域/局部算术有应用」；§9 局部几何/分歧线。**是 ICM 综述预印本，不是 2024 证明的一部分。** | A |
| **DP09notes** | https://people.math.harvard.edu/~auroux/frg/miami09-notes/T.%20Pantev%20-%2022-01-09%20-%20Geometric%20Langlands%20and%20non-abelian%20Hodge%20theory.pdf | 作者讲义（扫描手写，无文字层），43 pp；首页题名 *Geometric Langlands and non-abelian Hodge theory*，首行 "joint works with Ron Donagi and Carlos Simpson"；文件名为 Pantev，2009-01-22，Harvard FRG Miami 2009 notes。只核了首页图像/页数，未转录全文。 | §5/§9（Dolbeault/non-abelian Hodge 路线；Hitchin 系统与镜像对称的物理背景）。**适合作为 Dolbeault 侧讲义入口；内容细节须回查已发表论文，不能把讲义当定理。** | B |

### 2.0 「未发现」记录（限定于本次实际检索，2026-12-15）

- **2020–2026 年专门以「六维起源/边界条件」为主题的新权威综述**：未发现。该主题仍以 W09six（2009，六维 (2,0) 起源）、GW08a/GW08b（2008，Nahm 方程与边界条件 S-对偶）、G16（2016，边界条件与几何 GL）为主；GW21（2021）是解析 GL 侧，不是六维综述。
- **2020–2026 年专门以「Betti/Dolbeault 几何 Langlands」为主题的综述**：未发现新的 Betti 专门综述；BZN16 仍是入口（2016 预印本/2018 出版）。Dolbeault 侧的权威入口是 Donagi–Pantev 的综述 *Geometric Langlands and non-abelian Hodge theory*，Surveys in Differential Geometry **13** (2008/2009), pp. 85–116（DOI 10.4310/sdg.2008.v13.n1.a3）——**但本次未能取得/打开其全文（出版社页与 zbMATH 均被 403/Cloudflare 拦截），只看到检索索引，因此不用于任何正文断言，仅列为线索**。不过已打开并确认 Pantev 同主题的手写讲义（DP09notes，43 pp，2009-01-22，见上表），可作为 Dolbeault 侧入口。BZN16 摘要明确把 Dolbeault 形式归功于 Donagi–Pantev，并以其为 Betti 版本的并列。
- **2022–2026 年新的 Gaiotto–Witten 联合 GL 论文**：未发现；见 §5 第 8 条。Gaiotto 单独的 2024 量子解析 GL（GT24）与 2025 双参数综述（AFO25）是新进展。

### 2.1 2024–2026 范围的精确表述（据已核原文）

1. **已证**：特征 0、**处处非分歧**、全局、范畴化 GLC；de Rham（D-模）、Betti（constructible sheaves with nilpotent singular support）、étale（受限）三种设定均成立（Scholze 2026, Thm 2.11；GLC I–V）。Ben-Zvi 2026 把定理写作 \(\mathrm{Shv}(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_N(\mathrm{Loc}_{{}^LG})\)，并说明严格说要用 \(\mathrm{IndCoh}_N\) 而非 \(\mathrm{QCoh}\)。
2. **特征 p**：Gaitsgory–Raskin 2025（arXiv:2508.02237）只证了部分：\(p\) 大于依赖 \(G\) 的常数（Scholze 脚注：\(p\) 不应是 \(G\) 的 torsion prime），存在开闭子集 \(\mathrm{LocSys}'_{{}^LG}\subset \mathrm{LocSys}_{{}^LG}\)，使得 \(\mathcal D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}'_{{}^LG})\)；\(\mathrm{LocSys}'=\mathrm{LocSys}\) 对 \(G=\mathrm{SL}_n\) 已知，一般只是期望。**未见 char p 全域、任意 G 的证明。**
3. **未证/不适用**：全局分歧（ramified）情形未证；数域全局情形不由此证明覆盖（Scholze Remark 1.9："in the original number-field situation, this strategy irreparably breaks down at the very first step"；仍需要真正的新想法）。局部 p-adic/实数的几何化是另一条线（Fargues–Scholze 2024 等），不是本证明的推论。
4. **时间线**：I–V 的 arXiv v1 在 2024-05 至 2024-09，2024 年 9 月 V 出现即宣称完成；**此后 I（2025-09）、V（2026-01）仍有版本修订**；2025-08 出现 char p 部分进展；2026-03 Scholze Bourbaki 综述与 2026-05 Ben-Zvi 综述是目前的公开综述入口。
5. **与物理的关系**：这些证明是纯数学（D-模/Kac–Moody localization/ind-coherent sheaves），**不是**对 KW06 物理推导的证明；Scholze 引言甚至把几何 GL 的现代研究与二维/高维 TQFT 的物理学作为「不同动机」分开叙述。Ben-Zvi §6.2 才把物理关系作为 downstream connections 讲。写作时必须区分。

## 3. 39 页手绘讲义：作者与出处（已确认署名）

### 3.1 结论

- **公开署名：Elliot Kienzle**（其个人站点 "About" 自述：UC Berkeley 数学博士生，导师 Constantin Teleman；做物理数学、几何与数学插画；此前有 Higgs bundle 与 hyperbolic band theory 的工作）。
- 演讲：**"Higgs bundles, Mirror symmetry, and Geometric Langlands"**，站点列为 **Apr 2021**，**Presented at: UMD RIT in Geometry and Physics, Spring 2021**（两个 YouTube 视频链接）：
  - 演讲条目：https://chessapig.github.io/talk/kapustin-witten
  - 文件：https://chessapig.github.io/files/presentations/Geometric_Langlands_S_Duality.pdf
  - 视频 1：https://www.youtube.com/watch?v=R8OXUN-ko50 ；视频 2：https://www.youtube.com/watch?v=cygqJBf89KI
- 该 PDF 与用户提供文件一致的外部证据：
  - 站点 PDF 的 HTTP `Content-Length` = **65,655,279** 字节，与重组前仓库 `input_illustrated_slides_39p.pdf` 的字节数完全相同；
  - 重组前仓库 PDF 元数据：**39 页**，Title **"Higgs bundle PDF"**，Creator **Keynote**，Producer **iOS Version 14.4.2 (Build 18D70) Quartz PDFContext**，CreationDate **2021-04-30 10:10:17 CST**，ModDate **2021-04-30 10:43:25 CST**；
  - 下载站点 PDF 的元数据与之逐项相同（页数 39、Title "Higgs bundle PDF"、Keynote、iOS 14.4.2、同一 Creation/ModDate）；站点副本 SHA-256 = `29f8cf23adf80d92d1d7ad5435f1710c01235678e8da18dd5bbf4bd330d0ff25`；
  - 正文第 37–39 页 References 内容与用户描述相符（Kapustin, Frenkel, Witten, Clay Institute, Swoboda, Hitchin；其中 Witten 的 "Quantization by Branes and Geometric Langlands" 是 Witten 2021-02-11 的报告，见 §1 补充，不是 INI 2021-05-25 那场的唯一来源）。
- **注意**：PDF 标题页没有作者署名（只有标题图/页码），公开署名来自作者自己站点的演讲条目与同一文件链接；这是 **B 级（作者主页）**证据，不是 A 级期刊证据。**不要写成 "PDF 内署名"**。如果论文/附录需要更保守，可写「据作者个人站点，该讲义为 Elliot Kienzle 在 UMD RIT (Spring 2021) 的报告」。
- 仓库副本在 2026-12-15 约 08:35–08:40 被 lead 重组目录时移走/删除（目录一度只剩 PLAN/STYLE/figure_map/briefs）；我因此无法对仓库副本重算 SHA-256。**当前 `工程文件/` 下已无该 PDF**（截至本次写入时）。若需保留可核性，请 lead 决定是否恢复原文件或保留 hash 记录。

### 3.2 检索过程（每次查询与结果，按时间）

1. web_search `"Higgs bundles, Mirror symmetry, and Geometric Langlands" talk 2021`（合并查询）→ 命中 `https://chessapig.github.io/talk/kapustin-witten`（标题完全一致），摘要提到 "UMD RIT in geometry and physics, Spring 2021"。
2. web_search `"Higgs bundle PDF" Keynote 2021 Langlands` 等 → 未直接命中标题页；`Witten "Quantization by Branes and Geometric Langlands"` 命中 INI 2021-05-25 与 2021-02-11 globalpoisson 报告。
3. 打开演讲条目 → 页面显示 "Higgs bundles, Mirror symmetry, and Geometric Langlands | Elliot Kienzle"、Apr 2021、UMD RIT、视频链接、PDF 链接、缩略图与 gallery；核对 PDF 文件与仓库文件大小/元数据。
4. 打开作者 About 页 → 确认姓名/身份；打开 Talks 页 → 在 Apr 2021 条目再次确认同一报告、文件链接、UMD RIT 2021；未发现另有同名报告。
5. 打开 UMD RIT 官方页 → 页面存在（组织者、每周四 11:00、2020–2021 学期主题说明被截断，但演讲条目已由作者站点给出 UMD RIT 归属）。UDM RIT 页面上没直接看到该次报告的独立排期（可能页面已归档/截断）。
6. 检索 `site:newton.ac.uk` / 精确标题 "Duality, the Langlands Correspondence..." → INI OOEW02 页面与 SMS 录制页；未找到 slides 下载。

### 3.3 讲义内容与本文图版的对应

- 第 1 页标题图 = 图 0-1；第 2–36 页为正文图版；第 37–39 页为 References（不做图版）。PLAN §4 的分配表与 `figure_map.tsv` 的页码映射与讲义页序一致（本次核对的是 PDF 页序与图题，不涉及图片文件本身）。
- 讲义第 37 页列 "Kapustin, Langlands Duality and Topological Field Theory" 与 "Witten, Quantization by Branes and Geometric Langlands"；第 38 页列 KW06 与 Swoboda 的 Higgs bundle notes；第 39 页列 Hitchin 的两篇。**这些是报告者的阅读清单，不是原论文的 bibliographic source**；正文引用时不能把讲义参考文献当一手文献。

## 4. 版本差异、记号冲突与已知问题

### 4.1 KW06 的 \((A,B,A)\) / \((B,A,A)\)：版本内部冲突（v1–v3 均存在）

核验对象：`arxiv.org/pdf/hep-th/0604151v1/v2/v3` 全文转文本，逐页检索（下载日期 2026-12-15）。**v1/v2/v3 都有以下冲突；没有在 v3 被修正。** 下列页码为 v3 印刷页码（PDF 页 = 印刷页 + 1；v1/v2 页码不同，见括注）。

- **Table 2（v3 p.70–71 附近）**：S-对偶作用：\(I_B\leftrightarrow I_B\)，\(I_A\leftrightarrow I_A\)，\(J_B\leftrightarrow K_A\)，\(J_A\leftrightarrow K_B\)，\(K_B\leftrightarrow J_A\)，\(K_A\leftrightarrow J_B\)。按此表，\((A_I,B_J,A_K)\) 应送到 \((A_I,A_J,B_K)=(A,A,B)\)。
- **v3 p.77（v1 p.76, v2 p.77）** 紧接 Table 2 的文字却说："S maps a brane of type (A, B, A) to another brane of the same type, and likewise for a brane of type (A, A, B)."——与 Table 2 相矛盾（按表应 \((A,B,A)\leftrightarrow(A,A,B)\)）。
- **v3 p.125（v1 p.124, v2 p.125）**："They are S-duals of zerobranes and hence are expected to be magnetic eigenbranes. As explained in section 5.6, they are branes of type (B, A, A)"。
- **v3 p.184（v1 p.180, v2 p.183）**："the magnetic eigenbranes that we get this way are branes of type (A, B, A) on \(M_H(G,C)\)"——与 p.125 冲突。
- **v3 p.198（v1 p.194, v2 p.197）**："a brane of type F ... is a brane of type (A, B, A), so in particular it is an A-brane in complex structure K"——与 p.125 的 F 型膜 \((B,A,A)\) 冲突。
- **v3 p.207（v1 p.203, v2 p.206）**："The canonical coisotropic brane is an (A, B, A)-brane"（这一处与 p.77 的 Table 2 自洽：c.c. 膜在 I,K 为 A、J 为 B）。

**建议写法**：正文统一采用「冷/暖」或「I/J/K 三复结构下 A/B 型」的明确表格，并把 c.c. 膜记为 \((A,B,A)\)、磁本征膜/F 型膜记为 \((B,A,A)\)（依据 §5.6、§12.2–12.3 与 Table 2）；同时脚注说明 KW06 自身 p.77 的 "same type" 与 p.184/p.198 的 \((A,B,A)\) 标注与 Table 2/§12 不一致。不要把 §12.4 的 c.c. 膜 \((A,B,A)\) 误推广到所有磁本征膜。

> 备注：这是我对 KW06 原文的直接核对，不是从 nLab/二手综述抄来的「已知错误」；KW06 的 arXiv 页面没有 erratum。未比对 2007 年期刊版（付费墙）；如果期刊版修正，需另核。

### 4.2 KW06 分页/版本

- v1：2006-04-21，PDF 226 页（印刷页到 225）。
- v2：2006-12-15，PDF 231 页（印刷页到 230）。
- v3：2007-01-16，PDF 231 页（印刷页到 230）；**arXiv Comments 仍写 "225 pp; further clarifications"**，与实际 v3 PDF 不符（少了约 5 页的更新）。**引用 v3 时不要写 225 页。**
- 期刊版：CNTP 1 (2007) 1–236（236 页）；与 arXiv v3 的正文对应关系未逐页核对。
- 结论：本文统一用 v3 印刷页码时，需要把 v3 PDF 页码减 1；如果写「225 pp」，应说明那是最初版本/摘要注释。建议在附录 D 明确「arXiv v3, 231 页 PDF / 230 印刷页；期刊 236 页」。

### 4.3 后出修订/作者补充（已核实）

| 文献 | 公开修订/补充 | 来源 |
|---|---|---|
| F09 | arXiv 仅 v1（32 pp）；Astérisque 332 (2010) 369–403（35 页正文），结构仍为 6 节；**未发现 erratum/addendum**；已下载 Numdam 出版 PDF 查看，但没有逐字 diff。 | Numdam + arXiv |
| W08 | arXiv 仅 v1（15 pp）；2010 年 OUP 章节 pp. 113–128；**未发现 erratum**；未取得/比对出版章节正文。 | arXiv + OUP DOI |
| W15 | v2（2016-11-28）"minor corrections"；v3（2017-07-28）"more detailed description of electric eigenbrane"；期刊 Adv. Math. 327 (2018) 624–707（84 pp）；**作者有明确补充，不是纯排版**。 | arXiv comments + Crossref |
| GW21 | v3（2022-07-22）新增附录（更完整论证经典 Hitchin Hamiltonians 可量子化）；v4（2022-08-22）minor corrections；期刊 AHP 25 (2024) 557–671（115 pp）；**作者有明确补充**。 | arXiv comments + Crossref |
| G21 | v2（2024-10-25）minor edits，30 pp；期刊 JHEP 12 (2024) 139。 | arXiv |
| GLC I | v3（2025-09-30），43 pp；v2 已在 2024-09-11。 | arXiv |
| GLC V | v3（2026-01-16），62 pp；v2 2025-09-30。 | arXiv |
| K08 | 仅 v1（2008-11-20，18 pp）；未检索到期刊版/DOI；**注意标题带 "A Note on"**。 | arXiv + INSPIRE/Crossref 查询无期刊 |
| 0905.2720 | 仅 v1（30 pp）；2010 CRM 会议卷 pp. 281–310。 | arXiv + Crossref |
| K10 | v1/v2 22 pp；ICM 2010 pp. 2021–2043。 | arXiv + Crossref |

### 4.4 2024 证明的「准确范围」易错点

- **不是**「证明了所有 Langlands 猜想」：只证全局、非分歧、特征 0 的范畴化 GLC（以及 char p 部分）；ramified 未证，数域全局未覆盖。
- **不是**「只用 de Rham」：char 0 的 de Rham/Betti/étale 三种形式都成立；但证明的主体先在 de Rham（D-模）中做，Betti/étale 通过 equivalence 得到。
- **不是**「QCoh(LocSys) 直接等价」：严格陈述需 ind-coherent sheaves 与 nilpotent singular support；Ben-Zvi 2026 明确 "the theorem is not quite correct as stated"（需要把 QCoh 换成更奇异的 variant IndCoh_N）。Scholze 2026 也把 spectral side 写成 \(\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\check G})\)。
- **不是**「五篇合计几千页所以是 2024 年一次完成」：五篇是 2024-05–09 陆续贴出，且 2025–2026 仍在修订；2024 年的「证明完成」是就其逻辑链条而言。
- **不是**「KW06 物理推导被证明」：证明路线（Kac–Moody localization、Whittaker、Eisenstein、ind-coherent sheaves）与 KW06 的规范论/镜像对称论证是两条路线；对象层面的对应是事后比较，不是逻辑推导。

## 5. 不可核实 / 未完成事项

1. **Witten 2021 INI 演讲的「54 张幻灯片」**：INI 演讲页（newton.ac.uk/seminar/33221）和 SMS 页面（sms.cam.ac.uk/media/3654185）只提供题名、时间、摘要、视频（60 分钟）；未找到可公开下载的 slides PDF，也未找到 "54 slides" 的官方说明。**不能确认 54 张。** 已确认：2021-09-23 16:30–17:30、OOEW02、题目、摘要、视频 ID `fqHGe3acpC0`、SMS media 3654185。
2. **Witten 2021 INI 演讲的讲稿/幻灯片内容**：因此本文若需引 "W21 slide n" 的具体页，需 lead 提供该 slides PDF 或改用其他可核材料（会议摘要/视频时间点）；目前无法逐页校对。
3. **KW06 2007 期刊版与 arXiv v3 的逐文比较**：未取得 CNTP 全文（付费）；上述 (A,B,A)/(B,A,A) 结论只覆盖 arXiv v1–v3。若期刊版修正，需另核。
4. **W08 OUP 出版章节正文**：未取得；只核到 DOI/页码/书名。不能断言出版版与 arXiv v1 逐字相同。
5. **F09**：只下载并查看出版 PDF 的结构/页数，未逐字比对 arXiv 与 Astérisque；未发现公开 erratum，但不能排除排版性修正。
6. **1506.04293 / 2107.01732 / 2110.02255**：期刊版（Adv. Math. 2018; AHP 2024; JHEP 2024）与 arXiv 末版的逐字差异未核；只核了 arXiv 版本说明与期刊页码。
7. **K08 (0811.3264) 期刊发表状态**：INSPIRE 与 Crossref 均未查到期刊 ref/DOI；可能未正式发表，也可能收录在我未检索到的会议卷。**本文不要声称它已发表。**
8. **Gaiotto–Witten 在 2022–2026 是否有新的「联合」GL 论文**：我检索了 arXiv 列表与作者检索，未发现 2022 后 Gaiotto–Witten 联合的 GL 论文；只找到 GW21（2107.01732）、GW21b（2107.12251，brane quantization）、G21（2110.02255，Gaiotto 单独）、GT24（Gaiotto–Teschner）与 2025 综述。**「未发现」限于 arXiv 列表与我实际打开的条目，不等于绝对没有。**
9. **2024 证明的细节/全部技术条件**：仅依据 Scholze 2026 报告、Ben-Zvi 2026 综述、arXiv 摘要与官方五篇页面；未逐篇读 448+330 页技术正文。因此 Thm 2.11/2.12 的转述以 Scholze 报告为准；具体技术条件（如 p 的精确常数、LocSys' 的定义）需引用原报告/原论文。
10. **2026 年之后的更新**：访问日期为 2026-12-15；2026 年 5 月后的综述/预印本可能还有更新，本次未穷尽（如 2609.09098 等 2026 年新预印本只是检索到，未纳入正文核验）。
11. **仓库 PDF 与原件的最终 hash 一致性**：仓库副本在核验过程中被移走，未能完成「仓库文件 SHA-256 = 站点文件 SHA-256」的最终校验；目前证据是文件大小 65,655,279、39 页、标题/作者工具/创建时间逐一相同，以及第 37–39 页 References 内容一致。建议 lead 如保留原件，补一次 `sha256sum`。
12. **Witten 2021-02-11 "Quantization by Branes and Geometric Langlands" slides**：只核到 researchseminars.org 页面与 INI 2021-05-25 页面；没有下载 slides。讲义第 37 页引用该标题，与 Kienzle 的 Apr 2021 时间线一致（2 月演讲），但具体 slides 未核。

---

## 6. 快速使用建议（给写手）

- §1/§2/§3 只引 KW06/W08/F09/GW21 的物理陈述，并把「物理推导/猜想」与 2024 证明分开；KW06 膜类型必须用 §4.1 的推荐写法。
- §10 写 2024 证明时，至少同时引 Scholze 1252（范围/限制）+ 官方五篇页面 + Ben-Zvi 2026（术语/IndCoh_N caveat）；char p 引 GR25；**不要**引新闻稿。
- 附录 D/F 建议直接把本文件 §4.1、§4.2、§4.4 的冲突/范围做成脚注或勘误表。
- 任何「2024 证明证明了 KW06 的物理预言」的句子都必须改写为「数学证明与物理预言在对象/结构上对应，但逻辑独立」。
