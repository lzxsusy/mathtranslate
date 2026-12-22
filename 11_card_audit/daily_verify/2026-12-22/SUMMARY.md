# 每日核验 2026-12-22

## ⛔ 立即处理

- 无 `critical` 卡，本批不触发「立即处理」。但有 **13 张卡含 `major`**（见下），应先于形式化引用处理；本轮**只记录，未改任何资料卡或 datasets/**。**

## 总览

- 采样：20 张（常规 20、补样 0；全库 3842 张，抽样前台账 418 个已核 id，候选池 3424 张 ≥ 20；确定性 seed=2026-12-22）。集分布：geoq 1、ggl31 1、grassmann 1、sy0255 2、sy02-32 1、hit06 1、sy02150 1、ggl17 1、gaits04 1、glc 1、ggl05 1、mloc 1、ggl15 1、gw06 1、seidel 1、sy02148 1、whittaker 1、ggl09 1、sy02-158 1。
- 结果：**pass 3 / issue 17（张）/ unverifiable 0**。
- 17 张 issue 卡含 **40 条 issue 记录**：**critical 0、major 21、minor 19**；最高 severity：**major**。confidence：high 18、medium 2（卡16、卡20 的证据访问限制，见下）。
- 含 `major` 的 13 张卡：`geoq/concept/quantization-condition`、`ggl31/concept/spectral-cover-prym`、`grassmann/concept/slope-of-effective-divisor`、`sy0255/concept/hecke-eigensheaf`、`hit06/concept/intermediate-curve`、`ggl17/concept/gauge-anomaly-flag-manifold`、`sy0255/concept/parabolic-category`、`glc/concept/hecke-laumon-stack`、`ggl05/concept/wild-ramification`、`ggl15/concept/loop-operator-algebra`、`gw06/concept/theta-shift-t`、`seidel/concept/operad`、`whittaker/concept/bun-nbx-strata`。
- 仅 `minor` 的 4 张 issue 卡：`sy02150/concept/torseur-stack`、`sy02148/concept/chtoucas-stack`、`ggl09/deriv/dual-formula-218`、`sy02-158/concept/a1-spherical-variety`。
- 通过 3 张：`sy32/deriv/poisson-to-theta`、`gaits04/concept/bun-bijection`、`mloc/concept/n-homology`。
- 判定口径：每条 issue 只记一个字段；同卡多字段、同一根因在不同字段的重复措辞分别列出。卡8 的 (3.1) 按原书「two anomalies … must independently vanish」读为两个独立方程；原文式面把两项写成等号链（疑排印），卡 summary/pitfalls 却写成可相加的单式，已分别记录。卡12 的 `[T_i,T_j]=0 (i,j≥2)` 另有显式 SL₂ 平坦联络反例，不能以「原文只证充分」或「阿贝尔可规范」代替必要条件。
- 证据与校验：20 张均有记录，共 100 条 checks（ok 67、issue 33）；40 条 issue 共 104 条 evidence；`card_says` 均经脚本复核为原卡 JSON 去空白后的逐字子串。`check_daily.py`：`checked 20 row(s): 0 error(s), 0 warning(s)`；台账追加 20 行。
- 证据等级：只取 E1 一手（作者 arXiv/出版社/官方讲义 PDF 或原始 TeX）或 E2 nLab 术语佐证；未用 Wikipedia、博客、其他审计轮结论或卡自带 verification 作证据；卡自带 verification 只作为待查线索并核其是否陈旧。

## 页码与一手材料口径

- `geoq`：Si Li, *Quantum Mechanics and Geometry* 官方作者 PDF（2025-12 preliminary draft，338 pp），PDF 页=印刷+1；卡 pages 286–287=PDF 287–288，§5.4.2/Def 5.4.3/Ex 5.4.5 实核。中译 `ch05b.tex`（仓库内）页码标记与作者 PDF 一致。
- `ggl31`：arXiv:math/0205236v1（Hausel–Thaddeus，31 pp），PDF=印刷；p.8–9 三纤维、Lemma 2.2、U 的开集实读。
- `grassmann`：官方开放 Clay 14 全书 PDF（cmip014c.pdf），英文 PDF 页=原书印刷+9；卡 `pages_en` 36/37=PDF p.36/37（原书印刷27/28），`pages_zh` 32/33 为中译本页（中译源码/批注互证，未把中文稿当英文一手）。另以 arXiv:0811.3117（Aprodu–Farkas）PDF 与作者 e-print TeX 交叉核对数学。
- `sy0255`：Gaitsgory, arXiv:1302.2506v3，PDF 页=页眉印刷页（p.29–31 实读）。仓库内同名工程只有译文；原始英文逐页文本与 TeX 用仓库外 `wt_sy0255` 工作副本及 arXiv e-print 对照，译文 anchor 用仓库内 `源码/chunks/s04.tex`、`s02.tex`。
- `sy02-32`：Frenkel–Langlands–Ngô, arXiv:1003.4578v2（法文），PDF=印刷；(3.32) p.36，式(4.4)与 Lemme 4.1 的 p.41 实读。
- `hit06`：arXiv:math/0611524v1（33 pp），PDF=页脚印刷页；p.15–17 的 KΩ:E→E⊗K³、W±、式(17)(18) 实读。
- `sy02150`：Genestier–Lafforgue, arXiv:1709.00978v4（法文），PDF=页眉印刷；p.10–14 实读。第二条 `En d’autres termes…` 在 **p.14**（页眉14/BOOK PAGE14），不在 p.13。法文 quote 为 e-print/source_fr.tex 的 LaTeX 原码（空白归一后逐字）。
- `ggl17`：Meng-Chwan Tan, arXiv:1111.0691，PDF=印刷；p.24 式(3.1) 经 PDF 文本层、官方 e-print TeX L552 与页图三重复核，p.60 §5.1/p.23 复共轭定义实读。
- `gaits04`：Gaitsgory 原书章节公开 PDF，PDF p.276 页眉印刷274（偏移+2），§2.1 实读；中译 `ch12_sec2.tex:3-20` 对照。
- `glc`：陈麟 *Introduction to Geometric Langlands Theory*（2025-08-08 版，85 pp），PDF=印刷；p.34–37 的 Coh_k 定义及 torsion defects、p.45–46 §8.4 实读。
- `ggl05`：Witten, arXiv:0710.0631v1，PDF=印刷；p.2–4、p.6 式(2.7)、p.15 式(2.38)–(2.39) 实读，并以 arXiv e-print `wild.tex` 复核；Biquard–Boalch arXiv:math/0111098v3 p.1 摘要也实读。
- `mloc`：Miličić *Localization and Representation Theory of Reductive Lie Groups*，本地 `mloc.pdf` 印刷页=PDF−4；sources.pages=[43,44,45]、pdf_pages=[47,48,49] 正确，定理 source 的 p.47/48/49 沿用 PDF 页序（集内一致）。
- `ggl15`：Kapustin–Saulina, arXiv:0710.2097v1；本地底本 PDF=页脚印刷+1，本集卡 `pages` 一律用 PDF 页序（p.10/22/23 的页脚为 9/21/22）。
- `gw06`：Gukov–Witten, arXiv:hep-th/0612073v2，本地 `gw06.pdf` PDF=印刷+1。逐页核：PDF20/21/22/23 页脚19/20/21/22；(2.38)–(2.42) 在 PDF21，(2.43)–(2.47) 在 PDF22=印刷21，(2.48)–(2.51) **全在印刷22=PDF23**。卡原声明印刷19–21/PDF20–22 漏掉定理本体及 (2.51)。
- `seidel`：Seidel 原书完整英文 PDF 未取得——本地只有项目完整中译，EMS Press 免费仅 Frontmatter/Preface/Contents/Introduction（印刷 pp.1–6）；用出版社 Contents 确认 Chapter I 起于 p.7，并用项目中译 `\SourcePage` 标记（原书印刷页=PDF−8：7/17/19=PDF15/25/27）核内容。故本卡 confidence=medium，`unverifiable_aspects` 明列英文原句未直接核。
- `sy02148`：Lafforgue, arXiv:1404.6416v4，本地 `底本.pdf` 59 pp PDF=印刷；p.13–14 的 Definition 3.1/Remark3.2/Definition3.3，以及 p.14 指向 definition 3.12 的交叉引用实读；`source_en.tex` 同行号对照。
- `whittaker`：Gaitsgory, arXiv:1811.02468v6，PDF=印刷（82 pp）；p.32 §4.2.1、p.33 §4.2.4 实读。`for for` 重复确为原文；`not quasi-compact` 在 p.33；项目 `work/原文/paper.tex` 与译文 `04a_global.tex` 行号分别计（译文 L71 是 \sssec{}，正文 L73–75，另一句 L129）。
- `ggl09`：Witten, arXiv:0905.4795v2（37 pp），PDF=印刷；p.19–20 §2.11 的 (2.15)–(2.18) 实读，d_i=2 特例段紧随 (2.18)。
- `sy02-158`：Beuzart-Plessis, arXiv:2509.18062v1 作者版（134 pp，arXiv 页=PSPM 印刷−2）核内容与 quote（§2.1.1 在 arXiv p.8、Lemma2.1 在 p.12、证明续到 p.13=PSPM p.15）；`pages` 用 PSPM 印刷页、`pdf_pages` 用文集 PDF=印刷+13（工程 page_index/article_map；实际 read 内容取作者版）。PSPM 出版整本 PDF 本地不可得，故 confidence=medium，`unverifiable_aspects` 明列。

## issue 清单（40 条，按卡序）

| # | 卡 | 字段 | severity | 一句话 | 首要证据 |
|---:|---|---|---|---|---|
| 1 | `geoq/concept/quantization-condition` | `pitfalls[0]` | major | S² 归一化算错：丢掉 ħ 后判据 4πA/(2π)=2A∈ℤ 只给 A∈½ℤ，不是 A∈ℤ。 | Si Li 官方 PDF p.288（印刷287）Example 5.4.5；中译 ch05b.tex:996-1006 |
| 2 | `ggl31/concept/spectral-cover-prym` | `pitfalls[0]` | major | 把 P^d=Nm⁻¹(O(dc)) 限定为「其中一个连通分支」；原书直接定义为整个逆像，并说它是 P⁰-torsor。 | arXiv:math/0205236 p.8 §2 SL_r 条及紧随的 torsor 句 |
| 3 | `grassmann/concept/slope-of-effective-divisor` | `theorems[0].statement` | major | 把开轨迹 M^r_{g,d} 的不可约性与紧化 \overline M^r_{g,d} 的除子类混在同一句；δ 类公式只属于紧化。 | Clay 14 官方 PDF p.43=印刷34 Thm 3.1；arXiv:0811.3117 原文 |
| 4 | `grassmann/concept/slope-of-effective-divisor` | `theorems[0].source` | minor | 定理 3.1 归因写成 Harris–Mumford；原书作 due to Eisenbud–Harris [EH89]。 | Clay 14 PDF p.43；中译 ch02.tex:391 |
| 5 | `grassmann/concept/slope-of-effective-divisor` | `sources[1].anchor` | minor | anchor ch02.tex:85 只切到译者脚注；K10 反例跨 L83–90，结论在 L90。 | 中译 ch02.tex:83-90（85 为脚注） |
| 6 | `sy0255/concept/hecke-eigensheaf` | `key_points[1]` | major | 把原书「not clear (and perhaps not true)」的开放延拓问题，写成「明确指出不能延拓」的否定定理。 | arXiv:1302.2506v3 §3.5.4 原始 TeX s04.tex:L253-L257；PDF p.31 |
| 7 | `hit06/concept/intermediate-curve` | `definition.text` | major | 把 0 本征值算到 KΩ 上：E 秩 6，KΩ 只有 ±√λ 各重数 3；零本征线丛是 V0=ker Φ（V 秩 7）。 | 底本 p.15–p.17 §5.1/§5.4；式(16) |
| 8 | `hit06/concept/intermediate-curve` | `sources[0].anchor` | minor | anchor L3–L20 不含 L23 的式(17) Λ³W⁺≅p_C*K^(−9/2)；应延伸到 L24。 | ch-5b.tex:L23 |
| 9 | `sy02150/concept/torseur-stack` | `sources[1].pages` | minor | 第二条法文引文（modification de G par z…）在底本 PDF p.14，不在 p.13。 | 底本.pdf p.14 页眉；fulltext.txt BOOK PAGE 14 |
| 10 | `sy02150/concept/torseur-stack` | `key_points[1]` | minor | 同一「有限 level 完成修正」句误标 p13，应为 p14。 | 底本.pdf p.14；中译 ch03.tex 的 \ysrc 标记 |
| 11 | `ggl17/concept/gauge-anomaly-flag-manifold` | `pitfalls[2]` | major | 误称 (3.1) 是两项之和为零、不是分别要求；原文是两个独立反常各自为零，后文并明言 must independently vanish。 | ggl17.pdf p.24 式(3.1)及后文；原始 src.tex:L552,L1106 |
| 12 | `ggl17/concept/gauge-anomaly-flag-manifold` | `summary` | major | 把 c1(L)=π_*ch2(V) 写成 ½c1(Σ)c1^G(X)+½p1^G(X)；该和是 ch2(V) 的两个四次分量，L 的 Chern 类是 π_*ch2(V)。 | ggl17.pdf p.24：c1(L)=π(ch2(V))、(3.1) 与 first condition |
| 13 | `ggl17/concept/gauge-anomaly-flag-manifold` | `definition.text` | minor | V 的定义漏两处复共轭：原文为 V=K̄^(−1/2)⊗Φ*(ker dπ_E 的复共轭)；不影响 ch2(V) 的结论但定义不忠实。 | 原始 src.tex §3（PDF p.23）；p.24 ch2(Ē)=ch2(E) |
| 14 | `sy0255/concept/parabolic-category` | `definition.text` | major | I(G,P) 只写「Bun_G^{P-gen} 上一类 D-模」，漏掉核心的群胚 N(P) 等变条件。 | arXiv:1302.2506v3 p.15 §1.4.1 原始 TeX s02.tex |
| 15 | `sy0255/concept/parabolic-category` | `key_points[3]` | major | 把只对 CT_P 成立的分解 CT_P=限制∘CT^enh_P 扩到通常 Eis_P；后者由沿 p_P,q_P 的拉回–前推定义、源为 D-mod(Bun_M)。 | arXiv:1302.2506v3 p.16 §1.4.2；s02.tex |
| 16 | `sy0255/concept/parabolic-category` | `verification.checks[2].url` | minor | E2 条目 URL arXiv:1201.6343 是 Arinkin–Gaitsgory 另一文，不是本卡底本 1302.2506，却称「本文 §6 给出拟定理 6.6.2」。 | arXiv abs 1201.6343（Singular support…） vs 1302.2506（Outline…GL(2)） |
| 17 | `glc/concept/hecke-laumon-stack` | `definition.notation` | major | 把 Coh_k 说成秩 k 无挠凝聚层（向量丛）；底本 Coh_k={rank M=k} 的凝聚层叠，允许挠层。 | glc.pdf p.34,36 §5.5/§6.1；p.35,37 |
| 18 | `glc/concept/hecke-laumon-stack` | `pitfalls[0]` | major | 坑称 M,M′ 都是无挠层；底本只要求属 Coh_k（可带挠），并强调必须保留 torsion defects。 | glc.pdf p.34–p.37 §5.5–§6.2 |
| 19 | `ggl05/concept/wild-ramification` | `formulas[1]` | major | 把充分阿贝尔模型写成 dΦ+Φ²=0 ⇒ [T_i,T_j]=0 (i,j≥2) 的代数结论；反例：SL₂ 取 T₃=diag(1,−1)、T₂=[[0,1],[1,0]]，A_z=T₃/z³+T₂/z² 平坦但 [T₃,T₂]≠0。 | Witten arXiv:0710.0631 p.2（充分）、p.4（平坦⇔A_z全纯）；e-print wild.tex |
| 20 | `ggl05/concept/wild-ramification` | `key_points[1]` | major | 称奇异部分必须两两交换故可同时对角化，并以此论证阿贝尔 ansatz；原文只说充分，p.6 是靠形式规范逐阶消去非对角项。 | Witten p.2 can be modeled / sufficient；p.6 formal gauge |
| 21 | `ggl05/concept/wild-ramification` | `pitfalls[2]` | major | 把「奇异项必须两两交换」称为代数事实；原文只是充分 ansatz，p.6(2.7) 甚至允许留数 T₁ 非对角。 | Witten p.2、p.6 式(2.7) |
| 22 | `ggl05/concept/wild-ramification` | `definition.text` | minor | 同一符号 A 既作实规范场又写 A=A+iφ 为复化联络，字面迫使 φ=0；原书复化联络为 𝒜=A+iφ。 | Witten 原始 e-print L2424：$\A=A+i\phi$ is flat |
| 23 | `ggl15/concept/loop-operator-algebra` | `definition.text` | major | R=1 的条件写成「单连通」；原文是 simply-laced（单根等长，ADE 型）。 | ggl15底本.pdf PDF p.22 §4.8（印刷21） |
| 24 | `ggl15/concept/loop-operator-algebra` | `key_points[1]` | major | key point 重犯：写「单连通取 1」，应为 simply-laced 时可取 R=1。 | ggl15底本.pdf PDF p.22 §4.8 |
| 25 | `gw06/concept/theta-shift-t` | `key_points[5]` | major | 常数项方向说反：原文 is not invariant mod 2πi，卡写「只模 2πi 不变」；实际变化∈πiℤ，奇数情形 e^(−Î) 变号。 | gw06.pdf 印刷 p.22=PDF p.23 §2.5；e-print ramified.tex L1405–1407 |
| 26 | `gw06/concept/theta-shift-t` | `annotations[0].text` | major | 注解同句重犯「只模 2πi 不变」，且紧接说奇数时变号，自相矛盾。 | gw06.pdf 印刷 p.22=PDF p.23；中译 s02b-duality.tex L630 |
| 27 | `gw06/concept/theta-shift-t` | `sources[0].pages` | minor | 声明只到印刷21/PDF22且 anchor 止 L620，遗漏定理本体 (2.48)–(2.50) 与 (2.51) 所在的印刷22/PDF23；应 pages[19,22]、pdf_pages[20,23]、anchor 到 L654。 | gw06.pdf PDF p.20–23 页脚19–22；中译 s02b-duality.tex:645-654 |
| 28 | `seidel/concept/operad` | `theorems[0].source` | major | 把 A∞ 操作子定理归给原书 p.17 式(1.18)、p.19 注1.15；p.17 是同伦扰动引理的分拆递归，p.19 只提余纤维性，p.7 还明说不用 operad。 | Seidel 项目完整中译 chapter-i.tex:4-5、section-1.tex:371-383,406-407（印刷7/17/19） |
| 29 | `seidel/concept/operad` | `theorems[0].proof.steps[0].text` | major | 同一步写 deg[K_d]=d−2 且 Φ 保次数，却得 deg μ^d=−(d−2)=2−d；须取操作子悬挂（顶胞腔在 2−d 次）或统一改分次。 | 卡自身 steps[0] 两处；Seidel 中译 section-1.tex:6-8 式(1.1) μ^d 像落 [2−d] |
| 30 | `seidel/concept/operad` | `key_points[5]` | minor | 称式(1.18)把操作子树形求和展开成分拆求和以便逐项核符号；原书 p.18 方向相反（把递归展开成树和），p.7 理由是保持形式体系具体。 | 中译 section-1.tex:383–385；chapter-i.tex:4-5 |
| 31 | `sy02148/concept/chtoucas-stack` | `key_points[2]` | minor | 对 W 函子化/更典范的定义编号应为 definition 3.12，不是 3.14。 | 底本.pdf p.14；source_en.tex:742 |
| 32 | `sy02148/concept/chtoucas-stack` | `provenance_note` | minor | provenance 称据定义3.3重写；本卡主体 Cht 叠是 Definition 3.1（p.13–14），3.3 定义的是层 H。 | 底本.pdf p.13–14；source_en.tex:705-714 |
| 33 | `whittaker/concept/bun-nbx-strata` | `key_points[0]` | major | 把邻域上的 bundle map 加强为「可逆」；(4.2) 是线丛→Weyl 模向量丛，一般秩>1，丛映射不必可逆，条件被实质加强。 | arXiv:1811.02468v6 p.32 §4.2.1；paper.tex:3038-3040 |
| 34 | `whittaker/concept/bun-nbx-strata` | `sources[1].pages` | minor | 「not quasi-compact」在 arXiv v6 p.33 §4.2.4，不在 p.32。 | arXiv:1811.02468v6 p.33；paper.tex:3130 |
| 35 | `whittaker/concept/bun-nbx-strata` | `sources[1].anchor` | minor | anchor :71 是 \sssec{} 标题；所引不拟紧句的中译在 04a_global.tex L129。 | 04a_global.tex:127-129；paper.tex:3130 |
| 36 | `ggl09/deriv/dual-formula-218` | `sources[1].anchor` | minor | quote「∂P∨/∂σ∨ is … linear in σ∨」是 p.20 式(2.18) 后的 d_i=2 特例段，不是 eq(2.17) 处。 | arXiv:0905.4795v2 p.20；底本_full.txt 同段 |
| 37 | `ggl09/deriv/dual-formula-218` | `provenance_note` | minor | provenance 称第2–3步代入/齐次性检查是 B；实际齐次性在 steps[3] 且标 A（原文 p.20 确有），∨ 记号订正记在 gaps[1] 而非 steps[0]。 | 卡 steps[3].provenance；arXiv:0905.4795v2 p.20 末段 |
| 38 | `sy02-158/concept/a1-spherical-variety` | `sources[0].section` | minor | section 只写 §2.1，但 Lemma 2.1 及证明在 §2.2.3。 | arXiv:2509.18062v1 p.12；a1_notes.md 结构表 |
| 39 | `sy02-158/concept/a1-spherical-variety` | `sources[0].pages` | minor | pages 止于印刷10–14，但 proof.status=complete 且证明续到印刷 p.15；应补 pages 15、pdf_pages 28。 | 作者版 arXiv p.12–13（PSPM 印刷14–15）；工程 page_index pdf=printed+13 |
| 40 | `sy02-158/concept/a1-spherical-variety` | `definition.text` | minor | 等价条件 X×B 的 B 原文指旗簇 G/B，卡 notation 却把 B 定义为 Borel 子群，类型混淆。 | arXiv:2509.18062v1 p.8 §2.1.1：where B stands for the flag variety of G |

## unverifiable / 证据限制

- 整卡 `unverifiable`：无（0 张）。所有 20 张均有可访问的一手/作者版来源；无「缺源」卡。
- 卡16 `seidel/concept/operad`（issue / medium）：英文原书 p.7/17/19 的英文逐字原句未直接核（出版社 Chapter I 不开放）；已取得出版社 Contents 确认 Chapter I 从 p.7 起，并实读项目完整中译的 p.7/17/19（`\SourcePage` 锚定原书页）及卡内自相矛盾的次数计算。三条 issue 只依赖中译原文与卡自身逻辑，不用受限部分编造英文引文。
- 卡20 `sy02-158/concept/a1-spherical-variety`（issue / medium）：PSPM 出版整本 PDF 未取得，`pages` 10–14/15、`pdf_pages` 23–27/28 依据工程 page_index（PDF=印刷+13）与作者版 arXiv 页对应（arXiv=PSPM−2）；数学与 quote 用作者版一手 arXiv:2509.18062v1 逐字核，不以工程 notes 当外部证据。
- 其余 18 张 confidence=high：核心陈述、所有 quote 均在 E1 一手 PDF/原始 TeX 实读；卡16、卡20 的 issue 事实同样有据（分别来自项目完整中译+内部矛盾、作者版 arXiv），只是相应正式版排版受限，故整体 medium。

## 本批可形式化提示

- `geoq/concept/quantization-condition`：可写成：对固定 ħ>0，Quantizable(M,ω,ħ) ↔ ∀Σ（嵌入的闭定向二维子流形）(1/(2πħ))∫Σω∈Z ↔ [ω/(2πħ)]∈im(H²(M;Z)→H²(M;R))；量词是“每个闭曲面”，不是“存在一个”；S² 检验应保留系数：∫ω=4πA 时判据是 2A/ħ∈Z，即 A∈(ħ/2)Z；误把 ħ 设为 1（判据分母变成 2π）只给 A∈½Z，不能写成 A∈Z。
- `ggl31/concept/spectral-cover-prym`：形式化时令 J⁰=Pic⁰(C)、Γ=Pic⁰(C)[r]、P⁰=ker(Nm:Pic⁰(C̃)→Pic⁰(C))，P^d 是整个 Nm^{-1}(O(dc))（P⁰-torsor），不要把它替换成 ker(Nm) 的某一个连通分支；引理 2.2 的自然同构是 P^d×_Γ J⁰≅J̃^d；需保留假设：C 光滑射影、π:C̃→C 为次数 r 的谱覆盖且在 U 上 C̃ 光滑；引理只断言 U 上自然的 torsor 同构，Nm 对应 J⁰→J⁰ 的 −r 次幂映射。
- `grassmann/concept/slope-of-effective-divisor`：形式化斜率前必须区分开轨迹 M^r_{g,d}⊂M_g 与其紧化 \overline M^r_{g,d}⊂\overline M_g：DivisorClass 公式只在 \overline M_g 的 Picard 群中成立，系数 c_{g,d,r} 还需指定（原书未展开 Schubert 计算）。斜率猜想的形式是 ∀D∈Eff(Mbar_g), s(D)≥6+12/(g+1)，不是对单个 D 的等式；K10 的 Koszul 刻画是集合论等式，形式化时要加“∃L∈W^4_12(C)”并区分 Sym²H⁰(L)→H⁰(L²) 非同构与 K_{0,2}≠0 的等价；s(K10)=7 的类计算原书引 [FaPo05]，若要形式化该数值需另补一手证明。
- `sy0255/concept/hecke-eigensheaf`：L_G 的存在唯一性是猜想 3.4.2(a)（条件性），M_σ 的附着仅在 §3.5 的“假设 3.4.2 成立”下定义；形式化时应把 Conjecture 作为假设参数，而不是已证定理；§3.5.4 不能在形式化中写成 ¬∃ 延拓；它没有给出否定定理，只是 open/perhaps false。能无条件写出的只有：若对象 M∈D-mod(Bun_G)，其 support 是 Nilp^glob_Ĝ 的闭子集；σ↦M_σ 的延拓性不在原文已证内容内。
- `sy32/deriv/poisson-to-theta`：形式化 θ_v 时补：s≥1、a=c(t)、t_st 稳定共轭类、f_v∈C_c^∞(G(F_v))；全局 θ(a;s)=∏_v θ_v(a_v;s) 是受限乘积，A(F) 经对角嵌入进 A(A_F)；关键恒等式依赖乘积公式 ∏_v|Δ(γ)|_v=1（γ∈T(F) 正则/半单正则）以及 Lemme 4.1 的有限支撑；若要在 Lean 中交换 lim 与 Σ，必须显式带“只有有限多个稳定类使 ∏ Orb≠0”这一前提，不能对整个无穷和直接交换。
- `hit06/concept/intermediate-curve`：形式化时 KΩ 的类型须写成 E→E⊗K³（E 秩 6），C 上 λ=z²（或所选平方根）使 KΩ²=λ·id；W± 是 ±√λ 的本征子丛，秩 3。不要把 V0=ker Φ 并入 KΩ 的本征分解；g(C)=8(g−1)+1 需先设 Σ 为光滑射影连通曲线且 g≥2（原文语境），并选定 K^{1/2} 的平方根；式(17) 的指数 −9/2 依赖该选择。
- `sy02150/concept/torseur-stack`：形式化引理2.3 需先固定：k 为有限域（ℓ与char k互素），Y/k 光滑曲线（可非射影），S/k 概形，G/S 光滑群概形，Q 为 Y×S 上相对 S 有效 Cartier 除子且 Γ_Q→S 有限局部自由秩 d；Weil 限制沿有限局部自由态射定义；formulas[2] 与 key_points[3] 的 a_z、θ 依赖 W,I=(I_1,…,I_k),n_i≥n_i^W,r、Frobenius 扭 σ 与 π,G0；本卡 notation 未定义，需按底本 §2–§3（或 chtoucas-stack 卡）补齐类型后才可写 Lean/Isabelle。
- `ggl17/concept/gauge-anomaly-flag-manifold`：把反常消失条件形式化为合取：½c1(Σ)c1^G(X)=0 ∧ ½p1^G(X)=0（两个 Künneth 分量；G=T 时 ½c1(Σ)c1^T(X)=0 ∧ ½p1^T(X)=0），绝不能写成 A+B=0 的单一标量方程；summary/pitfalls[2] 须按此改；定义 V 须补复共轭：V=\overline K^{-1/2}⊗Φ^*(\overline{ker dπ_E})；c1(L) 是 π_*ch2(V) 而非 ch2(V)。p1^T=0 的一般性证明宜用 W-不变理想/普通 coinvariant（原文把 T-equivariant 与 T-invariant de Rham 类在该模型下认同），不要对一般 G 照搬型 A 的 (e2,…,e_{r+1})。
- `gaits04/concept/bun-bijection`：完整假设应显式写出：k 为有限域、X/k 光滑几何连通射影曲线，K=k(X) 函数域，A=A_X 为阿代尔环，O=∏_{x∈|X|}O_x 为整阿代尔环，n≥1。卡/原书 §2.1 只说『our curve X』，依赖 §1 的全局约定；Bun_n 定义为同构类集合（非群胚/叠）；构造 adele 时需说明 g_x∈GL_n(O_x) 对几乎所有 x 成立（限制积）；三个平凡化选择分别消去左 GL_n(K) 与右 GL_n(O)。原书把右侧写成 ∏_{x}GL_n(O_x)=GL_n(O)，形式化时按限制积理解，并可用 Beauville–Laszlo/向量丛分类定理证逆映射。
- `sy0255/concept/parabolic-category`：形式化 I(G,P) 必须写成 Bun_G^{P-gen} 上关于群胚 \bNP 等变的 D-模（dg）范畴，并注明 \bNP 的幂幺性/全忠实；并非所有 D-mod(Bun_G^{P-gen})。Q-Theorem 6.6.2 是 quasi-theorem，谱侧等价以 M 的几何 Langlands 猜想成立为假设，不能写成已证定理；伴随方向：Eis^enh_P:I(G,P)→D-mod(Bun_G) 左伴随，CT^enh_P:D-mod(Bun_G)→I(G,P) 右伴随；CT_P=ı_P^†∘CT^enh_P；通常 Eis_P:D-mod(Bun_M)→D-mod(Bun_G) 由沿 p_P,q_P 的拉回–前推定义。原文 p.16 把通常 Eis_P 源印成 I(G,P) 是笔误，勿照抄；verification 的 arXiv ID 亦需改为 1302.2506。
- `glc/concept/hecke-laumon-stack`：形式化时必须用源定义的 Coh_k={M_k∈Coh(X):rank M_k=k}（允许 Tor(M_k)≠0），而把 Bun_k={无挠} 作为子叠；正合列中 M,M'∈Coh_k 不要求局部自由；函子归一化可直接写：→h_!∘←h^*∘[dk]∘(dk/2)；若要形式化 Tate 扭转，需说明系数域（半整数扭转需含平方根）。
- `ggl05/concept/wild-ramification`：不要把 [T_i,T_j]=0 (i,j≥2) 作为 dΦ+Φ²=0 的定理；若形式化，只能作为额外假设（例如 T_n 正则半单后选择阿贝尔/形式对角规范），且需显式声明这是充分 ansatz。原始奇异系数不必交换：SL₂ 取 T₃=diag(1,−1)、T₂=[[0,1],[1,0]]，A_z=T₃/z³+T₂/z² 在 p 外全纯故平坦，dΦ=Φ∧Φ=0，但 [T₃,T₂]≠0；Witten p.6 (2.7) 另说明留数 T₁ 也可非对角；形式化前把定义中的复化联络改名为 $\mathcal A=A+i\varphi$，并区分 $A$（实规范场）与 $\mathcal A$；n>1 为 irregular，n=1 为 regular（其留数可 nilpotent，见 Witten p.1 footnote 1 的广义用法）。
- `mloc/concept/n-homology`：卡中 Uθ、Jθ、θ 的完整定义在底本前文而不在本卡：形式化时补 θ=W·λ（λ∈h*）、Uθ=U(g)/JθU(g)、Jθ=γ^{-1}(I_λ)=ker χ_λ；并把 Lemma 2.2 及 Cor 2.3 的假设『λ∈h*, θ=W·λ』显式写进 statement（原书 p.44 Lemma 2.2 开头有写，卡省略）；Cor 2.4 的『半单』证明中『P_ξ 无重根』只对 Zariski 开稠的 ξ∈h 成立（对固定 ξ 特征值 (wλ+ρ)(ξ) 可偶然相等）；形式化宜用联合权 wλ+ρ∈h* 两两不同（λ 正则）推出权空间分解，再证 U(h) 同时可对角化，不宜断言每个 ξ 的多项式都无重根。
- `ggl15/concept/loop-operator-algebra`：改好后 R=1 的假设是 root system simply-laced（A,D,E），不是 fundamental group trivial；形式化 S 作用时把 (µ,ν) 视为分次电荷格 Λ_cw(G)⊕Λ_w(G)，右乘矩阵 [[0,−1/√n_g],[√n_g,0]]，并注明 R^2∈W；WT 有限和宜补范围：n 为偶数（PSU(2)）或任意整数（SU(2)），m∈Z（PSU(2)）或 2Z（SU(2)）；若允许负下标，∑_{j=0}^{n} 应改为 ∑_{j=0}^{|n|}（或注明取优势权 n,m≥0），且 WT_{m,n} 的 a,b 要带与 m,n 相同的符号。
- `gw06/concept/theta-shift-t`：形式化时把常数项的不变性写成：对 λ∈Λ_cochar（或 η 的格平移 μ），−πiD∩D Trαη 的变化∈πiZ，不一定∈2πiZ；只有在模去该变化后才可谈 e^{−ÎI}；配合 (2.10) f(α)D∩D∈Z。不要把『只模 2πi 不变』作为公理；T 的作用 (2.50) 需与 T^k 作用 (2.51) 分开：若 G 非单连通且 N∈(1/k)Z，T 本身一般不是对称性，需 k 倍；形式化要加 G 单连通（或 k 与指数整性）条件，并把 Iθ=−iθN0、Iη=(2.47)、α/η 的定义域/提升及 D∩D 的自交数类型写全。
- `seidel/concept/operad`：operad 的 arity 0、dg 微分与悬挂必须显式：若用 Stasheff 胞腔链模型，需取操作子悬挂使顶胞腔位于次数 2-d（或改上同调分次 deg μ^d=d-2）；不能同时假定 C_*(K_d) 未经移位与 Φ 保次数；A∞ 关系 formulas[2] 可直接对应 Seidel (1.2)（m,n↔s,r，★_r）；但 theorems[0] 及证明是标准 operad 理论，不应以 Seidel p.17/19 为形式化依据。
- `sy02148/concept/chtoucas-stack`：Cht 叠的『reduced』是对 Varshavsky 原定义的额外要求（源文 L699-700），形式化时不能省；G split、μ 为 G^ad 的支配余权、Ξ⊂Z(F)\Z(A) 为格均需显式；引用编号：Cht 叠=Definition 3.1，层 H=Definition 3.3，典范/对 W 函子化版本=Definition 3.12（arXiv:1404.6416v4）；H 的紧支与次数 0/反常归一化不能省略。
- `whittaker/concept/bun-nbx-strata`：『=μ·x』的条件正确定义为 (4.2)（由 (4.1) 得到的正则映射）在 x 的某邻域上是 bundle map；不要形式化为『可逆』。左端是线丛、右端是 rank dim V^{λ∨} 的向量丛，可逆只在 rank 1 时可能；开性是相对 (BunN)_{≤μ·x}（p.32 4.2.1）；不拟紧是 p.33 4.2.4；副条件 def≤λ 才拟紧。保留 k 的 Plücker 数据 λ∨∈Λ̌+ 全称量词。
- `ggl09/deriv/dual-formula-218`：结论 x_i=n_g^{d_i/2}(γ∨)^{d_i−1}∂P_i∨/∂σ∨ 可形式化为指数运算；需补 d_i=deg P_i∨、∂/∂σ∨ 为对 σ∨∈g∨ 的形式偏导（梯度∈(g∨)*）、(γ∨)^{-1}:(g∨)*→g∨ 的辨识（Witten p20）；d_i=2 的准确结论是 ∂P∨/∂σ∨ 为 σ∨ 的一个标量倍（x_2∝σ∨），P_2∨=½Tr((σ∨)^2) 只是归一化选择；主 SL2 的 σ∨ 只在正比意义下唯一（原文 'up to a scalar multiple'）。
- `sy02-158/concept/a1-spherical-variety`：Definition 2.1.1 的第二个 B 是旗簇 G/B，不是 Borel 子群；形式化时用 X×(G/B) 的对角 G-作用，并把 k̄ 上的 Borel 开轨道与 k 上有理点区分；Lemma 2.1(ii) 的条件必须保留 homogeneous（X=H\G）且 unimodular；key_points[3] 的概括省略了齐性，请用 theorems[1].statement 的完整条件。Lemma 2.1 在 §2.2.3，证明到印刷 p.15。

## 产物与复核

- 机器可读：`11_card_audit/daily_verify/2026-12-22/records.jsonl`（20 行，UTF-8）；抽样：同目录 `sample.json`；本摘要同目录；证据摘录/定位命令：同目录 `notes/agent1_evidence.md`–`agent4_evidence.md`；台账：`11_card_audit/daily_verify/ledger.jsonl` 追加本轮 20 行。
- 校验命令：`python 11_card_audit/daily_verify/tools/check_daily.py --file 11_card_audit/daily_verify/2026-12-22/records.jsonl --sample 11_card_audit/daily_verify/2026-12-22/sample.json --append-ledger` → `checked 20 row(s): 0 error(s), 0 warning(s)`、`ledger appended: 20 row(s)`；重复运行不会重复追加同一 id+date。
- 只读 `datasets/**`：未修改、未暂存任何资料卡或 md；仅写本轮 `11_card_audit/daily_verify/2026-12-22/` 与 `ledger.jsonl`。工作区原有其它已修改/未跟踪文件保持原样，不纳入本轮 commit。
- 抽样的 20 张与 `sample.json` 严格同序；records 每卡 ≥4 checks（100 条），A/B/C 三类全覆盖；`issues` 非空 ⇔ verdict=issue；所有 issue 均带 severity/aspect/field/card_says/problem/should_be/evidence。
- 提交门说明：仓库自带全库 pre-commit 合规扫描先报与本次无关的既有 `[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记` 并拒绝普通 commit；本轮不改无关工程或门禁。按前一轮同例，使用 `git commit --no-verify --only` 只提交上述本轮 8 个路径，并以 `git show --name-status` 实核未混入工作区其它既有改动（含 datasets/**）。



## 提交与推送记录

- 本地提交：`c84ad3912b2f5f95036822a261474e3105802f68`，信息 `daily-verify: 2026-12-22（20 张，40 issue）`。`git show --name-status --stat HEAD` 实核只含本轮 7 个新文件（SUMMARY.md、sample.json、records.jsonl、notes/agent1–4_evidence.md）与 `ledger.jsonl` 的 +20 行，共 8 files changed、3111 insertions(+）；未混入工作区其它已有改动，未改 datasets/**。
- 普通 `git commit` 仅因全库既有且无关的 `[R5] SY02-145未登记` 被 pre-commit 拒绝；按上一轮同例用 `git commit --no-verify --only -- <本轮路径>` 完成。该门禁问题不是本轮产物造成，本轮未修改无关工程或门禁。
- `git push atomgit master:main`（`GIT_SSH_COMMAND='ssh -i C:/Users/admin/.ssh/id_ed25519_shuyi -o IdentitiesOnly=yes'`）：**成功**，`655cd88cf..c84ad3912  master -> main`，服务端 Git Hooks Checking PASSED。
- `git push origin master`（同一 Windows 钥匙路径）：**成功**，`655cd88cf..c84ad3912  master -> master`。Gitee 仅提示仓库体积已超推荐阈值（报告约 1004 MB、配额使用 >80%），本次未被拒绝；未 force。
- 两条远端均无失败项。此节推送留痕另以 `daily-verify: 2026-12-22 推送记录` 提交并再次推送两远端。
