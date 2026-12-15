# SY02-215 施工日志（STATUS）

- 状态：**已完稿**（2026-12-15 晚，一夜施工）。
- 成品：`成品/SY02-215_膜弯曲与单极子模空间.pdf`，43 页，1,602,253 字节，sha256 前 16 位 `fe7dcaff6a868bfc`。

## 做了什么（按时间序）
1. **第 0 步**：读纪律 v2.1 与流程提效 v1、模板六件、样板工程 SY02-109（main.tex 体例/导读/refs/资料卡五件套/投稿信息）与 SY02-102 坑记录；TERMS.tsv 与 SY02-114/117/128/137 glossary 术语对齐。
2. `kit prep`（50 页 → fulltext/pages/chunks.json）；`curl` 下载 arXiv e-print（tar.gz，1.0 MB）解到 `work/arxiv_src/`：`MRVdimP2_v2.tex`（1283 行，ASCII）+ `.bbl`（46 条）+ 17 个图 PDF。chunks.json 按节界重切为 9 块（2-4/5-9/10-14/15-17/18-21/22-27/28-34/35-41/42-47），`budget` 全部 ≤7K tok。
3. **用了源码还是 PDF**：**以 arXiv LaTeX 源码为准**（公式/编号/图/文献逐字照抄）；PDF 仅用于通读（fulltext.txt 全文一遍读完）、页码锚（\ysrc=底本 PDF 页）与页界切块。图件直接取源码包内 PDF（无需裁图、无需 EPS 转换），实测全部 ≤14.8cm < 版心 15.8cm，自然尺寸嵌入。
4. **A 段**：通读笔记（1.4K 字级）→ 疑点清单 17 条（YD-01–17，全部「已解」，含 3 处原文笔误的独立验算）→ glossary 122 条（依据列全填，含 TERMS 偏离理由）→ definitions 20 条 → 样板段 sample.tex（§2 开头）→ 9 张契约卡填实签字 → `contract --check` ✓、`gate` ✓。
5. **B 段**：ch01–ch09 逐块翻译（每块先读对应 tex 源码段再落笔），9 张衔接卡齐。译注 8 条，全部带来源（A 级=原文引文 arXiv 号；I 级=本库工程）。
6. **C 段**：main.tex（SY02-109 preamble + 作者宏照录 + bbm→\mathbb 替代 + 数学尺寸预热盒）+ front/导读.tex（约 2 页）+ refs.tex（bbl 照录）。xelatex 三遍：**0 error / 0 Overfull / 0 Underfull / 0 Missing character / 0 悬空引用**（唯一警告为 FandolSong sc 形状替换，与 SY02-102 相同的无害项）。`kit check` 全部通过、`gate` 复跑 ✓。成品已拷贝。

## 环境坑与修法（供后续工程复用）
- **scriptfont 未定义**：xelatex + ctex(fandol) 下，文档首个数学式若出现在 \small（amsart 摘要）或 \footnotesize（脚注）语境，报 `! \scriptfont 6 is undefined (character 3)`（SY02-109 因摘要无上下标数学式而幸免）。修法：\AtBeginDocument 里放空盒预热 `\setbox0=\hbox{$0^0=\mathrm{A}^2\ \mathbb{R}^3\ ...$}`（见 main.tex 注释），一次修复所有小字号数学。测试记录在 `work/pretest/`。
- **bbm 宏包**：Type3 位图字体无法嵌入 xelatex，`\mathbbm` 重定义为 `\mathbb`（AMS 黑板体），形状微异、含义相同。
- **xy 宏包**：`\usepackage[matrix,arrow]{xy}` 在 MiKTeX xelatex 下正常（Xy-pic 3.8.9），(4.3) 交换图照抄。
- **mathpzc**：正文用 `\mathpzc{g}` 表转移函数，`\DeclareMathAlphabet{OT1}{pzc}` 在 MiKTeX 下可用。
- **作者单字母宏**（\a\b\d\t\S\o\l\r\f\m\n\p\z\e\g\G\D\L\k\O）会覆盖 LaTeX 文本重音命令，但与 amsart+ctex+xy 组合实测无冲突——务必在包加载后再定义（照原文顺序）。

## 原文疑似笔误（全部照录，未改）
1. §7 正文（底本 p.34）冒泡后荷写作 (p¹−1, p²+1)，与图 12 图注/图内标签 (p¹+1, p²−1) 矛盾；电荷守恒与 (0,1)→(1,0)、(0,2) 例子只支持图注。已加译注（ch07）。
2. 图 1 caption「mononpole」应为「monopole」；译文按「单极子」正译，勘误卡登记。
3. (6.6) X 表达式 coth 宗量脱漏因子 r（对照 (5.6)(5.10)(6.8)）；照录+译注（ch06）。
4. 小疵不影响译文：脚注 12「to to」、§8.3「weight ,and」逗号错位、「written down in in (6.20)」。

## 遗留问题
- 无阻塞项。可选项：① glossary 中 19 条术语未在译文正文出现（属预期备用条目，check 仅提示）；② 原文 (2.16)→(2.18) 改写依赖 [1] 的推导（权系对称性），译文照录未补证（疑点 YD-06，A 级引用已注明）；③ 成品 43 页 vs 底本 50 页系版式差异（amsart 更紧凑），页锚 \ysrc 按底本 PDF 页标注，对照无碍。
- 下一步（主智能体）：git 登记/推送、RELEASE_REGISTER 与 MANIFEST 更新（本会话按红线未做任何 git 操作）。
