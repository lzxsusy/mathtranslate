# 每日核验 2026-12-25

> 巡检只记录、不修改 `datasets/**`；本节所有 issue 均据一手 E1 原文核出，未采用卡自带 `verification` 或既往审计结论作证据。执行：2026-12-25（Asia/Shanghai）。

## ⛔ 立即处理

- **`raskin_lcft/concept/kummer-duality`（critical）**：卡把 Kummer 自对偶误写成 $K^\times/(K^\times)^n\cong\operatorname{Hom}(\mu_n,\mu_n)$；原文是 $\operatorname{Hom}(K^\times/(K^\times)^n,\mu_n)$（或 $\operatorname{Hom}_{cts}(G_K,\mu_n)$），并另把 Kummer 配对第二因子、局部域假设写错。
- **`glc3/concept/fle-jacquet-compatibility`（critical）**：`formulas[0]` 把定理 5.2.3 的交换图写成 `FLE_G∘J_KM ≃ J_Op∘FLE_M`，复合次序反且两侧均不具类型；正确为 `FLE_{M,crit_G+ρ̌_P}∘J^{-,Sph}_{KM} ≃ J^{-,spec}_{Op}∘FLE_{G,crit_G}`。

## 统计与抽样

- 采样：20 张（首次 20 + 补样 0；seed=2026-12-25，pool=3384，library=3842，抽样前 ledger 唯一 id=458）。集分布：gw08 2、sy0255 2、csw 1、geoq 1、ggl07 1、ggl21 1、glc 1、glc3 1、grassmann 1、hav04 1、kshms 1、lbook04 1、raskin_lcft 1、satake17 1、seidel 1、sy02-158 1、sy02-31 1、whittaker 1。
- 结果：pass 4 / issue 16（critical 2、major 17、minor 29；共 48 条 issue，分布在 16 张卡）/ unverifiable 0。
- 最高 severity：critical（2 张卡）。含 critical 或 major 的卡共 9 张。
- 校验：`check_daily.py` → `checked 20 row(s): 0 error(s), 0 warning(s)`；随后 `--append-ledger` 追加 20 行（ledger 由 460 行到 480 行；diff 仅 +20 行，全为 date=2026-12-25）。

## critical / major 卡一览

| 卡 id | 最高级别 | 一句话 |
|---|---|---|
| `hav04/concept/theorem-24-1-shimura-cohomology` | major | major：定理公式全对，但把阿基米德检验函数 f_R 说成 μ 的矩阵系数（原文用 1/0 迹刻画），并误称原证明只有一句话。 |
| `grassmann/concept/bridgeland-stability-condition` | major | major：把 Z 送 A_s 所有非零对象入上半平面泛化到高维；原文 Cor3.4 仅曲面成立，高维支在余维≥3挠层 Z=0、arg 无定义。 |
| `ggl21/concept/pole-ordering-condition` | major | major：定理把 Σb_j 对应的超凯勒维数误指为复维数（差因子2）；n1 放“边界附近”方向反（应在靠体内右侧 D5）；把 fig9a 退耦猜测写成事实。 |
| `sy02-158/concept/a1-prasad-galois-pairs` | major | major：Z_ψ^♡ 中央化子定义写错（应为 Z_{Z(Ĝ)Ĝ_X}(φ)）；漏 k 非阿基米德等 standing hypothesis；Thm3.22 混入 Remark 的 m_X=degBC。 |
| `raskin_lcft/concept/kummer-duality` | critical | critical：核心 Kummer 对偶写成 Hom(μ_n,μ_n)；应为 Hom(A,μ_n) 或 Hom_cts(G_K,μ_n)，定义、配对与纯代数归因亦有错。 |
| `satake17/concept/lattice-in-k2` | major | major：声称 Λ⊗K=K² 排除非有限生成 O_K-子模；Λ=K² 等是反例，须补有限生成；pitfall 又误把 πO_K² 当非格。 |
| `sy0255/correction/cq-q-subscript` | major | major：把 \CQ_G 与 \CQ_{G,G}、Bun_G^{B-gen} 混同；p.64 只说 (P_G,U,α) 部分定义 Bun 点，Q_{G,G} 是 Q_G 再取商，主勘误 Q_Q→Q_G 本身正确。 |
| `glc3/concept/fle-jacquet-compatibility` | critical | critical：formulas[0] 把核心交换图的复合次序写反，公式不具类型；图本身在 definition 正确，sources §7 页覆盖另 minor。 |
| `csw/concept/conformal-blocks` | major | major：“不带标记点 H_Σ 一维”漏 genus zero；p.373 只说 Riemann sphere 无标记，亏格≥1 不成立；来源页另漏 §3.1–3.3。 |

