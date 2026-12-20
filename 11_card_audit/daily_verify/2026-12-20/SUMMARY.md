# 每日核验 2026-12-20

## ⛔ 立即处理

- `kshms/concept/dfn-07-nonunital-a-inf-pre-category`：显式 A∞ 复合方程的求和范围错位，外层 `m_i` 实收 `i+1` 个实参，连 `n=0 ⇒ m₁²=0` 都不成立；须改为 `i+j=n+2, 0≤l≤i−1`（原作者 e-print 也带同一笔误，不能照抄）。
- `sy29/concept/cartier-divisor-from-untilt`：`Π⁺(ξ)=∏φⁿ(ξ)/π` 的函数方程被写成 `φ(Π⁺)=(ξ/π)Π⁺`，独立重算应为 `(π/ξ)Π⁺`；另 `Nξ` 的权条件漏了 `ξ`。前者是 arXiv v1 自带排印/推导错误而卡逐字继承，仍不能直接喂给形式化。

## 总览

- 采样：20 张（常规 20、补样 0；全库 3818 张，近 365 天台账已核 378 张，候选池 3440 张≥20）。集分布：kw06 1、kshms 2、ggl38 1、seidel 1、geoq 1、sy02-29 1、ggl07 1、dmod 1、sy0363 1、hav04 1、pchar 1、sy0238 2、hausel22 1、dg02 1、lbook04 1、whittaker 1、sy02-32 1、witten09 1。
- 结果：**pass 4 / issue 16 / unverifiable 0**（张）。
- issue 卡共 16 张，含 **43 条 issue 记录**：critical 2、major 8、minor 33；最高 severity：**critical**。
- 判定口径：每条 issue 只针对一个字段/根因；同卡多字段分别列出。仅记录，不改 `datasets/**` 的卡与 md。
- 证据：全部 20 张均有可核一手文本；95 条 issue evidence 的 quote 均经 NFKC/去连字/去空白后在实际引用的作者 TeX、原 PDF 或原书 OCR 文本中命中，`card_says` 均经 `check_daily.py` 校验为原卡 JSON 子串。
- 校验器：`checked 20 row(s): 0 error(s), 0 warning(s)`。

## 页码口径（本批涉及）

- `kw06`：KW2006 本地 `kw06.pdf`，PDF 页 = 印刷页 + 1（卡引印刷 70/71/76–77 = PDF 71/72/77–78）。
- `kshms`：原 arXiv PDF 页脚 = 印刷页（p.25=Definition 7）。`ggl38`：Bourbaki PDF/印刷同页（p.24/25）。`sy02-29`：Fargues PDF=印刷，偏移 0。`pchar`：Chen–Zhu PDF=印刷 p.32。`sy0238`：Anschütz PDF=印刷。`dg02`：Donagi–Gaitsgory PDF=印刷 pp.16–17。`whittaker`：Gaitsgory PDF=印刷 pp.32–33。`sy02-32`：FLN PDF=印刷 p.4/9/14。`witten09`：Witten PDF=印刷 pp.21–22。
- `ggl07`：本集 `pages` 明确是 PDF 页；arXiv:0902.0948v2 PDF=印刷+1，故卡 [6]/[10]/[20] = 印刷 [5]/[9]/[19]。
- `seidel`：原书 PDF=印刷+8；印刷 p.3=PDF p.11（Introduction），§1 Definitions 从 PDF p.16（印刷 p.8）起，bar-convention 在 PDF p.17（印刷 p.9）。
- `geoq`：中文项目 `ch05a.tex` 的 `% [原文 p.251/252/253]` 为原书印刷页；本集 `pdf_pages=pages+1`。`sy0363`：HMV 印刷页=PDF−1（PDF3 页脚2；PDF10 页脚9；PDF11 页脚10）。
- `hav04`：中译 `zh.pdf` PDF=印刷+13（PDF339 页脚326；PDF340 页脚327）；英文原版 PDF349 页脚335 为定理。`hausel22`：正式 ICM PDF=印刷−2227（PDF10=2237，PDF11=2238，PDF14=2241，PDF15=2242）。
- `dmod`：英文原 `dmod.pdf` 印刷=PDF−6（PDF19/20=印刷13/14）；卡 `book` 所指中译校订成品为 PDF17/18，卡 `pdf_pages` 误沿英文物理页，已列 minor。
- `lbook04`：卡 `pages` 为原书印刷页；工程原书 OCR 标 PDF=BOOK+4（BOOK140=PDF144）。本地 `lbook.pdf` 尾损，核验用逐页 OCR 原书文本、译本 TeX、原页图线索交叉完成。

