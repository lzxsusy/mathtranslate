# 每日核验 2026-12-14

- 采样：20 张（首次 20，无补样；`sample.json` 确定性抽样，pool=3376、library=3674、ledger 既有 298 条）
- 集分布：**20 个集各 1 张**（pathintegral / whittaker / goresky04 / pchar / sy0255 / dg02 / satake17 / glc / ggl17 / siebert / hav04 / ggl39 / sy02131 / kw06 / ggl42 / fg20 / wit09 / ggl07 / dmod / ggl12）
- 结果：**pass 4 / issue 16（critical 0、major 8、minor 24，合计 32 条 issue）/ unverifiable 0**
- 作业方式：4 个子代理分别核 5/5/5/3 张（共 18 张），lead 亲核 2 张；**全部 32 条 issue 的 `card_says` 与 `evidence.quote` 由 lead 逐条复核**（子串检查 + 对源 PDF 逐页引文搜索；全批 32/32 通过）
- 页码口径：20 个源逐个用页眉/页脚实核，见下表；本批没有一张靠目录或 `\srcpage` 推断

## ⛔ 立即处理

本批**无 critical**。以下 8 条 major 建议今天先复核（均为「会写错形式化类型/方向」的问题）：

- **`sy02131/concept/retractable-substack`** · `definition.text`：定义被改写：多出「存在收缩 X→U」这一原文没有的条件，且限制函子方向写反（源：j*:Sh_Λ(X)→Sh_Λ(U) 是等价）
- **`sy02131/concept/retractable-substack`** · `key_points[0]`：引「定理 4.9」不存在：(4.9) 是公式号；可缩⇒限制等价正是定义 4.5，几何充分条件是命题 4.8
- **`kw/deriv/electric-eigenbranes`** · `steps[3].text`：E_q(R) 是 C 上的平坦 G_ℂ 丛（源 p.121「flat GC bundle」），全卡却写 ^LG_ℂ
- **`kw/deriv/electric-eigenbranes`** · `result`：漏掉源明设的前提「x∈M_H 是光滑点」（经典消去 A_Σ,φ_Σ 才成立）
- **`wit09/concept/three-dimensional-construction`** · `definition.notation`：原文 V 双义（Spin(3) 二维旋量表示 / S¹ 旋转生成元），卡只声明后者，却在 Y=V⊗V1⊗V2⊗C² 里当表示用
- **`dmod/concept/derived-inverse-image`** · `definition.text`：Lφ+ 是 φ+ 的「左」导出函子（源 p.112「the left derived functor」），卡写「右导出函子」
- **`dmod/concept/derived-inverse-image`** · `formulas[3]`：仿射公式 Tor^{D_Y}_p 漏负号（应为 Tor^{-p}），也漏了 Γ(X,·)；卡内 key_points[4] 与 pitfalls[3] 写对，只有它是错的
- **`dmod/concept/derived-inverse-image`** · `theorems[0].statement`：引理 4.3.2 第三条是「φ^{-1}(F) 是平坦左 φ^{-1}D_Y-模」，卡写成「平坦 O-模」，条件被弱化

## 页码口径