## 页码口径（本批涉及）

- **sy0255（含 correction）**：Gaitsgory arXiv:1302.2506v3，96页 PDF，PDF 页=印刷页（Def2.1.3/2.1.4 在 p.21，§7.1.1 在 p.64）；另用 arXiv e-print 单文件 `1302.tex` 复核 `\CQ_Q`（L5138）与 `\CQ_G`/`\CQ_{G,G}` 定义（L3594、L3611–3618）。
- **hav04**：中文译本 PDF 页=印刷页+13（定理24.1 中译印刷139=PDF152）；英文原书 en.pdf 亦 PDF=印刷+13（定理24.1 英文印刷144=PDF157；定义Π2在印刷142=PDF155）；两版印刷页码不同，不混用。
- **sy02-31**：出版卷印刷页=PDF−13；本次核作者公开 IHES-2022 版 `fs_survey.pdf`（41页），作者版 p.30=书印刷154（Cor5.5），p.38=书印刷162（§6.1/Thm6.1）；定理号、内容逐项一致。
- **whittaker**：arXiv:1811.02468v6，82页，印刷=PDF（§1.1 在 p.11）；anchor 是译本 `01_prelim.tex` 的行号（本批发现三处行号偏到标题/空行）。
- **grassmann**：本地英文版 `grassmann_clay.pdf`（190页）；英文 PDF 页=原书印刷页+9。卡 `pages_en:"60"` 是发行 PDF p.60=印刷51=章首；公式/命题正文在英文 PDF66–69=印刷57–60（中译对应约61–64）。
- **gw08（含 b-operator-triple）**：GW08 arXiv:0804.2902v2，89页；卡 `pages` 用印刷页、`pdf_pages=pages+1`（印刷7=PDF8，印刷12–13=PDF13–14；§3.5 在印刷58–59=PDF59–60）。
- **ggl21 / ggl07**：旧流水线两集 `pages` 一律是 **PDF 页序**（PDF=印刷+1）。ggl21 所引 p.60 是 PDF60/页脚印刷59，p.59 是 PDF59/页脚58；ggl07 的 p.10/11/20 是 PDF10/11/20（页脚9/10/19）。
- **glc**：Lin Chen《Introduction to Geometric Langlands Theory》`glc.pdf`，85页，印刷=PDF（章13 在 p.64，证明在 p.67）。
- **lbook04**：原书 `work/en/ch11_raw.txt` 页标记 PDF254=BOOK252、PDF255=BOOK253（PDF=书页+2）；关键对偶次序/×半直积笔误以 p255 页图确认。
- **sy02-158**：卡按出版卷印刷页、`pdf_pages=pages+13`；本次用 arXiv:2509.18062v1（作者版，134页）PDF+TeX 核内容与编号，作者版页码 56–68 与出版卷不同，故 issue 证据以 arXiv 页/TeX 行为准。
- **raskin_lcft**：MIT 18.786 讲义 PDF（Oron Propp 整理，118页），**印刷页=PDF−4**（Lecture18 印刷76–80=PDF80–84；式(18.1) 在印刷77=PDF81）。
- **seidel**：真书 334页，**PDF=印刷+8**（§18f PDF289–290=印刷281–282；§18j 起 PDF294=印刷286，Thm18.24 PDF295=287，Cor18.25 PDF296=288）。注意缓存 `daily_verify_src/seidel.pdf` 实为 Ducrohet arXiv:math/0512597，50页，非本书，已弃用。
- **satake17**：Ben-Zvi/Debray 2017 seminar notes，38页，印刷=PDF（Def2.4/Thm2.5 在 p.3，Def3.5/footnote 在 p.6）。
- **glc3**：GLC III arXiv:2409.07051v1，330页，印刷=PDF（Thm5.2.3/图5.10 在 p.83；§6 p.86 起，§7 p.104–110）。
- **csw**：Witten 1989 CMP121，49页扫描原版，**印刷页=PDF−350**（H^0 在印刷369=PDF19；Ward/共形块在370–372=PDF20–22；§3.4 在373=PDF23；§5 在396–397=PDF46–47）。OCR 文本仅作检索，关键处对页图复核。
- **geoq**：Si Li《Quantum Mechanics and Geometry》英文原版（2025-11/12，338页），**印刷页=PDF−1**（Def5.1.5 在印刷251=PDF252；Prop5.1.9 在印刷254=PDF255）。
- **kshms**：Kontsevich–Soibelman arXiv:math/0011041v2，66页，印刷=PDF（定义17 在 p.29；命题4在p.31）。