## issue 清单（43 条，按卡序）

| # | 卡 id | 字段 | severity | 一句话 | 首要证据 |
|---:|---|---|---|---|---|
| 1 | `kshms/concept/dfn-07-nonunital-a-inf-pre-category` | `formulas[2]` | critical | 显式 A∞ 关系式的求和指标与内层上界错一位 | Kontsevich–Soibelman arXiv:math/0011041v2 e-print mirror-final-2.tex:1403（m_n 的元数；本地 %TEMP%\dv1220_kshm… |
| 2 | `ggl38/concept/fractional-hecke-eigensheaf` | `sources[0].section` | minor | 第一条 quote 在印刷p.24，属于§6.1 Geometric Endoscopy（§6.1 从p.22起，§6.2 标题直到p.25才出现），不是§6.2 | Frenkel-2009-GaugeTheoryAndLanglandsDuality_0906.2747.pdf（arXiv:0906.2747v1，本地 Desktop/01_译注工程/威腾讨论班_第二… |
| 3 | `ggl38/concept/fractional-hecke-eigensheaf` | `sources[1].section` | minor | 第二条 quote（the fractional Hecke property）也在印刷p.24的§6.1 Geometric Endoscopy，不是§6.2 | Frenkel-2009-GaugeTheoryAndLanglandsDuality_0906.2747.pdf（arXiv:0906.2747v1，本地 Desktop/01_译注工程/威腾讨论班_第二… |
| 4 | `ggl38/concept/fractional-hecke-eigensheaf` | `sources[2].section` | minor | 第三条 quote 在印刷p.25，但位于§6.2标题之前的§6.1末尾；全文没有§6.3（只有6.1 Geometric Endoscopy 与6.2 S-duality of more general boundary conditions） | Frenkel-2009-GaugeTheoryAndLanglandsDuality_0906.2747.pdf（arXiv:0906.2747v1，本地 Desktop/01_译注工程/威腾讨论班_第二… |
| 5 | `ggl38/concept/fractional-hecke-eigensheaf` | `theorems[0].proof.steps[0].why` | major | 该“why”含假的表示论断言 | Frenkel-2009-GaugeTheoryAndLanglandsDuality_0906.2747.pdf（arXiv:0906.2747v1，本地 Desktop/01_译注工程/威腾讨论班_第二… |
| 6 | `ggl38/concept/fractional-hecke-eigensheaf` | `theorems[0].name` | minor | 名称把式号与概念混同 | Frenkel-2009-GaugeTheoryAndLanglandsDuality_0906.2747.pdf（arXiv:0906.2747v1，本地 Desktop/01_译注工程/威腾讨论班_第二… |
| 7 | `seidel/concept/a-infinity-algebra` | `sources[0].pages` | minor | 原书印刷p.3（PDF p.11）是 Introduction，不是§1，也不含 A∞定义；§1 Definitions 从印刷p.8（PDF p.16）起，卡自己在 pitfalls[1] 引用的 bar-convention 注(iv) 在印刷p.9（PDF p.17） | Seidel, Fukaya Categories and Picard–Lefschetz Theory（原书334页；PDF=印刷+8）PDF p.11=印刷 p.3 |
| 8 | `seidel/concept/a-infinity-algebra` | `sources[0].anchor` | minor | anchor 的页码范围与节归属同错：p.3是Introduction，§1 Definitions 只在印刷p.8起，bar-convention 在p.9 | Seidel, Fukaya Categories and Picard–Lefschetz Theory（原书334页；PDF=印刷+8）PDF p.11=印刷 p.3 |
| 9 | `seidel/concept/a-infinity-algebra` | `theorems[0].source` | minor | 定理“最低阶 A∞关系”的来源页错位：p.3是Introduction；定义/式(1.1)–(1.2)在p.8，bar-convention在p.9 | Seidel, Fukaya Categories and Picard–Lefschetz Theory（原书334页；PDF=印刷+8）PDF p.11=印刷 p.3 |
| 10 | `seidel/concept/a-infinity-algebra` | `provenance_note` | minor | provenance_note 重复同一页码偏移：定义不在p.3而在p.8；Remark1.1(i) 非含幺=p.8，其完整 Remark 与 (iv) bar-convention 在p.9；p.7是 Introduction 末页，不属§1 | Seidel, Fukaya Categories and Picard–Lefschetz Theory（原书334页；PDF=印刷+8）PDF p.11=印刷 p.3 |
| 11 | `geoq/concept/symplectic-group` | `definition.text` | minor | 定义中把分块矩阵 φ=[[A,B],[C,D]] 的左下块 C 误排成集合符号 \mathbb C（黑板粗体 C），成了一个把域当作矩阵元的类型错误 | 08_source_code/SY07-03_量子力学与几何/源码/chunks/ch05a.tex:67-71（原书印刷p.251§5.1.1） |
| 12 | `sy29/concept/cartier-divisor-from-untilt` | `formulas[1]` | critical | 函数方程的因子取了倒数 | Fargues arXiv:1602.00999v1 e-print Geometrization_review.tex:1140-1142（%TEMP%\vb_src\1602.00999\） |
| 13 | `sy29/concept/cartier-divisor-from-untilt` | `definition.text` | major | N_ξ 的权条件写错 | Fargues arXiv:1602.00999v1 e-print Geometrization_review.tex:1155 |
| 14 | `sy29/concept/cartier-divisor-from-untilt` | `key_points[0]` | minor | 方程编号引错：Fargues v1 中 Γ(Xad,Lξ(d))⊂O(Y)[1/ξ]^{φ=π^d} 是式 (6)，不是式 (5) | fargues_1602.00999.pdf PDF p.14（页眉14，偏移0） |
| 15 | `sy29/concept/cartier-divisor-from-untilt` | `sources[3].quote` | minor | 引文删掉了目标的下标：原文命题1.31的 TeX 是 X^{ad}_{R,R+}，卡只写 Xad | Geometrization_review.tex:1176 |
| 16 | `ggl07/concept/d3-probe-tn-quotient` | `sources[1].section` | minor | §2.3 的原文标题是 “A More Concrete Approach”，不是 “The Brane Construction” | Witten arXiv:0902.0948v2 e-print TNsx.tex:279；PDF印刷p.6/PDFp.7 显示同名小节 |
| 17 | `ggl07/concept/d3-probe-tn-quotient` | `sources[2].section` | minor | §2.5 的原文标题是 “Review Of Hyper-Kahler Quotient Construction”，没有 “Hyper-Kahler Quotients” 这一节名 | Witten arXiv:0902.0948v2 e-print TNsx.tex:784；PDF印刷p.18/PDFp.19 显示同名小节 |
| 18 | `ggl07/concept/d3-probe-tn-quotient` | `summary` | minor | 记号漂移：卡的 definition 区分有限维模空间 W 与带平坦度量 (2.9) 的环境空间 \mathcal W，并写 W=\mathcal W///G；摘要却写成 W///G，把商空间当成被商的空间 | Witten arXiv:0902.0948v2 e-print TNsx.tex:420,432 |
| 19 | `dmod/concept/dimension-theory-of-filtered-modules` | `summary` | major | 摘要把 d_λ 与 e_λ 两条结论都写成“对正合列可加”，是错的，且与卡内命题3.9、命题3.10及 pitfalls 相矛盾 | 08_source_code/SY07-10_D-模的代数理论讲义（Miličić）/源码/chapters/chap1.tex:474 |
| 20 | `dmod/concept/dimension-theory-of-filtered-modules` | `sources[0].pdf_pages` | minor | sources[0].book 明写中译本（校订批注本），其 pdf_pages 却填 [19,20]，那是英文原始 dmod.pdf 的物理页（PDF19/20=英文印刷13/14） | 08_source_code/SY07-10_D-模的代数理论讲义（Miličić）/成品/D-模代数理论讲义-校订批注本.pdf PDF p.17（页脚印刷p.13） |
| 21 | `sy0363/concept/e-string` | `key_points[3]` | major | 过度概括了 g_3：作者原文先说自交数 −9、−10、−11 的曲线都有小瞬子，随后明确以 “For example, in the n=9 theory” 引出 y²=x³+g₃(z′)z⁵，且 g₃ 是三次多项式 | 08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码_原文/onezeroFINALv3.tex:383-389 |
| 22 | `sy0363/concept/e-string` | `verification.checks[2].asserts` | minor | verification 并非陈旧，而是和当前 key_points[3] 重复同一过度概括：它把原文只对 n=9 写出的 g₃(z′) 断言当成 supports | onezeroFINALv3.tex:386-389 |
| 23 | `hav04/concept/honda-tate-theorem` | `sources[0].page_note` | minor | page_note 说定理陈述延续到 p.327，实际中译 PDF p.340（页脚印刷 p.327）开头已是定理后的注文，不是定理陈述 | 08_source_code/SY02-82_调和分析迹公式与志村簇（Clay 4）/成品PDF/zh.pdf PDF p.340（页脚印刷 p.327） |
| 24 | `hausel22/concept/equivariant-multiplicity` | `sources[0].anchor` | minor | 该锚点把定义3.4错写成公式(3.4)，并把它放到印刷p.2238 | HauselICM-arxiv.tex:599-601 |
| 25 | `hausel22/concept/equivariant-multiplicity` | `sources[0].pages` | minor | 该来源条目的 pages=[2238,2238] 不覆盖定义3.4及其 m_E(t) 公式：二者在印刷p.2237（PDF p.10） | HauselICM-arxiv.tex:599-601（定义3.4未编号显示式） |
| 26 | `hausel22/concept/equivariant-multiplicity` | `sources[1].anchor` | minor | 页码p.2238对定理3.5是对的，但编号写成公式(3.5)错了 | HauselICM-arxiv.tex:604-606（未编号定理3.5的编号由环境自动生成） |
| 27 | `hausel22/concept/equivariant-multiplicity` | `theorems[0].source` | minor | 定理所在页p.2238正确，但定位符 eq (3.4) 错：定理是 Theorem 3.5；原文公式(3.4)是印刷p.2241上的支配序分解，与等变重数无关 | 11-Hausel_Enhanced_mirror_symmetry_Langlands_dual_Hitchin_systems_ICM2022.pdf PDF p.11 = 印刷 p.2238 |
| 28 | `hausel22/concept/equivariant-multiplicity` | `key_points[3]` | minor | 定义3.11的节号错 | HauselICM-arxiv.tex:652 |
| 29 | `hausel22/concept/equivariant-multiplicity` | `pitfalls[0]` | minor | 同 key_points[3]：这里指的定义3.11在§3.3、印刷p.2242，不在§3.2 | HauselICM-arxiv.tex:652 |
| 30 | `dg02/concept/lemma-5-4` | `key_points[0]` | major | 这个逐根「或」等价不成立 | 08_source_code/SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）/工程文件/work/底本.pdf PDF/印刷 p.16 §5.3 |
| 31 | `kshms/correction/p25-dfn7-subscript` | `sources[0].anchor` | minor | 锚点行号 207-215 落在译本的另一定义（拟同构，定义 9）上，不是定义 7 的复合方程 | 08_source_code/SY01-25_同调镜像对称与环面纤维化/源码/chunks/ch04.tex:147-148（UTF-8 逐行读取） |
| 32 | `lbook04/concept/ch7-cuspidal-whittaker` | `annotations[0].text` | minor | 该背景注释把第 7 章 §5 的内容说成 zeta 积分表示，并声称没有 Whittaker 模型就连 Rankin–Selberg 与对称平方 L 函数都无从定义 | 08_source_code/SY02-24_朗兰兹纲领导论_全书中文译注/工程文件/work/en/ch07_raw.txt:858（BOOK p.149，原书 PDF 的 OCR 提取；£ 为 L 的 … |
| 33 | `lbook04/concept/ch7-cuspidal-whittaker` | `sources[0].pages` | minor | 卡片 definition.text 以尖点条件 (2.6) 开篇，但这正是原书 Definition 2.2（尖点自守形式空间由 (2.6) 定义）的内容，位于印刷页 140（PDF p.144；raw OCR 的 BOOK p.140 标头在行356，Definiti… | 08_source_code/SY02-24_朗兰兹纲领导论_全书中文译注/工程文件/work/en/ch07_raw.txt:356-360（PDF p.144 = BOOK p.140，OCR 提取） |
| 34 | `whittaker/concept/defect-stratification` | `definition.text` | major | 定义正文与 summary 都把除子 D 的次数写成 ⟨λ,λ̌⟩ | arXiv:1811.02468v6 e-print main.tex:3098（gzip 解压原文；PDF p.32 同） |
| 35 | `whittaker/concept/defect-stratification` | `sources[0].anchor` | minor | 三条来源的 anchor 都只写 :78，而该行仅是空的 \sssec{}；引文与正文在其后：第一条对应 :80-81，第二条（D 的次数句）对应 :95，第三条（不是局部闭嵌入、甚至不是代数叠）对应 :118-120 | 08_source_code/SY02-52_Whittaker范畴的局部与整体（Gaitsgory）/源码/chapters/04a_global.tex:78 |
| 36 | `whittaker/concept/defect-stratification` | `sources[2].pages` | minor | sources[2] 的引文（'is not a locally closed embedding... not even an algebraic stack'，即原文 Remark 4.2.3）在 arXiv:1811.02468v6 的 PDF 印刷第 33 页，不… | arXiv:1811.02468v6 PDF p.33（pdftotext -enc UTF-8 -f 33 -l 33 -layout） |
| 37 | `sy32/concept/groupe-lambda-h` | `formulas[2]` | major | 原文 FLN p.4 在展示 {A(π_v)}={ψ(A(π_{H,v}))} 后另起一行明确写 “pour presque tout v”（对几乎所有 v）；中译 s02-sec1.tex:24–26 也作“使得对几乎所有的 v 有” | FLN arXiv:1003.4578v2 e-print main.tex:368-372（PDF p.4同） |
| 38 | `sy32/concept/groupe-lambda-h` | `key_points[2]` | minor | 原文对 ^λHπ 不必是某个约化群的 L-群一事明确降级：先称其为 'une difficulté mineure'（次要困难），接着说 'Cela n'a aucune importance, mais il faut l'expliquer'（这无关紧要，只需解释） | arXiv:1003.4578v2 e-print main.tex:582-589（gzip 解压单文件；PDF p.9 逐字同） |
| 39 | `sy32/concept/groupe-lambda-h` | `pitfalls[1]` | minor | 原文的符号歧义讨论不在 p.16：PDF/印刷 p.14 的 §2（函数域几何侧）在说明 \bar{Q}_ℓ 嵌入 C 以使 q^{n/2} 有意义后写道 'Il y a donc une ambiguïté curieuse quoique familière de s… | arXiv:1003.4578v2 e-print main.tex:842-844（gzip 解压单文件；PDF p.14 逐字同） |
| 40 | `sy32/concept/groupe-lambda-h` | `sources[1]` | minor | sources[1] 不是一手或权威来源，而是本库另一张 rewritten 概念卡（规范 id 为 lbook04/concept/ch11-functoriality）；用内部资料卡充当 sources 违反只收一手/权威二手证据的口径，且不能为 ^λHπ 的专门定义佐证 | datasets/lbook04/cards/concepts/ch11-functoriality.json（UTF-8 原文） |
| 41 | `witten09/concept/gamma-k` | `pitfalls[1]` | major | 原文 p.22 给出 (L,L)=−∫_{TN_k}F∧F/4π²，并明确说在 Γ_k≅Z^k 下该二次型对应正平方和 y_1²+⋯+y_k² | arXiv:0905.2720v1 e-print main.tex:1491-1497（gzip 解压单文件；原 PDF p.22 同） |
| 42 | `witten09/concept/gamma-k` | `sources[0].pages` | minor | 卡片自己的定义正文（Γ_k 是反自对偶、平方可积曲率、连接在无穷远纤维上平凡的线丛）从印刷/PDF p.21 的 §5.4.1 末段就开始，跨到 p.22 才给出二次型、Γ_k≅Z^k、U(k) 权格与 (5.12)；provenance_note 也写 p.21–22 | arXiv:0905.2720v1 e-print main.tex:1485-1492（gzip 解压单文件；原 PDF p.21 末至 p.22 首） |
| 43 | `witten09/concept/gamma-k` | `definition.text` | minor | JSON 可解析，但 definition.text 的解析值里有三处写成两个反斜杠加 Gamma（字符串实际为 '\\Gamma_k'），即原 JSON 文件里是四个反斜杠；同一卡的 title、summary、key_points、formulas 都正确地只写一个反斜杠 | datasets/witten09/cards/concepts/gamma-k.json:14（UTF-8 原文子串） |

