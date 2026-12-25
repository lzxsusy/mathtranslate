# 2026-12-25 每日核验 — 取证笔记

## 0. 环境与边界

- 实际仓库（`git rev-parse --show-toplevel`）：`D:/数译发布/gitee_shuyi`。日程中的 `C:/Users/admin/Desktop/数译发布/gitee_shuyi` 不存在；`C:/Users/admin/Desktop/02_数译出版/数译发布/gitee_shuyi` 的 git toplevel 解析为同一 `D:/数译发布/gitee_shuyi`。全程在仓库根运行脚本，只写本目录和 `ledger.jsonl`。巡检开始时工作树已有大量与本轮无关的未提交改动（`git status --short -- datasets` 为 167 项，另有其他目录的既有改动）；本轮未触碰这些文件，`git diff --cached --name-status` 只有本目录 4 个新文件与 ledger。
- 抽样：`python 11_card_audit/daily_verify/tools/sample_daily.py --n 20` → date=2026-12-25，n=20，pool=3384，library=3842，ledger 唯一 id=458；输出 `sample.json`。
- 校验：`python 11_card_audit/daily_verify/tools/check_daily.py --file 11_card_audit/daily_verify/2026-12-25/records.jsonl --sample 11_card_audit/daily_verify/2026-12-25/sample.json --append-ledger` → checked 20 row(s): 0 error(s), 0 warning(s)；ledger appended 20 row(s)。
- 取证只用一手 PDF/作者版/arXiv 或本地原书页图。卡自带 `verification` 只当定位线索，不作证据；未阅读/引用既往审计轮的结论文件。

## 1. 本批实际读取的一手源

