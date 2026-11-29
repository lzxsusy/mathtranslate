# 每日核验 2026-11-28（补跑）

- 采样：20 张（`sample_daily.py --n 20`，`sample.json` 为 11-28 当日产物，确定性抽样，未手工换卡）。sample 的 seed/library_total 见 `sample.json`。
- 集分布：kw06 2、sy02-32 2、lawrge24 2、leanstmt 2；benzvi_glc、ggl10、raskin_glc、dmod、lbook04、pathintegral、ggl21、seidel、raskin_lcft、bdh、sy0530、sy0117 各 1（共 16 集）。
- 判定：**pass 8 / issue 10 / unverifiable 2**；共 17 条 issue（**critical 1、major 5、minor 11**）。
- 本轮性质：11-28 跑批中断，目录里只有 `sample.json` 与 `notes/agentA–D.json`（4 个 subagent 各 5 张的草稿），无 `records.jsonl`、无 SUMMARY、ledger 无 11-28 行。本次补跑：草稿合并 → lead 逐条复核 → 修正后落盘。

## ⛔ 立即处理

| 卡 | 问题 | 证据 |
|---|---|---|
| `lawrge/concept/derived-satake` | 定理 7.10 的结论被写反：原文 **symmetric monoidal** equivalence，卡写「作为幺半（monoidal）等价；**不是**对称幺半等价」，并在 `pitfalls[3]` 教读者「不要把定理 7.10 引成对称幺半等价」、在 `verification.note` 记「按 audit-b 降为 monoidal」 | `08_source_code/SY02-15_相对朗兰兹对偶/工程文件/work/原文/ch07.txt:253-255` 逐字：「Theorem 7.10 (Derived Geometric Satake). There is an equivalence of **symmetric monoidal** categories Shv(Gr) ∼= IndCoh(Ωˇg/Ǧ) = QCoh(ǧ∗[2]/Ǧ).」（PDF p.37） |

## 页码口径（实测，非沿用 README）

- PDF 页 = 印刷页：`fln.pdf`（FLN 讲义，p.13/33/36/41 引文均按此命中）、`benzvi.pdf`（arXiv:2605.23167v1，34 pp.）、`bdh.pdf`（p.240 = §7.2.4）、`ggl10.pdf`（p.118/121 命中）、`raskin_glc.pdf`（18 pp.，p.12 = 定理 4.1.2）、`kw06.pdf`（PDF = 印刷 + 1，PDF51 页脚印 50）、`dmod.pdf`（PDF = 印刷 + 6）。
- `gw0804.pdf`（Gaiotto–Witten, arXiv:0804.2902v2）：PDF = 印刷 + 1（PDF p.45 = 印刷 44）。
- `raskin_lcft.pdf`（18.786 notes，118 pp.）：印刷 = PDF − 4；`sy0530` 底本（Birkhäuser 2016）：印刷 = PDF − 10，`ch02.txt` 自带 `=== PDF p.98 | folio 88 ===` 标记，可直接对页。
- `lbook04`：仓内 `lbook.pdf` 损坏；替代扫描件 283 页，PDF p.9 = 印刷 1（+8），末页 PDF 283 = 印刷 281（+2）——底本缺 6 页，页差 8→2 递减（`ch00_preface.tex:7` 明言）。
- `leanstmt` 两卡（gno1977-s02、witten2015-s04）：n_sources=0，无外部 PDF 可对页，判 unverifiable。

## 校验