## unverifiable

- 无（0 张）。无不可访问到完全无法判定的卡；所有数学/公式/出处问题均有可定位一手文本。`lbook04` 原 PDF 本地损坏，但同工程原书 OCR 逐页文本与译本、原页图足以核对相关陈述，且已标明此限制。

## 本批可形式化提示

- **可直接作为起点（pass 4）**：`kw/concept/mirror-symmetry`（物理对偶前提显式化）；`pchar/remark/mult-action-identity`（固定 G/C/B/P 与对偶群 breveν）；`sy38/concept/strong-multiplicity-one`（保留“至多一个/等价类/有限 S”，存在性另加）；`sy38/concept/hecke-eigensystem`（T_S 可数维直接反证剩余域，删去 proof 中冗余的“有限生成域扩张”）。
- **critical/major 须先修定义/摘要（9 张）**：2 kshms 显式方程指标范围；3 ggl38 错误 O₂ 不可约分类论据；6 sy29 函数方程倒数与 Nξ 权；8 dmod 摘要把 d/e 写成可加；9 sy0363 把 g₃ 推广到 n=10,11；15 dg02 逐根 OR 假等价；18 whittaker 定义正文仍用错次数（pitfalls 已正确）；19 sy32 漏“几乎所有位”；20 witten09 二次型“负定”与正平方和矛盾。
- **minor-only（7 张，可带勘误使用）**：4 Seidel 页码/来源定位；5 geoq 左下块记号；7 ggl07 节名与 summary 记号；10 hav04 page_note；13 hausel22 公式/定理/节号定位；16 kshms 勘误卡 anchor；17 lbook04 漏定义页与背景注释错述 §5。
- 逐卡 `formalization_notes` 已写入 `records.jsonl`；特别提醒：Fargues 原文 v1 的 `ξ/π` 与 Kontsevich–Soibelman e-print 的 `i+j=n+1` 是作者源自带错误，不能因“原文如此”而原样形式化。