| 集/卡 | 一手源 | 页口径 / 备注 |
|---|---|---|
| sy0255 两卡 | `dv_20261223_work/src/1302.2506v3.pdf`（arXiv:1302.2506v3，96页）；e-print 解包目录 `1302_eprint/1302.tex`（7568行） | PDF=印刷；p.21 Def2.1.3/2.1.4/2.1.5，p.64 §7.1.1。e-print L5138=`\CQ_Q`；L3594=`\CQ_G`；L3611–3618=`\CQ_{G,G}` |
| hav04 | 项目 `成品PDF/en.pdf`（679页）与 `zh.pdf`（657页）；`源码en/p01d.tex`、`源码/chapters/p01d.tex` | 英/中 PDF 均=印刷+13；Theorem24.1 英文印刷144=PDF157，中译印刷139=PDF152；公式图见 PDF157；证明续 pp157–160 |
| sy02-31 | 作者公开 IHES-2022 版 `fs_survey.pdf`（41页，Fargues–Scholze, The Langlands program and the moduli of bundles on the curve） | 作者版 p.30=出版书 p.154（Cor5.5/Thm5.4），p.38=书 p.162（§6.1/Thm6.1）；出版映射 +124。最终 AMS 排印 PDF 未直接读 |
| whittaker | `daily_verify_src/1811.02468v6.pdf`（82页）及同版 e-print | PDF=印刷；§1.1 p.11（PDF11）；anchor 核译本 `工程文件…/源码/chapters/01_prelim.tex` |
| grassmann | `dv_scratch/grassmann_clay.pdf`（190页，Clay Math Proc 14，Arcara–Bertram） | PDF=印刷+9；公式/定义/命题在 PDF66–69=印刷57–60；卡 `pages_en:"60"` 仅章首 PDF60=印刷51 |
| gw08 两卡 + ggl21 | `papers/PHYS-GLC-SURVEY/工程文件/audit_tmp/pdfs/GW08B.pdf`（首页 arXiv:0804.2902v2，89页） | gw08 卡印刷=PDF−1；ggl21 旧集 `pages` 用 PDF 页（=印刷+1）。图9/图10以 pdftoppm 渲染页图核对；B 算子独立 Clifford 复算 |
| glc | `datasets/_audit/third_party_2026-11-26/tmp/sources/glc.pdf`（Lin Chen 讲义，85页） | PDF=印刷；章13 在 p.64，§13.6末 p.67；`pdftotext -raw` 与渲染页图对照（PDF p.67 的 Nilp_irreg 为源文笔误，译本已订正 Kos） |
| ggl07 | `daily_verify_src/0902.0948.pdf`（v2，64页）；仓库 `SY02-117/source/main_orig.tex`（作者 arXiv TeX） | 旧集 PDF页=印刷+1；卡 p.10/11/20 为 PDF 页（页脚9/10/19）。calligraphic `\W`=文件 L399 定义，L419/842–849 核公式 |
| lbook04 | `SY02-24/工程文件/work/en/ch11_raw.txt` 英文原书 OCR 抽文 + `work/pages/ch11/p255.png` 页图 | PDF254=BOOK252、PDF255=BOOK253；p255图核 Definition1.1 原书确印 `×`，对偶次序/表/内型说明以图为准 |
| sy02-158 | 下载 `arxiv.org/pdf/2509.18062` → `beuzart_2509.18062.pdf`（134页）＋ e-print TeX `Beuzart-Plessis.tex` | 作者版（To appear PSPM）；§3.5 起 arXiv p.56，Conj3.16 p.58、3.18 p.59、Thm3.22/Rem3.23 p.66。与出版卷页码不同；内容/编号一致 |
| raskin_lcft | `D:/数译发布/langlands_src/raskin-mit-18786-cohomological-cft-2016.pdf`（118页，Oron Propp notes，last updated 2017-08-21） | 印刷=PDF−4；Lecture18 印刷76–80=PDF80–84；(18.1) 印刷77=PDF81，Claim18.6/Cor18.7 印刷78=PDF82 |
| seidel | 用户文献库 `…/11_Notein 笔记与分区/Seidel, Fukaya categories and Picard-Lefschetz theory.pdf`（334页） | PDF=印刷+8；§18f PDF289–290=印刷281–282；§18j起点 PDF294=印刷286；Thm18.24 PDF295=287、Cor18.25 PDF296=288。**`daily_verify_src/seidel.pdf` 是 Ducrohet arXiv:math/0512597 的错误文件，未使用** |
| satake17 | `dv_scratch/src_c/f17_geometric_Satake.pdf`（38页，Arun Debray notes，2017-12-16） | 印刷=PDF；Def2.4/Thm2.5 p.3；Def3.5 p.6 |
| glc3 | `D:/数译发布/langlands_src/glc-iii-parabolic-2409.07051.pdf`（v1，330页）；项目 `源码/original.tex` 及 arXiv e-print TeX | PDF=印刷；Thm5.2.3/图(5.10) p.83；§5.4 pp83–85；§6 从 p.86，§7 pp104–110 |
| csw | `_dv_2026-12-21_groupA_sources/Witten1989_Quantum_field_theory_and_the_Jones_polynomial_Edinburgh.pdf`（CMP 121 351–399，49页扫描） | 印刷=PDF−350；H^0 p.369=PDF19；Ward/共形块 pp370–372；§3.4 p.373=PDF23；§5 pp396–397=PDF46–47；关键处对页图/文字层 |
| geoq | 下载 `https://sili-math.github.io/notes/Quantum_Mechanics_and_Geometry.pdf`（338页，author Nov/Dec 2025 draft） | 英文原版印刷=PDF−1；Def5.1.5 p.251=PDF252；g_J/Hermitian p.252=PDF253；Prop5.1.9 pp254–255=PDF254–255 |
| kshms | `datasets/_audit/third_party_2026-11-26/tmp/sources/kshms.pdf`（arXiv:math/0011041v2，66页） | 印刷=PDF；定义17 p.29=PDF29；ρ 局部系定义在 Definition16 p.29 |

## 2. 关键证据的复现命令/核法