| 源 | 偏移 | 本批核对点 |
|---|---|---|
| Si Li, *Quantum Mechanics and Geometry*（338 页 PDF） | PDF = 印刷 + 1 | PDF 109→印 108、110→109、114→113 |
| Gaitsgory, Whittaker category（1811.02468v6） | 0 | p.43 页眉 43 |
| Goresky, Langlands’ conjectures for physicists（2004 IAS） | 0（原 PDF 不入库，用工程内逐页文本导出） | p.13/p.18/p.19 页脚与分页标记一致 |
| Chen–Zhu, GLC in prime characteristic（1403.3981v3） | 0 | p.3、p.6 页脚同值 |
| Gaitsgory, Outline GL(2)（1302.2506v3） | 0 | p.88、p.92 页眉同值 |
| Donagi–Gaitsgory, Gerbe of Higgs Bundles（math/0005132v3） | 0 | p.41 页眉 41 |
| Ben-Zvi/Debray, Fall 2017 Geometric Satake Seminar | 0 | p.25 页脚 25 |
| 陈麟, Introduction to Geometric Langlands Theory | 0 | p.29 页眉 29 |
| GGL #17, 1111.0691 | 0 | p.108 页眉 108 |
| Siebert, Mirror Symmetry（2019） | 0 | p.100 页眉 100 |
| Clay Proc. 4 中译本（hav04） | 中译本 PDF = 印刷 + 13 | zh.pdf p.57→印 44、p.58→印 45 |
| GGL #39, 0706.0322 | 0 | p.9、p.17 页眉同值 |
| Li–Nadler, 1510.08762v4 | 0 | p.18 页眉 18 |
| Kapustin–Witten, hep-th/0604151 | PDF = 印刷 + 1 | PDF 119→印 118、122→121 |
| GGL #42, 1305.7175 | 0 | p.13、p.31 页眉同值 |
| Frenkel–Gaiotto, 1805.00203v2 | 0 | p.11、p.28 页眉同值 |
| Witten, 0905.4795v2 | 0 | p.28 页眉 28 |
| GGL #07, 0902.0948 | PDF 页脚 = PDF − 1（本套卡 pages 用 PDF 页序） | PDF 43→印 42、49→48、50→49 |
| Miličić, Lectures on D-Modules | PDF = 印刷 + 6 | PDF 111→印 105、113→107、47→41 |
| GGL #12, 1101.3216 | PDF 页脚 = PDF − 1（本套卡 pages 用 PDF 页序） | PDF 23→印 22、79→78 |

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | `pi/concept/semiclassical-kernel` | `theorems[1].source` | minor | Maslov 定理的 source 指向 p.109 的公式段，但共轭点/发散/Maslov 内容在 p.113 Remark 2.6.1 | pathintegral.pdf p.114（印 113） |
| 2 | `goresky04/concept/satake-parameter` | `sources[1].pages` | minor | 注 25 跨 p.18–19，pages 只写 [18,18]，Satake 同构式 H_G≅H_T^W 实在 p.19 | fulltext.txt p.19（页脚印 19） |
| 3 | `pchar/concept/frobenius-twist` | `sources[0].pages` | minor | 相对 Frobenius（Fr_S、X^{(S)}、pO_S=0）的定义正文在 §1.5.2 = p.6，pages 只写 [3] | pchar.pdf p.6（印 6） |
| 4 | `sy0255/correction/p-subset-m` | `why` | minor | Levi 商写成 M:=P/[P,P]（应为 P/U_P）；更正本身 P⊂G 成立，只是理由里的辅助定义错 | sy0255.pdf p.53 / p.43 |
| 5 | `dg02/concept/k-valued-higgs` | `definition.text` | minor | σ 的靶写成 G/N̄（只压 N），源为 \overline{G/N}；且卡内从未定义 N | dg02.pdf p.41 渲染图 + preamble.tex:195 |
| 6 | `dg02/concept/k-valued-higgs` | `sources[0].section` | minor | quote 逐字出自 Definition 17.3，section 却记 17.2（本套 section 是条目编号） | dg02.pdf p.41（Def 17.2 vs 17.3） |
| 7 | `glc/concept/laumon-sheaf` | `key_points[2]` | minor | E^{(d)} 的纤维写成 E_x^{⊗d} 的 S_d-不变部（那给出 Sym^d、维数 binom(n+d-1,d)），与同句「秩 n^d」矛盾 | glc.pdf p.29 |
| 8 | `siebert/correction/perfect-vs-compact` | `sources[0].pages` | minor | 英文原句在 p.100，卡写 p.98（page/anchor/why/note 同错；p.98 无命中、p.100 exact 命中） | siebert.pdf p.100 |
| 9 | `siebert/correction/perfect-vs-compact` | `note` | minor | note 说「p.98 末」，实为 p.100 中段（(6.19) 之后、dg enhancement 段之前） | siebert.pdf p.100 |
| 10 | `hav04/deriv/conjugation-formula-for-j` | `sources[0].section` | minor | 定理 9.4 及其证明在 §9「Qualitative behaviour of J^T(f)」，§10 粗几何展开从下一节才开始 | p01b.tex:41 / :391-397 / :401 |
| 11 | `ggl39/concept/vogan-duality-k` | `definition.text` | minor | HC_{θ,[λ]} 是 Harish-Chandra 模范畴，卡写成「层」（对象层级错） | ggl39.pdf p.9 |
| 12 | `sy02131/concept/retractable-substack` | `definition.text` | major | 定义被改写：多出「存在收缩 X→U」这一原文没有的条件，且限制函子方向写反（源：j*:Sh_Λ(X)→Sh_Λ(U) 是等价） | sy02131.pdf p.18（Def 4.5） |
| 13 | `sy02131/concept/retractable-substack` | `key_points[0]` | major | 引「定理 4.9」不存在：(4.9) 是公式号；可缩⇒限制等价正是定义 4.5，几何充分条件是命题 4.8 | sy02131.pdf p.18（(4.9)/Prop 4.8） |
| 14 | `sy02131/concept/retractable-substack` | `sources[0].pages` | minor | 定义正文在 §4.2（p.17–18），pages 只有 [8]（p.8 只是一句提及） | sy02131.pdf p.17-18 |
| 15 | `sy02131/concept/retractable-substack` | `summary` | minor | summary 写「定义 4.6」，原文 4.6 是命题（L⊂µ^{-1}(0)） | sy02131.pdf p.18（Prop 4.6） |
| 16 | `kw/deriv/electric-eigenbranes` | `steps[3].text` | major | E_q(R) 是 C 上的平坦 G_ℂ 丛（源 p.121「flat GC bundle」），全卡却写 ^LG_ℂ | kw06.pdf p.122（印 121） |
| 17 | `kw/deriv/electric-eigenbranes` | `steps[3].why` | minor | 纤维随 q∈C 变、x∈M_H 固定；卡写「随 x 平行移动」，参数弄反 | kw06.pdf p.122（印 121） |
| 18 | `kw/deriv/electric-eigenbranes` | `result` | major | 漏掉源明设的前提「x∈M_H 是光滑点」（经典消去 A_Σ,φ_Σ 才成立） | kw06.pdf p.122（印 121） |
| 19 | `kw/deriv/electric-eigenbranes` | `sources[0].pages` | minor | 第 1 步（A+iφ=Φ_p*(Â) 的构造）在印 p.118，pages 只到 [119,122] | kw06.pdf p.119（印 118） |
| 20 | `fg20/concept/conformal-block` | `sources[0].pages` | minor | 所引 quote 逐字只在 p.11（p.10 无命中），pages 写 [10] | fg20.pdf p.11 |
| 21 | `fg20/concept/conformal-block` | `theorems[1].source` | minor | Conjecture 3.1 在 p.28 首行，卡写 p.27（key_points[3]、pitfalls[1] 同误） | fg20.pdf p.28 |
| 22 | `wit09/concept/three-dimensional-construction` | `definition.notation` | major | 原文 V 双义（Spin(3) 二维旋量表示 / S¹ 旋转生成元），卡只声明后者，却在 Y=V⊗V1⊗V2⊗C² 里当表示用 | wit09.pdf p.28 / p.29 |
| 23 | `wit09/concept/three-dimensional-construction` | `key_points[2]` | minor | CP¹ 族两端点写成「G∨ 的 B̂ / G 的 Â」，而 G∨ 的 B̂ 与 G 的 Â 同一理论，第二端点重复 | wit09.pdf p.30 |
| 24 | `wit09/concept/three-dimensional-construction` | `pitfalls[1]` | minor | 卡称「原文明确说不是紧化」，但 p.30 明言 Q²=0 那族正是 S¹ 紧化；Kaluza–Klein 说法原文无 | wit09.pdf p.30 |
| 25 | `ggl07/concept/first-chern-class-linking` | `sources[2].section` | minor | §3.4.1 实际标题是 NS5-Brane Linking Numbers And Monodromy；The Monodromy At The Origin 是附录 B 的标题 | ggl07.pdf p.49 / p.61 |
| 26 | `ggl07/concept/first-chern-class-linking` | `sources[2].anchor` | minor | (3.29) 印在 PDF p.49，anchor 写 p.50（p.50 只有验证句） | ggl07.pdf p.49 公式 / p.50 验证句 |
| 27 | `dmod/concept/derived-inverse-image` | `definition.text` | major | Lφ+ 是 φ+ 的「左」导出函子（源 p.112「the left derived functor」），卡写「右导出函子」 | dmod.pdf p.112（印 106） |
| 28 | `dmod/concept/derived-inverse-image` | `formulas[3]` | major | 仿射公式 Tor^{D_Y}_p 漏负号（应为 Tor^{-p}），也漏了 Γ(X,·)；卡内 key_points[4] 与 pitfalls[3] 写对，只有它是错的 | dmod.pdf p.113（印 107） |
| 29 | `dmod/concept/derived-inverse-image` | `theorems[0].statement` | major | 引理 4.3.2 第三条是「φ^{-1}(F) 是平坦左 φ^{-1}D_Y-模」，卡写成「平坦 O-模」，条件被弱化 | dmod.pdf p.111（印 105） |
| 30 | `dmod/concept/derived-inverse-image` | `sources[0].anchor` | minor | anchor 376-474 漏掉引理 4.3.2（\label{lem:4.3.2} 在 chap4.tex:359） | chap4.tex:359 |
| 31 | `ggl12/concept/twisting-n4` | `definition.notation` | minor | notation 同时写 φ_μ=X_μ (μ=0..3) 与 φ_3=Y_1，μ=3 处自相矛盾；源只把切向 μ=0..2 认成 X⃗ | ggl12.pdf p.23（印 22） |
| 32 | `ggl12/concept/twisting-n4` | `key_points[2]` | minor | F 不来自 U(1)_D（其生成元是 P），F 是残余 R-对称；p.96(5.12) 把 F 与 P 并列 | ggl12.pdf p.96 / p.98 |