## 产物与复算命令

- `11_card_audit/daily_verify/2026-12-20/sample.json`：原样保留抽样脚本输出。
- `11_card_audit/daily_verify/2026-12-20/records.jsonl`：20 行、每卡 ≥3 checks 覆盖数学/来源/内部，issue 字段与证据完整。
- `11_card_audit/daily_verify/2026-12-20/notes/build_records.py`：从已逐条复核的发现组装记录并硬断言 `card_says`。`notes/make_summary.py`：仅从 records/sample 生成统计与下表。
- 校验复跑：`python 11_card_audit/daily_verify/tools/check_daily.py --file 11_card_audit/daily_verify/2026-12-20/records.jsonl --sample 11_card_audit/daily_verify/2026-12-20/sample.json --append-ledger`。
- 证据比对：对每条 quote 与所引作者 TeX/PDF 文本做 Unicode NFKC（折叠 ﬁ/ﬂ 等连字）并去全部空白后子串匹配；TeX 引文保持宏与大小写原样，PDF 仅作字形/换行归一，不改词、不补页码。

## 交付限制

- 本任务只读 `datasets/**`；以上修复建议均未落盘到卡或 md。原始抽样、records、SUMMARY、ledger 与 git 提交/推送结果由 lead 在最终回执汇总。