- PDF 文本：`pdftotext -f N -l M -layout <pdf> -`（或 `-raw` 保留阅读序；表格/图式以 `pdftoppm -f N -l N -r 120 -png` 渲染后用页图核对）。本批 MiKTeX Poppler/pdftoppm 可用。
- 卡内子串：`json.loads(raw)` 后取字段，`norm=lambda s: re.sub(r"\s+","",s)`；校验 `norm(card_says) in norm(raw_card_text)`。records 所有 `card_says` 已用 Python 对原卡 raw JSON 验证通过。
- 证据引文：子代理对各自 PDF 文本层做 NFKC+空白折叠匹配；lead 对合成后每张 issue 的 field/card_says/evidence 逐项复核，并对新增/修改的 sy02-158 TeX 句、satake pitfall、seidel pdf_pages、改判 critical 的 glc3 formulas[0] 再次实读原文。TeX 引文为源码逐字（允许为排版而断行）；扫描 OCR 的引文是文本层逐字（上下标/连字在 notes 中说明，不改变词义）。
- 关键公式页图核对：
  - Gaitsgory p.64 `…quotient of Q_Q…`：PDF文本层+arXiv e-print L5138 双证；`Q_G` 定义 p.43/L3594，`Q_{G,G}` 定义 p.43/L3611–3618。
  - Arthur p.157：`Φ'_M,h'_M,χ(M_γ),q(M_γ)` 直接页图（en.pdf p.157）核对；p.157–160 证明链 `To establish…` → `…theorem follows.`.
  - Grassmann p.69：`Proposition 3.6` 及证明页图直接核对；确认原文 print 的 `μ(OX[1])>μ(E[1])` 是源文方向笔误，卡写 `<` 正确；`Cor3.4 If X=S is a surface`、`higher dimensions modulo codimension≥3` 取 PDF68 文本。
  - Raskin PDF81/84：式(18.1) `Hom(K×/(K×)^n, μ_n)` 与 Cor18.14 `Hom_cts(G, μ_n)` 文本层/页图。
  - GW08 PDF59/60 页图：Fig.9 从右向左 (b) 为 3,2；Fig.10 从右向左 3,3,2,1 为非增；正文“as one approaches boundary from bulk”。由此确认 key_points[1] 把 n1 放边界附近方向反。
  - Witten PDF23（印刷373）：item (i) 明写 “For the Riemann sphere with no marked points, the Hilbert space is one dimensional”。PDF20（印刷370）说 genus>1 Ward 不一致决定。
  - Si Li 英文原版 PDF252–255：Def5.1.5、g_J 链、Hermitian h(ju,v)=-i…、Prop5.1.9 及 polar decomposition 全部逐行核对；卡公式与约定无误。
  - Beuzart arXiv TeX L1811 `Z_\psi^\heartsuit=Z_{Z(\widehat G)\widehat G_X}(\phi)`；L1822–1829 Thm3.16 无关；L2020–2029 Theorem3.22 仅 `m_H` 的 ceil/floor；`m_X=deg BC` 在 Remark3.23 L2036–2040；L1748 非阿基米德 standing hypothesis。
  - Witten TeX `main_orig.tex` L399 `\def\W{{\mathcal W}}`、L419 `W is … quotient of \W by \G`、L412–413 act trivially on \W、L821–822/838–849 公式与 bonus。

## 3. 版本限制与排除项

- `sy02-31` 最终 AMS 出版卷 PDF 未直接读取；作者公开的 IHES-2022 版 41 页与出版 pp125–165 对应（page+124），定理/推论编号与正文引文逐项一致。因此判 pass/issue 的内容证据均取作者版；出版卷页码映射来自任务 README 及页数对应。
- `sy02-158` 未直接读取 AMS 出版 PDF；arXiv:2509.18062v1 为作者公开版（134页，To appear PSPM）。卡中出版印刷页引用不据此判错；问题均为正文数学/假设。
- `lbook04` 原出版社 PDF 不在盘，工程仅有英文 OCR 抽文与两页图；关键对偶次序/原书 × 排印以 p255 页图目视确认。OCR 有噪声，不以噪声字面作结论。
- `csw` 为扫描 OCR，个别符号/空格仅用于检索，关键句已对 PDF 文本层/页图复核。
- `daily_verify_src/seidel.pdf` 是错误同名陷阱（Ducrohet，《The action of the Frobenius map on rank 2 vector bundles…》，math/0512597，50页）；实际 Seidel 334页原书已从用户文献库读取。
- 网络端公开作者/arXiv 文件仅下载到临时 `_work/downloaded` 作取证，不提交版权 PDF；仓库只保留记录/摘要/本笔记。
