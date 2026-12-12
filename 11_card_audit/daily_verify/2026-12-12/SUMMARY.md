# 每日核验 2026-12-12

- 采样：20 张（首次抽样 20，补样 0）；集分布：kw06 1、gw06 1、lafforgue02 1、sy0117 1、gaiotto21 1、ggl05 1、sy02124 1、mloc 1、goresky04 1、pchar 1、dmod 1、kap10 2、geoq 1、ggl41 1、seidel 2、lbook04 1、functoriality 1、leanstmt 1（确定性抽样，seed=2026-12-12，pool=3281，ledger=258）。
- 结果：pass 11 / issue 9（critical 0、major 0、minor 12）/ unverifiable 0。
- ⛔ 立即处理：**无**。本批 12 条 issue 全部为 minor，没有结论反了、定义恒真、核心公式错、定理被写成猜想这类会污染当轮形式化的问题。
- 页码口径（本批涉及的偏移）：
  - kw06.pdf = arXiv hep-th/0604151v3（231 页），**PDF 页 = 印刷页 + 1**。
  - lafforgue02.pdf（IHES/M/02/45，57 页），**PDF 页 = 印刷页 + 1**。
  - mloc.pdf（133 页），**PDF 页 = 印刷页 + 4**（页脚 35/38/42 三级核对）。
  - dmod.pdf（149 页），**PDF 页 = 印刷页 + 6**。
  - gaiotto p024.txt，**印刷页 = PDF 页 − 1**。
  - 1004.2307 / 0710.0631 / 1302.7053 / 2210.11159 / 1403.3981，**偏移 0**。
  - 1506.04293，**PDF 页 = 印刷页 + 2**。
  - goresky04 底本 txt，**PDF 块 = 印刷页 + 1**。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | sy0117/concept/lg-model | sources[0].anchor | minor | anchor 只到 §8.4，LG 模型定义（L437）与 Orlov 出处段（L933）都在区间外 | ch08.tex:437 / :933 |
| 2 | sy0117/concept/lg-model | definition.text | minor | 底本说「簇」（variety），卡改「复流形」，把奇异簇排除在外 | ch08.tex:437、:585 |
| 3 | gaiotto21/concept/hitchin-hamiltonians | definition.text | minor | `dx` 是 CP¹ 的顶形式，模空间顶形式是 `dµ(x)`（(3.12)）；卡并成一个，半密度应为 √dµ | p024.txt L1、p023.txt (3.12) |
| 4 | sy02124/theorem/compact-generation-dualizable | verification.checks[0].url | minor | verification 指向的 `work/src/pdfpage/p08.txt` 不存在（work/src 目录缺失） | 工程文件/work 目录列表 |
| 5 | mloc/concept/localization-functor-delta | theorems[0].source | minor | 定义在印刷 p.35，卡写「原书 p.38」（把 PDF 页号当原书页号） | mloc.pdf PDF 39（页脚 35） |
| 6 | mloc/concept/localization-functor-delta | theorems[1].source | minor | 引理 1.7 在印刷 p.38，卡写 p.42 | mloc.pdf PDF 42（页脚 38） |
| 7 | mloc/concept/localization-functor-delta | theorems[2].source | minor | 推论 1.10 同样应为 p.38 | mloc.pdf PDF 42（页脚 38） |
| 8 | goresky04/concept/dual-group | sources[0].anchor | minor | text 是 "A"、anchor 写 "B p.15"，同集其余 21 张一律用 "A p.N" | fulltext.txt 印 p.16、adele-ring.json |
| 9 | pchar/concept/abelianization-1 | sources[0].quote | minor | quote 是宏展开改写（`\sD`→`{\mathscr{D}}` 等），原样 grep 不到；provenance 却称「逐字」 | 05_main.tex L135-137 |
| 10 | kap10/concept/boundary-changing-point-operator | key_points[3] | minor | 「V_AB 与 V_BA 互为对偶」被归给原注 4，原注只说两者不相同 | 1004.2307 p.4 原注 4 |
| 11 | ggl41/concept/elliptic-…-resolution | sources[4].section | minor | BG02 引用写成「§1 Prop. reprpince」，标签不可定位，且 pages [10,10] 与 §1 矛盾 | 1302.7053 p.10 |
| 12 | leanstmt/witten2015-s08 | sources | minor | `sources[]` 为空（n_sources=0），出处只在 `source` 对象里，抽样器按「无来源」处理 | 卡内 `source.arxiv`、1506.04293 p.16/p.18 |

分布（按 `issues[].aspect`）：`sources` 8 条（#1、#5、#6、#7、#8、#9、#11、#12）、`definition` 2 条（#2、#3）、`theorem`（归因）1 条（#10）、`internal`（陈旧 verification）1 条（#4）。合计 12 条，全部 minor。

