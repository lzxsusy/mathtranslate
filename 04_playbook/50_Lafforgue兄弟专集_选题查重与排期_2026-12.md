# 50 · Lafforgue 兄弟专集：选题、查重与排期（2026-12-09 立）

> 底本来源：`C:\Users\admin\xwechat_files\...\business\favorite\temp\Lafforgue兄弟重要论文与综述.zip`
> （30 个 PDF，15.7 MB，文件名 GBK 编码；已按**首页内容**逐份核对，不按文件名）
> 上游标准：[`02_文献引进标准.md`](02_文献引进标准.md)（三层闸门 + 10 分卡）、[`00_学术翻译总纲.md`](00_学术翻译总纲.md)（编号与状态机）
> 施工口径：[`48_流水线三段式_施工装配验收_v1.md`](48_流水线三段式_施工装配验收_v1.md)、[`49_全流程工程优化清单_v1.md`](49_全流程工程优化清单_v1.md)、[`11_资源受限路线_v1.md`](11_资源受限路线_v1.md)、[`06_流程提效_v1.md`](06_流程提效_v1.md)

---

## 0. 一页速览

- **30 个 PDF ≠ 30 篇**：去重后 **27 份不同文本**，其中 **1 份根本不是 Lafforgue**（Heegaard 3-流形闭测地线），**26 份**属「Lafforgue 兄弟及其合作者」，可排期。
- **查重结论**：仓库 244 个工程里只有 **SY02-39**（Laurent Lafforgue《Tata 讲义》，57 页 IHES/M/02/45，Type3 乱码逐页读图译出，42 页成品、18 张卡）撞车。**其余 25 份中文世界无译本**（`grep -rilu lafforgue` 全仓只命中 SY02-39 与其资料卡集 `datasets/lafforgue02/`）。
- **今日交付**：`SY02-132` = 包内 idx **09**，Laurent Lafforgue《Formules de Poisson non linéaires et principe de fonctorialité de Langlands》（29 页，Takagi 研讨会 2013-05 + 清华 Loo-Keng Hua 讲座 2013-11 的讲稿）。选它三条理由：① 自足——从经典 Poisson 公式一路推到函子性原理的等价刻画，不依赖前作；② 是作者自己的讲稿，不是综述他⼈；③ 29 页 = 1 次通读 + 7 块，能在单日工作内闭环，正好当整条专集的「样板工程」。
- **作者原话**（p.1 致谢）：「…ainsi qu'au traducteur du texte en langue chinoise.」——他把中文译者也写进了致谢，这份底本本来就是等一个中文译本的。
- **排期**：26 份分四条线，2026-12-09 起按「一旬一件」推进，2027-06 收完小件；241/206/267 页三件大件另行排期。

---

## 1. 底本清点（按首页内容，不按文件名）

