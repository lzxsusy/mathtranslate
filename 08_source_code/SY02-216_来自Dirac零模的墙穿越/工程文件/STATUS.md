# SY02-216 状态

- 状态：**已完稿**（2026-12-16）。译文、成品、资料卡、工程记录、投稿信息齐。
- 成品：`成品/SY02-216_来自Dirac零模的墙穿越.pdf`，51 页，766,231 字节，sha256 前 16 位 `d2800e21a018140d`。
- 底本来源：**arXiv LaTeX 源码**（`work/arxiv_src/WCDv3.tex`，tar.gz 解出；ASCII 无需转码）为主；PDF 提取文本（`work/fulltext.txt`）仅用于通读与页锚。图 1 原件 `SU3Defects.pdf` 同源。
- 质检：xelatex 三遍 **0 error / 0 Overfull / 0 Underfull / 0 Missing character**；`translate_kit.py gate` ✓、`contract --check` ✓、`check` 全过（黑名单 0、译注来源缺失 0、引用闭合、残留 0、译注密度 0.5/千字）；公式编号 (2.x)–(E.x) 与原文逐一对应（脚本核对）。
- 施工日志：
  1. prep（61 页，37.5K tok）→ 按章节边界重切 10 块（budget 全块 <10K tok）。
  2. 通读 fulltext.txt 全文（分 10 次读完 4678 行）→ 通读笔记 + 疑点 14 条（含 2 处原文疑似笔误、1 处歧义 S₂、1 处记号 𝓡/R，全部查证归零）。
  3. 术语对齐：TERMS.tsv + 10_gmn_series 总表 + SY01-38/109/117/153 glossary；偏离项登 glossary 依据列与资料卡 04。
  4. 契约 10 卡填实签审 → 样板段 sample.tex（§3.0）→ gate ✓。
  5. 分块翻译 ch01–ch09（公式逐式照源码）；refs.tex 62 条照录。
  6. 编译排障两轮：① amsart 禁用 \rm/\bf/\cal → 内核 \DeclareOldFontCommand 恢复；② fontspec 默认 math 重映射使 amsart \Small/\footnotesize 下 `\textfont6/7 undefined`（摘要与脚注数学报错）→ `\PassOptionsToPackage{no-math}{fontspec}` 根治（数学字形回到 LM/CM，与底本 pdflatex 一致）；③ 原文 align 裸 \cr 在新 amsmath 报 Misplaced \cr → 非末行改 `\nonumber\\`，编号位置与原文一致（逐节核对 40/38/36/24/20/28/15/35 条）。
  7. 中途一次脚本事故（迭代中改写同一文件导致 ch02–ch07/ch09 损坏）→ 七块全文重写并复核，环境配平 begin=end。
- 遗留问题：
  - 1 条无害字体警告：`TU/FandolSong-Regular(0)/m/sc` 未定义（amsart \address 小型大写作用于中文），ctex 自动替换，与 SY02-102 同。
  - 原文疑似笔误 2 处（(3.28) ½、(4.31) R^j）照录+译注，待主智能体/读者反馈。
  - (4.15) 的 M_halo/m_halo、(C.13)/(C.23) 的 δαβ/δη、(D.6) 的 H_I(â) 三处原文小不一致照录未注（不致误读，已登资料卡 04）。
- 下一步：主智能体登记 RELEASE_REGISTER / .gitignore（work/ 内 L4 材料：底本.pdf、arxiv_src*、fulltext.txt、pages/）与推送；本会话不做 git 操作。