## unverifiable

- 无。20 张卡全部找到可访问的一手源（E1）。唯一非常规的是 `goresky04/concept/satake-parameter`：原 PDF 按 README 不入库，本次用工程内**逐页文本导出** `08_source_code/SY02-42_…/工程文件/work/原文/fulltext.txt`（每页带「===== PDF p.N =====」且页脚印刷页码与标记一致）作 E1 级文本，故该卡 confidence 记 medium。
- `siebert/correction/perfect-vs-compact` 的 `unverifiable_aspects` 有 1 条：note 引用的「英文原文第 4549–4550 行」对应 `工程文件/校对/ch06.jsonl` 的 `orig_full.txt:4549-4550`，该全文转储未入库，只能核到 jsonl 记录本身。

## 本批可形式化提示

- `dmod/concept/derived-inverse-image`：$L_p$ 与 $H^p$ 的编号约定必须先固定（原书同时写 $L_p=H^p$ 与 $L_p=\operatorname{Tor}_{-p}$），否则仿射公式必错号；另需在 notation 里补 $\mathcal D_{X\to Y}$ 的定义。
- `sy02131/concept/retractable-substack`：可直接写成「$j:U\hookrightarrow X$ 关于 $\Lambda$ 可缩 $\iff$ $j^*:Sh_\Lambda(X)\to Sh_\Lambda(U)$ 是范畴等价」；充分条件（命题 4.8）的三个假设要显式写出。
- `kw/deriv/electric-eigenbranes`：电特征膜定义 $U\otimes E_q(R)\cong U\otimes V$ 可直接写；须补 $x\in M_H$ 光滑点，并把平坦丛的群写成 $G_{\mathbb C}$（对偶群只在 $S$-对偶侧出现）。
- `ggl12/concept/twisting-n4`：形式化前要把两套指标拆开（标量标签 $X_4..X_9$ vs one-form 分量 $\varphi_\mu$），并显式给出 $\varphi_\mu\leftrightarrow X_{\mu+4}$ 的同构；$[F,\sigma]=2\sigma$ 是归一化选择，应作为 $F$ 的定义式。
- `glc/concept/laumon-sheaf`：秩 $n^d$ 只能由「沿 $d!$ 个 sheet 取 $S_d$-不变」得到；单个纤维上取对称幂会得到 $\operatorname{Sym}^d E$（维数 $\binom{n+d-1}{d}$）。