- `python 11_card_audit/daily_verify/tools/check_daily.py --file 11_card_audit/daily_verify/2026-11-28/records.jsonl --sample 11_card_audit/daily_verify/2026-11-28/sample.json` → **0 error、0 warning**。
- 17 条 issue 的 `card_says` 全部按「去空白后为卡文件原文子串」由 `check_daily.py` 逐条校验；`evidence.quote` 全部由 lead 回一手件定位（命中即记）：`fln.pdf` p.13/33/36/41、`benzvi.pdf` p.2/3/13/22、`bdh.pdf` p.240、`ch07.txt:253`、`ch10.txt` p.51、`ch02.txt` p.98/101/102（含 folio 标记）、`ch12_raw.txt`「PDF PAGE 283 (BOOK 281)」、`booksrc.txt` 目录、`ch00_preface.tex`、`lecture09.tex`、`gw0804.pdf` p.45。
- pass 卡抽验：`ggl10/concept/volume-conjecture` 的 p.118/121 三处 quote 命中；`raskin_glc/concept/geometric-satake` p.12 定理 4.1.2 命中。
- 复核中改判/调整：`bzg`、`ggl21` 两条 issue 原本缺 `aspect` 字段（补齐为 `sources`）；`lawrge/derived-satake` 的 `problem` 补一句「外部文献只证 monoidal 的说法可作 remark 保留，但不得据此否定定理 7.10 本身的表述」。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | bzg/concept/glc-overview | sources[0] | major | 出处指向 §1 p.3（谱定理 §1.1 的一般叙述，Bun_G/Loc/IndCoh/Hecke 一个都不出现），真正的 GLC 陈述在 §2.5 p.13，IndCoh_N 修正在 §5.1 p.22 | `benzvi.pdf` p.3「1.1. The Spectral Theorem」；p.13「2.5. Finally, the GLC. … There are equivalences of categories」；p.22「Shv(Bun_G) ≃ IndCoh_N(Loc Ǧ)」 |
| 2 | bzg/concept/glc-overview | key_points[3] | minor | 原文是「三篇论文 + 一部两卷专著」，卡写「2024 年五篇论文」 | `benzvi.pdf` p.2「This proof is laid out in what amounts to three papers [GR24a, ABC`24a, GR24b] and a two-volume monograph [ABC`24b, CCF`24]」 |
| 3 | sy32/concept/bun-g | definition.text | major | (2.3) 分解的是 **κ-点集合**，不是「Bun_G 的连通分支由 ker¹ 参数化」；且 G=GL_n 时 ker¹=0 而 Bun 按次数有无穷多分支，命题一般不成立 | `fln.pdf` p.13「L'ensemble de ses k-points est une réunion disjointe des espaces des doubles classes (2.3) Bun_G(κ) = ⊔ …」 |
| 4 | lbook04/concept/all-map | sources[0].pdf_pages | minor | 底本扫描件 283 页且页差 8→2 递减，[9,289] 超出实际页数 | `ch00_preface.tex:7`「底本 PDF 与印刷本相比缺 6 页，故 PDF 页与印刷页之差从 8 逐段递减到 2」；`ch12_raw.txt`「===== PDF PAGE 283 (BOOK 281) =====」 |
| 5 | lbook04/concept/all-map | sources[0].anchor | major | section 写「导论」（原书序）、pages 是全书 1–281，anchor 却指向第 1 章正文（`ch01.tex:1-40`），按 B4 无法支撑「全书地图」的断言 | `ch01.tex:1`「\chapter{L 函数的初等理论 I}」；原书序在 `ch00_editors_preface.tex`（述及 12 章分工） |
| 6 | lbook04/concept/all-map | key_points[0] | minor | 「前五章：zeta→Dirichlet→Dedekind→Hecke→Artin」与实际章目不符（ch3 是经典自守形式、ch4 是 Artin、ch5 是椭圆曲线） | `booksrc.txt` 目录：ch3 Classical Automorphic Forms p.39、ch4 Artin L Functions p.73、ch5 L-Functions of Elliptic Curves… p.89 |
| 7 | **lawrge/concept/derived-satake** | theorems[0].statement | **critical** | 定理 7.10 结论写反：原文 symmetric monoidal，卡写「monoidal，不是对称幺半」，并据此改 pitfalls 与 verification.note | `ch07.txt:253-255`「There is an equivalence of symmetric monoidal categories」 |
| 8 | sy32/concept/integrale-orbitale-stable | definition.text | major | 稳定轨道积分是「各共轭类代表上轨道积分之和」，无转移因子权重；卡写「按转移因子加权求和」，与自身 formulas[1] 的 Σ 也矛盾 | `fln.pdf` p.33「Prenant la somme de ces dernières intégrales sur des représentants des classes de conjugaison dans la classe de conjugaison stable de γ …」 |
| 9 | sy32/concept/integrale-orbitale-stable | definition.text | minor | 几何积分=稳定轨道积分的式子是 (3.31)，卡写成 (3.32)（(3.32) 是 θ_v 的定义） | `fln.pdf` p.36「(3.32) θv(a;s) = Lv(s,σT/G)|Δ(t)|v Orb(tst,fv), s ≥ 1」 |
| 10 | sy32/concept/integrale-orbitale-stable | sources[0].section | minor | pages [41,41] 的 quote 在 p.41，但 p.41 属 §4（lemme 4.1、(4.4)、(4.5)），§3.5 在 p.36–37 | `fln.pdf` p.41「(4.5) q−dim T|T(κv)| = L(1,σT)−1」；§3.5 式子在 p.36 |
| 11 | ggl21/concept/sourced-nahm-equation | sources[1].quote | minor | 引文漏掉 Δ（及向量箭头），源文是 "The jump ∆X~ in crossing y = 0 obeys" | `gw0804.pdf`（arXiv:0804.2902v2）p.45「The jump ∆X⃗ in crossing y = 0 obeys」 |
| 12 | raskin_lcft/concept/hilbert-theorem-90 | theorems[0].proof.steps[1] | major | 范数条件写成迹条件：Hilbert 90 是 N(x)=∏σ_i(x)=1，卡写「∑σ_i(x)=1（和除以 n）」；且该步推不出 step 3 的 x=y/σy（proof.status 却标 complete） | `lecture09.tex:37-38`「取 x∈L 并设 N(x)=1。则 H_x 的特征多项式为 t^n−1」；`:32-34` 引理 9.5 H_x(y)=x·σ(y) |
| 13 | bdh/concept/omega-complex-d-quasi-isomorphism | sources[0].pages | minor | pages [238,239] 只覆盖 7.2.1–7.2.3，卡用到 7.2.4（p.240）–7.2.7（p.242）；第二条 [246] 亦未覆盖 7.3.2（p.245） | `bdh.pdf` p.240「7.2.4. Lemma. For any D-complex M the canonical morphism DΩM → M is a quasi-isomorphism.」 |
| 14 | lawrge/deriv/dual-group-assembly | result | minor | 例 10.15 的对象是 X=PGL₂^diag\\PGL₂³，不是 X=G（X=H、G=H×H 是例 10.14） | `ch10.txt` p.51「Example 10.15. When X = PGLdiag₂\\PGL₃² then ǦX = Ǧ」 |
| 15 | sy0530/concept/real-fundamental-group | theorems[0].statement | minor | 命题 2.2.8 只给良定义同态与 ker α=π₁（及正规性），没有断言 α 满射；满射性属命题 2.2.12 | `ch02.txt` PDF 98/印刷 88「There is a well-defined group homomorphism … whose kernel is … = π1(X;x)」；PDF 102/印刷 92「it only remains to prove that α is surjective」 |
| 16 | sy0530/concept/real-fundamental-group | theorems[0].source | minor | 命题 2.2.8 的陈述在印刷 p.88，卡写「印刷页 87」（pdf_pages 自己记的是 PDF 98 = 印刷 88） | `ch02.txt`「=== PDF p.98 | folio 88 ===」后接 Proposition 2.2.8 |
| 17 | sy0530/concept/real-fundamental-group | sources[0].pages | minor | pages 只到 88，但卡的定义用 Definition 2.2.10（印刷 91）、key_points 用命题 2.2.12（92）、theorems[1] 用定理 2.2.21（98–100） | `ch02.txt`「=== PDF p.101 | folio 91 ===」后接 Definition 2.2.10 |

## unverifiable

- `leanstmt/gno1977-s02`（confidence=medium）：Lean 语句有 `certified` 记录（Lean 4.36.0 + mathlib d33c49ca），但 `n_sources=0`，对「GNO 1977」原文无一手件（仓库内无该 PDF，arXiv 无对应预印本），数学原文的定理号/页无法核；卡内 statement 与 Lean 语句自洽，只能作内部检查。缺什么：GNO 1977 原文（Nuclear Physics B 126）或可引用的出版社预览页。
- `leanstmt/witten2015-s04`（confidence=medium）：同上（Witten 2015 §2.6 系列陈述，Lean 认证在，n_sources=0）。注：同系列 `witten2015-s02`（11-29 轮）已找到 arXiv:1506.04293v3 并核出 §2.6.6 在印刷 p.18–19，s04 可循同一底本补源。

## 本批可形式化提示

- `lawrge/concept/derived-satake` 修正对称性后，定理 7.10 是「Shv(Gr) ≃ IndCoh(Ωǧ/Ǧ) 作为**对称**幺半范畴等价」——对称性正对应下文 `Sym ˇt[2]^W = H*_{G(O)}(pt)` 的 E_∞ 结构，是形式化时可以先立的接口。
- `sy0530/concept/real-fundamental-group`：命题 2.2.8（ker α=π₁）+ 命题 2.2.12（α 满射）应拆成两条 Lean 陈述，合起来才有正合列 1→π₁→π^R₁→Z/2→1。

## 备注

- 本轮是补跑：草稿由 4 个 subagent 产出，**lead 已逐条复核** 17 条 issue 的 `card_says` 与 `evidence.quote`（并补齐 2 条缺失的 `aspect`），未直接拼接子代理结论；pass 卡另抽验 2 张。
- `datasets/**` 零改动；本轮 commit 只含 `11_card_audit/daily_verify/2026-11-28/` 与 `ledger.jsonl`。
- `notes/` 下 4 份草稿与 `build_agentD.py` 作为过程件保留在同一目录，不入 ledger。
- 工作树 playbook 仍是 126 行的「漂移监控」改写版（与 HEAD v1.0 不一致），本轮同样按 **HEAD v1.0** 的 §7 schema / §10 模板执行。
- 一手件临时目录：`C:\Users\admin\Downloads\pdfwork\`（gw0804.pdf 等），未入库。
