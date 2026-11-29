# ch02 报告（原书 p.9–16）

## 范围与结构

- §2 Neumann 型边界条件与物质界面（p.9–p.16 顶部）
  - §2.1 纯 Neumann 边界条件
  - §2.2 边界超多重态与界面超多重态
    - §2.2.1 BAA 扭化
    - §2.2.2 BBB 扭化
  - §2.3 边界规范理论
    - §2.3.1 BAA 扭化
    - §2.3.2 BBB 扭化
  - §2.4 向光滑 sigma 模型的推广
- 产物：`源码/chunks/ch02.tex`，182 行；无 `\documentclass`/`\begin{document}`/`\input`，只含正文。
- **切块说明（与 BRIEF 的页界不完全一致，需 lead 知悉）**：BRIEF 以页为界，ch02 = 原书 p.9–16。实际操作按“整节”切：§2 整节留在 ch02，p.16 页顶属于 §2.4 收尾的两段（“…与 §5 的 Dirichlet 与 Nahm 极点边界条件等价。”、“…见 [20]。”）也留在 ch02；p.16 页底开始的 §3 标题、§3 开头三段及此后全部内容移入 ch03。理由：若严格按页切，§3 的节标题与前三段会被切到 ch02、正文留在 ch03，违反“保留原文节号与顺序”的硬要求。ch03 首行仍以 `% [原书 p.16]` 标注。

## 公式（编号与顺序照原文）

- (2.1) `\Phi=\mu(Z)`
- (2.2) `(E,Z)\to(E,\Phi=\mu(Z))`
- (2.3) `W[Z,\bar A]\equiv\int_C\langle Z,\bar\partial_A Z\rangle`
- (2.4) `\frac{\delta W}{\delta Z}=\bar\partial_A Z=0,\quad \Phi=\frac{\delta W}{\delta\bar A}=\mu(Z)`
- (2.5) `E=E',\quad \Phi=\Phi'+\mu(Z)`
- (2.6) `\mathcal V(C,G,M)\equiv(\det D_N)^{-1/2}\Lambda^\bullet D_N`（原文上标即 `\bullet`，未改成 `*`）
- (2.7) `\mu_B(Z)=0`
- (2.8) `(E,E_B,Z)\to(E,\Phi=\mu(Z))`

公式号在左，与原文一致（preamble 已 `\PassOptionsToPackage{leqno}{amsmath}`，第 10 行）。

## 译注

- 译注 1（p.9，BBB/BAA 与 RW/mRW 的对应顺序）：原文两句的对应是 BBB→RW、BAA→其镜像 mRW，“\(B\) 或 \(A\) 超荷”同序；不注明容易被读成同序并列。`[来源：原文 p.9 同段]`
- 全文译注密度：约 4.5 千汉字 1 条，符合 BRIEF“每千字 ≤3 条”。

## 翻译决定

- `moment map` → “矩映射”（依 `01_corpus_zh/数语规范/TERMS.tsv` T1211；SY02-37 的 glossary 保留英文，但数语规范为准）。
- `S-duality` → “S-对偶”；`half-BPS` → “半 BPS”；`interface` → “界面”；`brane` → “膜”；`matter interface` → “物质界面”；`hypermultiplet` → “超多重态”；`tri-fundamental` 未出现。
- `SQFT` 首次出现给全称：“\(\mathcal N=4\) 超对称量子场论（SQFT）”。
- 花体记号严格区分：\(\mathcal Z(C,G,M)\)、\(\mathcal Z_M\) = 辅助空间；\(Z\) = 超多重态复标量；\(\mathcal L_M(C,G)\) = BAA 膜的支撑；\(\mathcal M(C,G)\) = p.12 的拉格朗日对应里的模空间（原文用花体，非 \(M_H\)）；\(\mathcal V\)、\(\mathcal D\) = 超全纯层/Dirac–Higgs 丛；\(\mathcal B_M\) = p.13 的层。preamble 无 `\cB`/`\cD`，已直接写 `\mathcal{B}`/`\mathcal{D}`。
- 原文 p.16 用 `\({}^\vee G\)`（上标 ∨ 在 G 前），与 ch01 的 `\LG` 不是同一记号；为忠实原文，本章遇 \(\vee G\) 一律排 `\({}^\vee G\)`，未改写成 `\LG`。**若 lead 认为全书应统一为 `{}^L G`，需回改 ch02:171–180 一带。**
- 原文 `bi-fundalental`（p.19，ch03）等笔误按正常拼写译，不在此章。
- 原文 “we expect / should / is reasonable to” 一律译作“我们预期 / 应当 / 可以合理地说”，不升格为定理语气。

## 原文笔误（按正常拼写译，未加译注）

- p.9 “thee-dimensional”（应为 three-dimensional，三维）出现一次。
- p.11 “the submanifold manifold \(\mathcal L_M\)” 重复用词（译作“子流形 \(\mathcal L_M\)”）。

## 核对与编译

- 底本：`工程文件/work/pages/p009.txt`–`p016.txt`；并用本地 PDF `C:/Users/admin/Downloads/g1609.pdf` 逐页渲染核对（`gaiotto_tmp/pages/b009.png`–`b016.png`，book page N = PDF 第 N+2 页）。所有公式、花体字母、上下标均以图像为准（文本层丢上下标）。
- 试编译：在 `C:/Users/admin/Downloads/gaiotto_tmp/texcheck/`（preamble + ch01–ch03 + test.tex）执行 `xelatex -interaction=nonstopmode -halt-on-error`，exit=0，无 Missing character、无 Undefined control sequence；ch02 占 test.pdf 第 6–11 页。
- 全书唯一一条 Underfull hbox 来自本章 `ch02.tex` 156–157 行：段首 \(M_H(C,G)\times M_H(C,G_B)\) 使首行偏松（badness 1314），不影响阅读；若要消除，可在该句前调整语序或让 \(\mathcal V(C,G,M)\) 提前出现。
- 已渲染检查：ch02 首页与译注 1、公式 (2.1)–(2.6)、§2.3/§2.4 各页，未见溢出或断行错误。

## 遗留

- 英文词在中文段内会被断字（见 ch03 报告“全局排版建议”）：本章 “Grassmann” 被断成 “Grass-mann”。建议由 lead 在 preamble 统一加 `\hyphenation{...}`，本章未擅自改 preamble。
- \({}^\vee G\) 与 `\LG` 的记号并存（见上），待 lead 定全书口径。