测量列（脚本实测，2026-12-09）：`pp` 页数；`medch` 每页字符中位数（文字层质量）；`thm` 定理类标题行数。**法语件实测值偏低**：PDF 文字层把重音拆成独立字符（`Th´eor`eme`），正则只能抓到部分，故 `thm` 视为下界。

| idx | 文件名义题名 | 真实内容（首页核对） | pp | medch | thm | 判定 |
|---|---|---|---|---|---|---|
| 00 | 1998 L. Lafforgue compactification | **Adams–Hass–Scott**, *Simple Closed Geodesics in Hyperbolic 3-Manifolds*（arXiv math/9801071） | 7 | 2672 | 3 | **剔除**：与 Lafforgue 无关，误入 |
| 01 | L. Lafforgue 2002 chtoucas（Invent. math. 147） | 同 | 241 | 1979 | 107 | 收（大件，收官） |
| 02 | L. Lafforgue Cours Institut Tata | 同（IHES/M/02/45） | 57 | 1747 | 0\* | **已在仓：SY02-39** |
| 03 | L. Lafforgue 2000 Grassmanniennes | *Chirurgie des grassmanniennes*（书） | 267 | 2286 | 0\* | 收，但需 OCR/页图，缓 |
| 04 | L. Lafforgue 2000 remarques | *Quelques remarques sur le principe de fonctorialité* | 122 | 1692 | 46 | 收 |
| 05 | L. Lafforgue 2000 GL1→GL2 | *Construire un noyau de la fonctorialité ? Le cas GL1→GL2* | 50 | 1604 | 29 | 收（与 08 同文异版） |
| 06 | L. Lafforgue 2008 Exposé IV | *…induction sans ramification de GL1 à GLr*（IHÉS 2008-07-01） | 26 | 1931 | 14 | 收 |
| 07 | L. Lafforgue 2000 noyaux général | *Construire des noyaux de la fonctorialité ? Définition générale…* | 124 | 1838 | 47 | 收 |
| 08 | 同 05（54 页版） | 同 05 | 54 | 1577 | 29 | 与 05 择一 |
| **09** | **L. Lafforgue Poisson non linéaires** | **同（Takagi 2013-05 + 清华 2013-11）** | **29** | **1402** | **10+** | **今日：SY02-132** |
| 10 | L. Lafforgue 2013 Caramello | *La théorie de Caramello…* | 11 | 2139 | 3 | 收（附线） |
| 11 | L. Lafforgue 2013 noyaux & Poisson | *Noyaux du transfert automorphe de Langlands et formules de Poisson non linéaires* | 63 | 1816 | 41 | 收（09 的完整版前身） |
| 12 | L. Lafforgue 2013 ℓ-indépendance | *L'indépendance de ℓ… équivalences de Morita entre topos classifiants ?* | 36 | 1742 | 17 | 收（附线） |
| 13 | L. Lafforgue 2014 cours | *Géométrie arithmétique, théorie de Galois-Grothendieck et chtoucas inversibles* | 139 | 1556 | 127 | 收（大件） |
| 14 | L. Lafforgue 2014 AIF | *Du transfert automorphe aux formules de Poisson non linéaires* | 115 | 1448 | 81 | 收（09 的期刊完整版） |
| 15 | L. Lafforgue 2014 Grothendieck colloque | *Geometry according to Grothendieck*（华为巴黎） | 66 | 594 | 7 | 收（思想史长文，密度低） |
| 16 | 「V. Lafforgue de La Salle」 | **V. Lafforgue**, *Banach KK-theory and the Baum–Connes Conjecture*（ICM 2002） | 18 | 2844 | 13 | 收（文件名错配） |
| 17 | 「V. Lafforgue K-théorie bivariante」 | **V. Lafforgue–Lysenko**, *Geometric Weil representation: local field case* | 37 | 1761 | 20 | 收（文件名错配） |
| 18 | V. Lafforgue 2008 renforcement (T) | 同 | 39 | 2049 | 39 | 收 |
| 19 | V. Lafforgue 2012 valeurs spéciales | 同 | 44 | 1862 | 23 | 收 |
| 20 | V. Lafforgue 2014 introduction chtoucas（法） | *Introduction aux chtoucas…* arXiv 1404.3998v5 | 60 | 2438 | 23 | 收（法文原版） |
| 21 | 同 20 英译 | arXiv 1404.6416v4 | 59 | 2339 | 23 | 收（英译参照，同工程 -R） |
| 22 | V. Lafforgue ICM 2018 slides | *Global Langlands parameterization and shtukas…*（beamer） | 44 | 778 | 3 | 备选（幻灯片体裁，闸门一边缘） |
| 23 | V. Lafforgue ICM 2018 正文 | *Shtukas for reductive groups and Langlands correspondence for function fields*（arXiv 1803.03791） | 31 | 2626 | 5+ | 收 |
| 24 | 同 23 的另一份 | 同 23 | 31 | 2615 | 5 | 重复，弃 |
| 25 | Alvarez–V. Lafforgue ℓp actions | *Actions affines isométriques propres…* | 14 | 2865 | 13 | 收（短） |
| 26 | Genestier–V. Lafforgue Fontaine | *Théorie de Fontaine en égales caractéristiques* | 119 | 2059 | 66 | 收（大件） |
| 27 | Genestier–V. Lafforgue chtoucas restreints | 同 | 47 | 2366 | 29 | 收 |
| 28 | 「Higson–Skandalis de La Salle」 | **Higson–Skandalis**, *Counterexamples to the Baum–Connes conjecture*（GAFA 12, 2002） | 25 | 2290 | 10 | 收（文件名错配） |
| 29 | 「de La Salle Lp」 | **V. Lafforgue**, *La conjecture de Baum–Connes à coefficients pour les groupes hyperboliques* | 206 | 1646 | 106 | 收（大件，文件名错配） |

\* 02/03 是 Type3 内嵌字体的老 PDF，文字层抽出来是乱码（02 已证实，SY02-39 逐页读图翻译），故定理数计为 0；03 同理，必须走页图。

## 2. 文件名错配清单（重要）

压缩包内文件名与内容有 6 处不符，**入库/发号一律以首页内容为准**，并回填到 `RELEASE_REGISTER.csv` 的「底本标识」：

| idx | 文件名暗示 | 实际 | 处置 |
|---|---|---|---|
| 00 | L. Lafforgue 1998 compactification | Adams–Hass–Scott, Heegaard 3-流形测地线 | 剔除，不建工程 |
| 16 | V. Lafforgue × de La Salle | V. Lafforgue, ICM 2002 报告 | 按实际发号 |
| 17 | V. Lafforgue, K-théorie bivariante | V. Lafforgue–Lysenko, 局部域几何 Weil 表示 | 按实际发号 |
| 28 | Higson–Skandalis × de La Salle | Higson–Skandalis, GAFA 2002 反例 | 按实际发号 |
| 29 | V. Lafforgue × de La Salle, Lp | V. Lafforgue, 双曲群系数 Baum–Connes（206 页） | 按实际发号 |
| 05/08、20/21、23/24 | — | 同文的不同版本 / 法英对照 / 重复 | 05 用 50 页版；20+21 合为「原版 + -R 英译参照」；23 收、24 弃 |

## 3. 查重（仓库内）

| 检查 | 结果 |
|---|---|
| `grep -rilu "lafforgue" 全仓（排除 .git）` | 命中：`RELEASE_REGISTER.csv`（1 行 = SY02-39）、`_meta/GL清点_2026-12-05.md`、`datasets/lafforgue02/`（18 张卡的 README/sources） |
| `grep -rilu "Vincent Lafforgue" *.md *.csv` | 0 |
| 08_source_code 内 | 仅 `SY02-39_Lafforgue_Tata讲义` |
| 「Poisson」相关 | 仓内仅辛几何/场论语境的 Poisson，无 Lafforgue 的「非线性 Poisson 公式」 |
| 「fonctorialité / functoriality」 | 仅 SY02-60《相对朗兰兹对偶》正文提及，无专文 |

**结论**：除 idx 02，26 份均为空仓新件。

## 4. 评分（10 分卡，满分 10；≥6 进第一批）

五维：原创性 / 技术密度 / 体量 / 不可替代 / 可用性（各 0–2）。加分：作者一线（+1）、该主题唯一系统文本（+1）。Cap 10。

| 号 | 底本 | 原创 | 密度 | 体量 | 不可替 | 可用 | 加分 | 总分 | 线 |
|---|---|---|---|---|---|---|---|---|---|
| SY02-132 | idx09 Poisson 讲稿 29p | 2 | 2 | 1 | 2 | 2 | +1 一线 | **10** | A 今日 |
| SY02-133 | idx11 noyaux & Poisson 63p | 2 | 2 | 1 | 2 | 2 | +1 | 10 | A |
| SY02-134 | idx06 Exposé IV 26p | 2 | 2 | 1 | 2 | 2 | +1 | 10 | A |
| SY02-135 | idx05/08 GL1→GL2 50p | 2 | 2 | 1 | 2 | 2 | +1 | 10 | A |
| SY02-136 | idx14 AIF 115p | 2 | 2 | 2 | 2 | 1 | +1 | 10 | B 大件 |
| SY02-137 | idx07 一般定义 124p | 2 | 2 | 2 | 2 | 1 | +1 | 10 | B |
| SY02-138 | idx04 remarques 122p | 2 | 2 | 2 | 2 | 1 | +1 | 10 | B |
| SY02-139 | idx10 Caramello 11p | 1 | 1 | 1 | 1 | 2 | +1 | 7 | C 附线 |
| SY02-140 | idx12 ℓ-indépendance 36p | 1 | 1 | 1 | 2 | 2 | +1 | 8 | C |
| SY02-141 | idx15 Grothendieck 66p | 1 | 1 | 2 | 1 | 1 | +1 | 7 | C |
| SY02-142 | idx13 2014 cours 139p | 2 | 2 | 2 | 2 | 1 | +1 | 10 | D 大件 |
| SY02-143 | idx01 Invent. math. 241p | 2 | 2 | 2 | 2 | 1 | +1 | 10 | D 收官 |
| SY02-144 | idx03 Grassmanniennes 267p | 2 | 2 | 2 | 2 | 0（乱码） | +1 | 9 | D 需 OCR |
| SY02-145 | idx23 ICM 2018 shtukas 31p | 2 | 2 | 1 | 2 | 2 | +1 | 10 | V1 |
| SY02-146 | idx20+21 chtoucas 导引 60p+英译 | 2 | 2 | 1 | 2 | 2 | +1 | 10 | V2 |
| SY02-147 | idx22 ICM slides 44p | 1 | 1 | 1 | 1 | 1 | +1 | 6 | V3 备选 |
| SY02-148 | idx19 valeurs spéciales 44p | 2 | 2 | 1 | 2 | 2 | +1 | 10 | V4 |
| SY02-149 | idx29 Baum–Connes 双曲群 206p | 2 | 2 | 2 | 2 | 1 | +1 | 10 | V5 大件 |
| SY02-150 | idx16 ICM 2002 报告 18p | 1 | 1 | 1 | 1 | 2 | +1 | 7 | V6 |
| SY02-151 | idx18 renforcement (T) 39p | 2 | 2 | 1 | 2 | 2 | +1 | 10 | V7 |
| SY02-152 | idx26 Fontaine 119p | 2 | 2 | 2 | 2 | 1 | +1 | 10 | V8 大件 |
| SY02-153 | idx27 chtoucas restreints 47p | 2 | 2 | 1 | 2 | 2 | +1 | 10 | V9 |
| SY02-154 | idx17 Weil 表示 37p | 2 | 2 | 1 | 2 | 2 | +1 | 10 | V10 |
| SY02-155 | idx25 ℓp 14p | 1 | 2 | 0（<20 页） | 1 | 2 | +1 | 7 | V11 短 |
| SY02-156 | idx28 Higson–Skandalis 25p | 2 | 2 | 1 | 1（有英译论文） | 2 | +1 | 9 | V12 |

（编号 SY02-133… 为**预留**，开工前仍按登记表最大号 +1 复核，不预先写进 `RELEASE_REGISTER.csv`。）

## 5. 排期

排期原则（48 §6 产能：小论文 30–60 页有文字层 = 1 天；100–150 页 = 2–3 天；200 页以上 = 1 周；8 小时/日）：
**先短后长、先自足后依赖、先主线后附线**；一件未验收不开下一件的 G0（通读笔记+疑点清零+术语冻结）不许跳。

| 期 | 日期 | 编号 | 底本 | 页 | 预算 | 说明 |
|---|---|---|---|---|---|---|
| W0 | **12-09（今日）** | **SY02-132** | idx09 Poisson 讲稿 | 29 | 1 日 | ✅ 已完成：9 块全译、成品 21 页、6,475 字、11 条批注；`gate`/`check` 通过，G3 0 error/0 Overfull/0 缺字，S3 三线 0 差异，登记表与 manifest 复算 0/0/0 |
| W1 | 12-10 → 12-12 | SY02-133 | idx11 noyaux & Poisson | 63 | 2 日 | 09 的完整前身，接同一本术语表 |
| W2 | 12-13 → 12-15 | SY02-134 | idx06 Exposé IV | 26 | 1 日 | IHÉS 2008 系列第 IV 讲 |
| W3 | 12-16 → 12-20 | SY02-135 | idx05 GL1→GL2 | 50 | 2 日 | IHÉS 系列第 I–III 讲合体（08 为同文另一版，不译） |
| W4 | 12-21 → 12-27 | SY02-136 | idx14 AIF | 115 | 3 日 | 09 的期刊完整版；与 132/133 交叉校术语 |
| W5 | 12-28 → 01-03 | SY02-137 | idx07 一般定义 | 124 | 3 日 | 函子性核的「一般定义」 |
| W6 | 01-04 → 01-10 | SY02-138 | idx04 remarques | 122 | 3 日 | 函子性原理的评注 |
| W7 | 01-11 → 01-17 | SY02-140 | idx12 ℓ-indépendance | 36 | 2 日 | Grothendieck 线 |
| W8 | 01-18 → 01-24 | SY02-139 | idx10 Caramello | 11 | 半日 | 与 W7 同批（短件合并排期） |
| W9 | 01-25 → 01-31 | SY02-141 | idx15 Grothendieck | 66 | 2 日 | 思想史长文，译注密度高 |
| W10 | 02-01 → 02-14 | SY02-145 | idx23 ICM 2018 | 31 | 2 日 | Vincent 线开篇 |
| W11 | 02-15 → 02-28 | SY02-146 | idx20+21 | 60+59 | 3 日 | 法文原版 + 英译 `-R` 参照（不发新号） |
| W12 | 03-01 → 03-14 | SY02-153 | idx27 chtoucas restreints | 47 | 2 日 | 局部 Langlands 参数化 |
| W13 | 03-15 → 03-28 | SY02-154 | idx17 Weil 表示 | 37 | 2 日 | Genestier 之前的铺垫 |
| W14 | 03-29 → 04-11 | SY02-148 | idx19 valeurs spéciales | 44 | 2 日 | L-函数特征 p |
| W15 | 04-12 → 04-25 | SY02-151 | idx18 renforcement (T) | 39 | 2 日 | 表示论/Banach 线 |
| W16 | 04-26 → 05-09 | SY02-150 | idx16 ICM 2002 | 18 | 1 日 | 与 W15 同批 |
| W17 | 05-10 → 05-30 | SY02-142 | idx13 2014 cours | 139 | 4 日 | Laurent 大件（Grothendieck 线收口） |
| W18 | 06-01 → 06-20 | SY02-156 | idx28 Higson–Skandalis | 25 | 1 日 | 外部反例，作 V 线对照 |
| W19 | 06-21 → 07-15 | SY02-143 | idx01 Invent. math. | 241 | 6 日 | Laurent 主线收官 |
| W20 | 07-16 → 08-10 | SY02-149 | idx29 Baum–Connes | 206 | 5 日 | Vincent 主线收官 |
| W21 | 08-11 → 08-25 | SY02-152 | idx26 Fontaine | 119 | 4 日 | |
| W22 | 08-26 → 09-05 | SY02-144 | idx03 Grassmanniennes | 267 | 需 OCR | 先做 OCR 试点（20 页）再定 |
| W23 | 09-06 → 09-12 | SY02-155 | idx25 ℓp | 14 | 半日 | 短件收尾 |
| — | 备选 | SY02-147 | idx22 slides | 44 | — | 幻灯片体裁，按闸门一需人签字破例；暂不排 |

**今日（W0）的验收定义**：`08_source_code/SY02-132_.../` 下 BRIEF/工程文件/源码/资料卡齐备；`xelatex ×3` 无 error、无 Overfull、无缺字；`translate_kit.py gate` 通过；`fidelity_sample.py` 抽 8 页对照无硬伤；登记表、统计、manifest 复算 `mismatch=0 unlisted=0`；git 提交。

## 5.5 W0 完成记录（2026-12-09，SY02-132）

| 项 | 计划 | 实际 |
|---|---|---|
| 分块 | 7 块 | **9 块**（按节切后按字符预算微调，每块 500–1,500 汉字；边界全落在节首/段首）|
| 成品 | — | **21 页**（书名页 + 目录 + 正文 19 页）|
| 中文 | — | **6,475 字**（约 308 字/页）|
| 批注 | — | **11 条**（Q01–Q11，全部已解；「原文如此」类只批注不改）|
| 编译 | 0 error / 0 Overfull / 0 缺字 | 全 0（xelatex ×3）|
| 闸门 | `gate` 通过 | 通过；`check` 唯一提示为环境数比值误报（原文文字层大标题提取不全）|
| 抽样 | 8 页对照无硬伤 | `reports/抽样对照.tsv` 8 页（7/9/11/16/20/24/28 + p10），逐页目视 0 差异 |
| 统计/清单 | mismatch=0 unlisted=0 | `check_manifest.py` 0/0/0；`check_delivery.py` 交付完整 |
| 登记 | RELEASE_REGISTER 一行 | 已加（L2 公开·受限；成品仅工程件）|

**给 W1（SY02-133）的交接**：术语表与 `definitions.tsv` 直接复用本工程（同一作者、同一记号体系）；
`I^N(\pi,Z)` 的歧义（Q06/Q11）在 133 里会再次出现（完整版前身），译法须与 132 一致——照原文 + `[B]` 批注，
不要把 132 的批注复制成断言。

## 6. 施工口径（按 48/49/11/06 的降本规则）

本专集全部沿用 2026-12 的降本口径，逐条对应：

| 规则 | 出处 | 本专集执行 |
|---|---|---|
| 一次通读，全文单文件只读一遍 | 06 §A、49 §4 | `translate_kit.py prep` 出 `fulltext.txt`，通读一次读完，不逐页 read |
| 通读不省 | 49 §5 禁区 | 每件必交《通读笔记》+《疑点清单》，`未解=0` 才开译 |
| 译前契约冻结 | 06 §B0、11 P1 | 每块 `contracts/chNN.md`，状态「已审」；接口错一次 = 0.3–0.5M 重译 |
| 单块会话、不贴译文 | 48 S1 | 每块只读契约+本块文本+术语行；译文只进 `源码/chunks/` |
| 脚本装配 | 48 S2 | `build_all.sh` 0 token；`verify_chunk.py` 逐块机检 |
| 抽样对照 | 49 §3、工具 `tools/fidelity_sample.py` | 全书 29 页抽 8 页（seed 7），产 `work/抽样对照.md` |
| 不并行多 agent 译同一本 | 11 §3 | 单本单译手；短件（<20 页）可与另一件并行 |
| 不省公式核对 | 49 §5 | 公式一律回 150 dpi 页面图核对；文字层只作索引 |
| 黑名单 | 01 §2.5.9 | 术语与译注只引 A/B/I 级来源，nLab/Stacks/ProofWiki 白名单不缓存正文 |

预算（本工程 29 页，09 件文字层可读、公式中等密度）：预计 1 个会话完成，输入 ≤ 250K token，输出 ≤ 40K token，成本 ≤ ¥2；与 SY02-60（474 页 ¥11.01）同量级以下的单页成本。

## 7. 风险

1. **公式核对工时**：09 的谱分解公式（p.11、14、21、24）上下标层级深，文字层顺序会乱，必须看图；这是本件唯一可能超时的地方。
2. **02/03 号件与 03 书**：Type3 乱码，只能页图 + OCR，成本高，排在后段。
3. **大件（241/206/267 页）**：单块会话模式对 200 页以上需 20–30 块，须拆成多批次，跨会话续作要交接卡。
4. **版权**：全部为作者自印稿/预印本/期刊版，按仓库口径只发布源码与工程、不发布成品 PDF（SY02-39 同例），`RELEASE_REGISTER.csv` 记 `L2 公开·受限（可撤下）` 或「成品不公开」。
5. **混入件 idx00**：不建工程；在交付说明里向用户点明，避免以后误当 Lafforgue 收录。

---

**变更记录**：v1，2026-12-09，立表 + 26 件分线与 23 期排期 + 错配清单。