## unverifiable

本批没有判 `unverifiable` 的卡（20 张全部找到了可访问的一手或 E1 级来源）。以下 4 张有**个别层面未能独立复核**，不影响其结论，已写入各卡 `unverifiable_aspects`：

- `seidel/concept/mapping-cone`：仓内无 Seidel 原书 PDF，`pdf_pages [43]/[44]` 这一「PDF 页 = 原书 p.35」的偏移未能独立验证；内容已在中译源码 section-3.tex 的 `\znote{35}`/`\znote{36}` 上核对。
- `lbook04/concept/ch8-discrete-spectrum`：仓内 `lbook.pdf` 损坏（7 MB 但无 trailer dictionary，pdfinfo/PyMuPDF 均报错），`pages [153,154]/[180,181]`、`pdf_pages [156,157]/[183,184]` 无法验证；内容已在 ch08.tex 上逐条核对。
- `kap10/concept/boundary-changing-point-operator`：「V_AB 与 V_BA 互为对偶」在底本 §2.1 附近无出处，未找到一手源陈述该对偶关系（故列为 issue #10）。
- `ggl41/concept/elliptic-…-resolution`：sources[4] 的 BG02「§1 Prop. reprpince」无法定位，本次未下载 math/9912097 逐页核对（故列为 issue #11）。

另有两处**集级缺源**（不是本批卡的问题，但影响后续复核，建议补源）：

- `datasets/ggl05/META.json` 声明 `pdf/05_I_0710.0631.pdf`、`datasets/ggl41/META.json` 声明 `pdf/41_III_1302.7053.pdf`，两个文件在仓内都不存在；本批改用 arXiv 一手 PDF（0710.0631、1302.7053）核对。
- `datasets/_audit/third_party_2026-11-26/tmp/sources/lbook.pdf` 已损坏（无法解析 xref/trailer），需重新取件。

## 本批可形式化提示

- `kw/deriv/psi-lambda`：λ-连接可形式化为 ∇(fs)=f∇s+λ∂f∧s；但「Hitchin 方程 ⇒ 可积」与 D_{L^{Ψ−h}} 的层论取值需要先有 Hitchin 模空间与行列式线丛。
- `lafforgue02/deriv/essential-part-in-middle-degree`：需先把「r-可忽略」定义成表示类的性质，「集中在 2r−2」才能写成 Gr 维数陈述；前提 H*_{N,cusp} 的存在性讲义只作陈述。
- `ggl05/concept/generalized-monodromy-space`：形式化 (2.36) 时**必须用本卡 corrections E1 的订正形式**（2n−2 个 Stokes 矩阵，不含 M_{2n−1}）与 E2 的 exp(−2πiT_1)。
- `dmod/concept/symbol-and-principal-symbol`：σ_p 与 Symb_p 可直接写成多重线性映射与多项式，定理 5.6 是 GrD(n)≅k[X,ξ] 的代数同构，属本批最容易先落地的一张。
- `geoq/concept/segal-bargmann-space`：λ_I=z^I/√(ℏ^{|I|}I!) 的正交归一需 Fubini 型积分恒等式；a_i^†=z^i、a_i=ℏ∂ 的伴随关系依赖分部积分。
- `seidel/concept/karoubi-envelope`：对象 =(X,e)、态射 ={f | e′fe=f} 可直接写成 Lean 范畴构造，是本批第二容易落地的。
- `leanstmt/witten2015-s08`：`Even (2*g-2)` 一行可证；真正缺口是「deg K = 2g−2」与「偶次数线丛有平方根」（卡内 G01/G03）。
- `functoriality/deriv/floer-d-squared`：d²=0 依赖 Floer 模空间的解析构造与「紧 1 维流形边界点数模 2 为零」，短期不可形式化。

## 断点与说明

- 本轮**只记录、未修改** `datasets/**` 下的任何卡与 md（`git status` 已核对，本轮新增仅 `daily_verify/2026-12-12/` 与 `ledger.jsonl`）。
- 抽样脚本对 `leanstmt` 集合记录 `n_sources=0`（该集把出处放在 `source` 对象而非 `sources[]`），本轮未按 §3 直接判 unverifiable，而是实取 arXiv:1506.04293 核对后按 schema 偏离记 issue #12——若后续要在流程上统一，应先修该集的卡模板。
- 一手源获取方式：仓内本地 PDF/中译源码优先；仓内缺件的 ggl05、ggl41、kap10 用 arXiv 一手 PDF，leanstmt 用 arXiv:1506.04293。所有 quote 均在本地文件或已下载 PDF 上逐字核过。