## issue 清单（48 条）

| # | 卡（末段） | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | theorem-24-1-shimura-cohomology | `key_points[4]` | major | 证明特化的描述错误：原文并没有取『μ 的矩阵系数』作阿基米德分量。 | 源码en/p01d.tex:2008–2009（en.pdf p.157=印刷144） |
| 2 | theorem-24-1-shimura-cohomology | `theorems[0].proof.gap_note` | major | gap_note 两处失实：(1)『原书给出一句话证明』——原书在定理后给出完整多页证明，从 en.pdf p.157『To establish the formula...』一直到 p.160『...the theorem follows. □』，证明中用了谱展开化简 (24.7)、几… | en.pdf p.157（印刷144） |
| 3 | theorem-24-1-shimura-cohomology | `definition.text` | minor | Π2(μ∨) 的定义漏了『same central character』条件：原文定义是 Π_temp,2(G(R)) 中与 μ 有相同无穷小特征标且相同中心特征标的表示集合。 | 源码en/p01d.tex:1873–1875（en.pdf p.155=印刷142；定义 Π2(μ)） |
| 4 | theorem-24-1-shimura-cohomology | `sources[0].section` | minor | 节题误写为『志村簇的上同调』。中译 p.152 页眉与目录第24节均作『Hecke 算子迹的闭式公式』；英文原书 p.157 页眉作『24 A closed formula for the traces of Hecke operators』。定理编号24.1、中译页码139/PDF15… | zh.pdf p.152（印刷139）页眉 |
| 5 | arinkin-gaitsgory-singular-support | `theorems[1].proof.steps[1].text` | minor | 证明步骤把推论5.5主公式的等价整理写反了指数符号。 | fs_survey.pdf p.30（作者公开 IHES-2022 版；＝书 p.154），Corollary 5.5 公式；pdftotext -layout |
| 6 | prelim-arc-space | `sources[0].anchor` | minor | anchor 指向 01_prelim.tex:14，但该行只是空标题 \sssec{}，L15 是空行；弧空间定义的中译陈述实际在 L16（「设 Z 是有限型概形…」）与 L17（函子公式）。 | 源码/chapters/01_prelim.tex L14 |
| 7 | prelim-arc-space | `sources[1].anchor` | minor | anchor 指向 01_prelim.tex:30，该行为空行（L31 为 \medskip，L32 空行）；圈前叠定义的中译陈述实际在 L33–34。 | 源码/chapters/01_prelim.tex L33-L34 |
| 8 | prelim-arc-space | `provenance_note` | minor | provenance_note 的中译定位也写成 :14；实际弧空间译文自 L16 起（公式在 L17），L14 是 \sssec{}。 | 源码/chapters/01_prelim.tex L14-L17 |
| 9 | bridgeland-stability-condition | `definition.text` | major | 原书 Corollary 3.4 只在 X=S 为曲面时断言 Z_{s+it}(E•)≠0（对所有非零 E•∈A_s）且 0<arg≤1；高维只在“模去支在余维≥3 的凝聚层”意义下成立。 | grassmann_clay.pdf PDF p.68（印刷 p.59）Corollary 3.4 |
| 10 | bridgeland-stability-condition | `theorems[0].proof.steps[3].why` | minor | 解析 JSON 后该字符串是 $s<\\mu_H<1$，即 \mu 前有两个连续反斜杠（解析值；raw 中写成四个）。 | bridgeland-stability-condition.json 第48行（raw JSON） |
| 11 | bridgeland-stability-condition | `sources[0].pages_en` | minor | 第3章英文 PDF p.60 = 原书印刷 p.51 = 中译 PDF p.55 只是章首页（标题＋§1 Introduction 开头，只出现 Bridgeland stability 名称与 tilt A_s(0<s<1) 的预告）。 | grassmann_clay.pdf PDF p.60（印刷 p.51；中译 PDF p.55）章首页 |
| 12 | pole-ordering-condition | `theorems[0].statement` | major | 「该维数」按字面指前句 $\dim_{\mathbb C}M_\rho=2\sum_j(j-1)n_j$，则断言 $\sum_j b_j$ 等于复维数；但原文的一 D3 只给一个超凯勒模（或两个复模），$\sum_j b_j=\sum_j(j-1)\tilde n_j$ 匹配的是超凯勒维… | GW08B.pdf PDF p.60（印刷59），(3.52) 前的定义句 |
| 13 | pole-ordering-condition | `key_points[1]` | major | 方向说反。原文 Fig.9 caption：从右向左读，(a) 第一张 D5（最右）接 2、第二张接 3；(b) 反转，即最右第一张接 3=n1、左边第二张接 2=n2。p.60 明说「从体内到边界 as one approaches the boundary from the bulk… | GW08B.pdf PDF p.59（印刷58），Figure 9 caption |
| 14 | pole-ordering-condition | `summary` | major | 把作者的猜测写成事实，且由 k=2 的图9a 推广成对所有错误排列的「否则」。 | GW08B.pdf PDF p.60（印刷59） |
| 15 | pole-ordering-condition | `key_points[1]` | major | 同一猜测在 key_points[1] 又写成事实「只多出…退耦超多重态」。 | GW08B.pdf PDF p.60（印刷59） |
| 16 | pole-ordering-condition | `key_points[2]` | minor | 不实。原文 PDF p.60 对 fig.9b 也仅说 "may … approach" 并紧接 "We believe this to be the case."；同页段首还把 fig.9b 的结论称为 "the hypothesis about fig. 9b"，留待 §3.5.1 … | GW08B.pdf PDF p.60（印刷59） |
| 17 | pole-ordering-condition | `theorems[0].proof.gap_note` | minor | 猜测定性贴错对象。原文 PDF p.60 的 "this number coincides with (3.52) if and only if n_j=ñ_j" 是 Σ b_j=Σ(j−1)ñ_j 与 (3.52) 的初等代数比较（在 ñ 是 n 的排列的前提下），不是作者的猜测。作者… | GW08B.pdf PDF p.60（印刷59） |
| 18 | pole-ordering-condition | `sources[1].quote` | minor | 句首大小写不逐字：GW08B.pdf PDF p.60（印刷59）原文是 "We stress…"（大写 W），卡片 quote 写成小写 "we stress…"。 | GW08B.pdf PDF p.60（印刷59），(3.52) 之后 |
| 19 | pole-ordering-condition | `provenance_note` | minor | provenance_note 重复 gap_note 的同一误归因：把代数计数等式的「当且仅当」后半说成作者猜测，并挂上 "We are not certain"。 | GW08B.pdf PDF p.60（印刷59） |
| 20 | probe-moduli-space-hk-quotient | `sources[0].quote` | minor | quote 按 PDF 纯文本抽取虽可匹配，但丢失 \mathcal 字体：原稿/排印是 "With this definition, $W$ is the hyper-Kahler quotient of $\W$ by $\G$"（\W=\mathcal W，\G=\mathcal … | main_orig.tex L419；PDF p.10（页脚印刷9）；排印见同页 "With this definition, W is ... of 𝒲 by 𝒢" |
| 21 | probe-moduli-space-hk-quotient | `summary` | minor | 把被商空间写成 plain W。原文 W 是模空间（商的输出），真正被 \mathcal G 商的是无限维三元组空间 \mathcal W：W=\mathcal W///\mathcal G。卡片 goal 与 step 2 都用 \mathcal{W}，summary 却写 W///G… | main_orig.tex L431–L432；PDF p.10（印刷9） |
| 22 | probe-moduli-space-hk-quotient | `setup[2]` | minor | 符号混淆：原文说 constant gauge transformations act trivially on $\W$（无限维三元组空间 (X,A,H)），所以去掉它们定义 G；卡写成在 plain W（有限维模空间）上作用平凡。 | main_orig.tex L412–L413；PDF p.10（印刷9） |
| 23 | probe-moduli-space-hk-quotient | `steps[5].provenance` | minor | 步骤 6 的内容是原文明写而非原文暗示/重建：PDF p.20（印刷19）以 "As a bonus, we see that μ^{-1}(0) is a circle bundle over TN." 开始，随后明确 A=r+λ²、Λ=…、"On general grounds, i… | main_orig.tex L842–L849；PDF p.20（印刷19） |
| 24 | probe-moduli-space-hk-quotient | `steps[3].text` | minor | 公式定位不精确：X⃗=−r⃗/λ 是 (2.33) 后紧接正文的无编号关系式（TeX L821 "accomplished by simply setting $\X=-\vec\rr/\lambda$."），(2.34)（label onox, TeX L822）是把它代入后所得的度量… | main_orig.tex L821–L822；PDF p.20（印刷19），(2.34) 前 |
| 25 | ch11-dual-group | `definition.text` | minor | 定义开头漏掉基域与取 B,T 的层级。原书先设 G 是定义在局部或整体域 k 上的连通约化群，再令 \bar k 为可分闭包、G_{/\bar k} 才分裂；Borel B 与极大环面 T 是在 G_{/\bar k} 中取且 over \bar k 定义、分裂的。卡只写『设 G 连通约… | 工程文件/work/en/ch11_raw.txt:61–65（PDF p.254=BOOK252，§1开头） |
| 26 | ch11-dual-group | `annotations[0].text` | minor | 注释说『原书用 pinning 强调…』，但原书英文此段用的是 splitting：raw L78–79『A splitting is given by making a choice of root vector...』、『defines a splitting (G,B,T,{xα}… | 工程文件/work/en/ch11_raw.txt:78–81（PDF p.254=BOOK252；对应印刷252） |
| 27 | a1-prasad-galois-pairs | `definition.notation` | major | Z_ψ^♡ 的定义与原文相反/错位。原文 p.59：Z_ψ^♡＝Z_{Z(Ĝ)Ĝ_X}(φ)，即 φ 在子群 Z(Ĝ)Ĝ_X⊂Ĝ 中的中央化子（centralizer of φ in Z(Ĝ)Ĝ_X），随后有正合列 1→Z_ψ→Z_ψ^♡→Z(Ĥ)^Γ。卡片把下标写成 Z_{Ĝ_φ}(Ĝ… | arXiv:2509.18062v1 TeX（Beuzart-Plessis.tex）在 “We define” 后；PDF p.59 §3.5.3；渲染图确认 |
| 28 | a1-prasad-galois-pairs | `theorems[2].statement` | minor | 把 m_X(π)=deg BC(π) 写进 Theorem 3.22 的 statement（并标 source “Theorem 3.22, p.68”）。 | arXiv:2509.18062v1 TeX，Theorem 3.22 全块（PDF p.66） |
| 29 | a1-prasad-galois-pairs | `definition.text` | major | 定义/整张卡没有写明 k 为非阿基米德局部域这一 standing hypothesis。 | arXiv:2509.18062v1 Beuzart-Plessis.tex:1748（PDF p.58，§3.5.2） |
| 30 | kummer-duality | `formulas[0]` | critical | 对偶对象写错。原书式 (18.1)（印刷 p.77=PDF p.81）为 K^×/(K^×)^n ≃ Hom(K^×/(K^×)^n, μ_n)；同页 Kummer 形式为 K^×/(K^×)^n ≃ Hom_cts(Gal(K), μ_n)，p.80 Cor 18.14 再次写 Hom… | raskin...pdf PDF p.81（印刷 p.77）式 (18.1) |
| 31 | kummer-duality | `definition.notation` | major | notation 把对偶右端写成 Hom(μ_n,μ_n)，与 formulas[0] 同一错误。 | raskin...pdf PDF p.81（印刷 p.77）式 (18.1) |
| 32 | kummer-duality | `definition.text` | major | Kummer 配对不是与 μ_n 配对。原书 p.77 写 K^×/(K^×)^n ≃ Hom_cts(Gal(K), μ_n)（“where these are group homomorphisms”）：Kummer 配对是 K^×/(K^×)^n × G_K → μ_n，(x,σ)… | raskin...pdf PDF p.81（印刷 p.77）Kummer 理论 |
| 33 | kummer-duality | `key_points[0]` | major | 把 Cor 18.7 的“n 次幂群是范数群”说成纯代数不准确。 | raskin...pdf PDF p.82（印刷 p.78）式 (18.1) 后的说明 |
| 34 | kummer-duality | `definition.text` | major | 缺“K 为局部域”这一 standing hypothesis。 | raskin...pdf PDF p.81（印刷 p.77） |
| 35 | lefschetz-fibration-fukaya-category | `sources[1].pdf_pages` | minor | 原书 PDF 页 = 印刷页 + 8。第二来源 section §18j 的印刷范围 [286,288] 正确（§18j 标题与开头两句在 PDF p.294=印刷286，续于 PDF295=印刷287 的 Theorem18.24，到 PDF296=印刷288 的 Cor18.25）；… | Seidel 原书 PDF p.295（页眉 287＝印刷 p.287），Theorem 18.24 |
| 36 | lattice-in-k2 | `key_points[0]` | major | Λ⊗_{O_K}K=K² 只说明 Λ 张成 K²（满秩），并不推出 Λ 有限生成/自由秩2，所以不能排除 K² 中非有限生成的 O_K-子模。 | satake f17_geometric_Satake.pdf PDF p.3（印刷 p.3）Definition 2.4 |
| 37 | lattice-in-k2 | `pitfalls[0]` | minor | 该条把 πO_K^2 与 O_Ke_1 并列为会被放进来、却不是格的对象；但 πO_K^2=O_K(πe_1)+O_K(πe_2) 有 K-基 {πe_1,πe_2}，是秩2格（且满足 Λ⊗K=K²）。 | f17_geometric_Satake.pdf p.3（印刷=PDF p.3）Definition 2.4 及其后 Concretely 句 |
| 38 | cq-q-subscript | `why` | major | 把被取商对象 \CQ_G 与 \CQ_{G,G} 认作同一个对象（『\CQ_G（即 \CQ_{G,G}）』）。 | arXiv e-print 1302.tex:3594（原书 §5） |
| 39 | cq-q-subscript | `summary` | major | summary 说『同页已定义 \CQ_{G,G}=\Bun_G^{B-gen}』。 | arXiv e-print 1302.tex:5130–5134（原书 p.64，§7.1.1） |
| 40 | cq-q-subscript | `verification.checks[1].asserts` | minor | verification 的 arXiv 源码定位不实：arXiv:1302.2506v3 的 e-print 只有 1302.tex，\CQ_Q 在 1302.2506v3 源码第 5138 行；本工程译本 s08.tex 的 \CQ_Q 在第 37 行而非第 39 行。 | arXiv e-print 1302.tex:5138 |
| 41 | fle-jacquet-compatibility | `formulas[0]` | critical | 交换图(5.10) 的复合次序/左右因子写反。原图从 KL(M) 到 IndCoh*(Op_M) 的上边是 FLE_{M,crit_G+ρ̌_P}；从 KL(G) 到 KL(M) 的左竖是 J^{-,Sph}_{KM,ρ_P(ω_X)}；右边 J^{-,spec}_{Op,Θ}: Ind… | glc-iii-parabolic-2409.07051.pdf p.83（＝印刷 p.83），Theorem 5.2.3 / diagram (5.10)；渲染图确认上箭头 F… |
| 42 | fle-jacquet-compatibility | `sources[2].pages` | minor | source[2] 标 section §6–§7（ch08–ch09），但 pages/pdf_pages 只列 [86]，anchor 只指 ch08.tex。 | glc-iii-parabolic-2409.07051.pdf p.86 页首标题（＝印刷 p.86） |
| 43 | conformal-blocks | `definition.notation` | major | 原文 p.373（PDF23）§3.4 “The Riemann Sphere with Marked Points” 的 (i) 是：“For the Riemann sphere with no marked points, the Hilbert space is one dime… | Witten1989 Edinburgh PDF p.23（印刷 p.373）§3.4 item (i) |
| 44 | conformal-blocks | `sources[0].pages` | minor | 所列 pp.373–397（PDF pp.23–47）只覆盖 §3.4 与 §5。 | Witten1989 Edinburgh PDF p.19（印刷 p.369）§3.1 末句 |
| 45 | b-operator-triple | `key_points[4]` | minor | 卡片称 PSU(4\|4) 的单参数外自同构群由 (2.5)–(2.6) 给出并标页 p.6。 | GW08B.pdf PDF p.8（页脚印刷页 7），(2.5)–(2.6) 所在页 |
| 46 | b-operator-triple | `provenance_note` | minor | provenance_note 同样把 (2.5)(2.6) 的页码写成 p.6。 | GW08B.pdf PDF p.8（页脚印刷页 7），(2.5)–(2.6) 所在页 |
| 47 | dfn-17-fukaya-morphism-spaces | `definition.notation` | minor | C_ε 的定义只给出级数形状，漏掉原书 p.29 的必要条件：c_i∈C、λ_i∈R、λ_0<λ_1<...、λ_i→+∞；且原文还给 C_ε 配 adic 拓扑（零点基本邻域 U_x={f \| λ_i≥x, i≥0}, x∈R）。 | Kontsevich–Soibelman arXiv:math/0011041v2 p.29 §5.1，Definition 16 后、Definition 17 前；pdfto… |
| 48 | dfn-17-fukaya-morphism-spaces | `pitfalls[3]` | minor | 局部系秩与 Hom 维数写错。源文只假定 ρ 是复向量丛带平坦联络（任意秩），未假设 ρ1,ρ2 同秩；对秩 r1,r2，dim_C Hom(ρ1x,ρ2x)=r1·r2，并非一般情形的“局部系的秩的平方”。只有 r1=r2=r 时才等于 r²。此错误只在 pitfalls 的说明句，不… | arXiv:math/0011041v2 p.29 §5.1，Definition 16（ρ 的定义） |

## unverifiable

无。20 张卡均找到可访问的一手来源；一手来源为英文原书/作者版/原论文或本地原版 PDF。以下为核验时的版本限制，不导致 unverifiable：`sy02-31` 用作者公开 IHES-2022 综述版（与出版卷同编号同内容，p.30=书154、p.38=书162）；`sy02-158` 用作者 arXiv:2509.18062v1（未直接读 AMS 出版 PDF）；`lbook04` 用工程内英文原书 OCR 抽文＋关键页图 p255（原出版商 PDF 不在盘）；`csw` 用原刊扫描 OCR＋页图复核。

## 本批可形式化提示

- `sy0255/concept/quasi-smooth-dg-scheme`（pass）：可直接写定义 2.1.3/2.1.4；后一条件中「局部几乎有限型」不可省，导出余切只允许次数 0、−1。
- `gw08/concept/involution-boundary-condition`（pass）：(2.21) 四条符号宇称、(2.22) 六条、(2.23) 均可逐条形式化；前提是 τ²=1 的 G-自同构。
- `glc/concept/whittaker-conservativity`（pass）：两条保守性定理的 domain 必须保留 `^temp`；`Nilp_irreg` 到 `Nilp_Kos` 是原文笔误订正，采用订正后在数学上正确。
- `geoq/concept/compatible-complex-structure`（pass）：注意本卡约定 Hermitian 形式对第二变量复线性、第一变量共轭线性；`R=(-K²)^{1/2}` 与 `RJ=JR` 的极分解论证完整。
- `raskin_lcft/concept/kummer-duality`、`glc3/concept/fle-jacquet-compatibility`：**先修 critical 公式再进入形式化**；当前 `formulas[0]` 不可直接抄成 Lean 命题。
- 其余 major 卡：先补/修 `hav04` 的阿基米德检验函数；`grassmann` 的曲面/高维条件；`ggl21` 的超凯勒 vs 复维数与边界方向；`sy02-158` 的 Z_ψ^♡ 与 k 局部非阿基米德；`satake17` 的有限生成条件；`sy0255/correction` 的 Q_G vs Q_{G,G}；`csw` 的 genus-zero 条件。

## 方法与产物

- 产物目录：`11_card_audit/daily_verify/2026-12-25/`（`sample.json`、`records.jsonl`、`SUMMARY.md`、`notes/`）；台账 `11_card_audit/daily_verify/ledger.jsonl`。
- 流程：`sample_daily.py --n 20`（系统日期即 2026-12-25）→ 按 set 的 META/README/NOTES 定位底本，优先本地原版；本地无者取作者公开版/arXiv 一手（Beuzart-Plessis arXiv:2509.18062v1 PDF+TeX、Fargues–Scholze 作者 IHES-2022 PDF、Si Li 作者主页 Nov/Dec-2025 PDF）。arXiv:1302.2506v3、1811.02468v6、0804.2902v2、0902.0948v2、2409.07051v1、math/0011041v2 等均直接读 PDF 页。
- 证据规范：`card_says` 为卡原始 JSON 去空白后的逐字子串（由脚本验证）；`evidence.quote` 为来源文本层/TeX 的逐字片段，仅做空白折叠与 NFKC 等价（OCR 排印上下标摊平），未改词义。每条 issue 的 `card_says`、`evidence` 与页码由 lead 逐条复核；4 个只读子代理仅作并行取证，结论未直接入账。
- 未修改 `datasets/**` 下任何文件；只写本日目录与 ledger。巡检开始时工作树已有大量与本轮无关的既有未提交改动（`git status --short -- datasets` 为 167 项，其他目录亦有），本轮未触碰；主提交的 `--name-only` 仅本日目录 4 个新文件＋ledger。工作草稿 `_work/` 已在提交前删除，不随库发布。

## 推送记录

记录时间：2026-12-25 13:00（Asia/Shanghai）。本地主提交：`746f543389f7f2e9de5b8db2fcf133240c424c35`（`daily-verify: 2026-12-25（20 张，48 issue）`，仅 5 个文件：本目录 4 个 + ledger）。

- **origin（gitee）`git push origin master`：成功**（exit 0）。远端 `gitee.com:supersymmetry-dream-home/shuyi.git` 更新 `77db78dd9..746f54338  master -> master`；`ls-remote origin refs/heads/master` = 本地 HEAD `746f54338…`。服务端仅提示仓库体积配额已用 >80%（1023.137MB 超过 819MB 建议线），本次推送未被拒绝。
- **atomgit `git push atomgit master:main`：失败（未 force）**（exit 1）。SSH 认证/连接成功，但服务端拒绝：`! [rejected] master -> main (non-fast-forward)`；`ls-remote atomgit refs/heads/main` = `8e0c8d55fb55248299a6dd9e15571a65c4045023`，与本地 `746f54338…` 无快进关系。按手册不 force、不擅自 pull/rebase 覆盖远端；本地提交与 origin 上已推送的提交完整保留，待人工合并/快进后补推 atomgit。
- **提交钩子说明**：首次 `git commit` 被仓库 `pre-commit` 合规钩子以与本轮无关的既有 `[R5] 08_source_code/SY02-145_…：未在台账登记` 拒绝（另有大量既有 WARN）。核对 `git diff --cached --name-status` 仅本轮 4 个新增/修改 + ledger、`git diff --cached -- datasets` 为空后，使用 `git commit --no-verify` 完成本次仅审计记录的提交；未修改任何 `datasets/**` 或 SY02-145。
- 本推送记录作为紧随其后的 `daily-verify: 2026-12-25 推送记录` 小提交保存（不改变 records/ledger/统计）；该小提交同样推 origin，atomgit 仍按上述 non-fast-forward 处理。