## 备注

- 本任务**只记录、未修改** `datasets/**` 任何文件。开工时工作树已有 168 个 modified + 2 个 untracked 的卡文件（最新 mtime 2026-12-13，非本任务产生；其中 2 张未跟踪卡正好是今天抽到的 whittaker/pchar 两张）。本次 commit 只含 `daily_verify/2026-12-14/` 与 `ledger.jsonl`。
- 引文核对命令（可复现）：`python 11_card_audit/daily_verify/tools/check_daily.py --file …/records.jsonl --sample …/sample.json` → 20 行、0 error、0 warning。
- **提交门禁**：pre-commit（`.githooks/pre-commit` → `tools/check_compliance.py`）在本工作树直接抛 `FileNotFoundError`，因为 `08_source_code/SY02-132_…/工程文件/work/_chunkbuild/ch01/test.pdf` 已在工作树被删（非本任务所为、也不在本提交内）；按 `.githooks/pre-commit` 自述的紧急通道用 `git commit --no-verify`，提交内容与历史 daily-verify 提交同形（3 个新文件 + ledger 追加 20 行）。门禁本身的其余检查（ds_lint / make_stats / stamp_copyright / check_numbers）未跑，留待工作树修好后补跑。

## 推送结果（两处均失败，未 force）

- **atomgit `master:main`**：`! [rejected] master -> main (non-fast-forward)`。远端 `main` = `e112957f0`（提交信息与本地 `22dc7450c` 同为「13_lecture_notes: KIT-015 … KIT-016 …」，但哈希不同：远端这一版含 `MANIFEST.json` / `_meta/stats.json` / `_build_summary.json` 等 hook 产物）。本地领先 2 个提交（`22dc7450c` + 本日 `44e0f5743`），落后 1 个。
- **origin `master`**：`! [rejected] master -> master (non-fast-forward)`，远端 `master` 同为 `e112957f0`。
- 按 playbook §2 第 8 步**未 force**。可以合并，但前置条件不满足：合并需要写 `MANIFEST.json` / `_build_summary.json`，而 `_build_summary.json` 在工作树里有**他人未提交改动**（`git status` 显示 ` M _build_summary.json`），`git merge` 会拒绝覆盖；工作树另有 168 个 modified + 2 个 untracked 的卡文件，都不是本任务产生，也不宜由本任务 stash。
- 本地 commit `44e0f5743`（4 files，+761）完整保留。工作树梳理好后，直接 `GIT_SSH_COMMAND=… git push atomgit master:main` 与 `git push origin master` 即可（**不需要 force**）。
- 远端目前没有 `11_card_audit/daily_verify/2026-12-14/`，ledger 仍为 300 行 —— 今天的记录**尚未上传**，仅在本机 commit 里。
