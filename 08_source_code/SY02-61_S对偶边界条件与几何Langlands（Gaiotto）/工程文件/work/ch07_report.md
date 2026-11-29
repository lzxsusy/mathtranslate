# ch07 报告（原书 p.48–54；work/pages/p049–p055）

## 范围与结构

- 底本：Gaiotto, arXiv:1609.09030v2，块内页脚页码 48–54，对应 `工程文件/work/pages/p049.txt`–`p055.txt`（pages.json 的 book 页码比页脚页码大 1，p056/p057 不存在）。
- B.3.6 从 N=4 SQM 到膜（4 段）
- B.3.7 从膜到 SQM（7 段）
- 附录 C BBB 膜范畴（5 段）
- 附录 D 规范群约化（引言 3 段；D.1 Dirichlet 边界条件 7 段；D.2 Nahm 极点边界条件与界面 9 段）
- 参考文献 [1]–[25]（thebibliography）

说明：任务书写的是“ch07 = 附录 C/D + 参考文献”，但按页界本块还含附录 B 末尾的 B.3.6、B.3.7 两小节（ch06 止于 B.3.5）。已全部译出，未跨块重复。

## 公式

- (D.1) `\Phi=t^{+}+\Phi^{-}`，附 `[t^{-},\Phi^{-}]=0` 与 `E=E_H\otimes t^0(K_C^{1/2})`（后二者为行内公式，原文未编号）。
- 块内仅此一个编号公式，`\tag{D.1}` + `\label{eq:D.1}` 手写，未用自动编号。

## 结构与排版决定

- 附录标题用 `\section*{附录 C\quad BBB 膜范畴}` / `\section*{附录 D\quad 规范群约化}`，节号 C/D 与 B.3.6、B.3.7、D.1、D.2 全部手写保留（ctex 的 `\section` 会自动编号为阿拉伯数字，与原文 A/B/C/D 体系冲突）。
- 每个星号标题后补 `\addcontentsline`，并把标题里的数学写成 `\texorpdfstring{\(\cN=4\)}{N=4}`，避免 hyperref 书签告警。
- 参考文献放在块末：`\begin{thebibliography}{99}`，25 条 `\bibitem`，顺序与原文 [1]–[25] 一致，编号因此自动对齐。
- 正文引用一律纯文本 `[n]`，未改 `\cite`（与 ch01 一致，也避免跨块文献表缺项）。
- 沿用 `leqno`（preamble 已定），故 (D.1) 的编号排在左侧；原文在右侧。

## 原文笔误 / 可疑处与处理

| 位置 | 原文 | 处理 |
| --- | --- | --- |
| B.3.7 标题 | From branes **so** SQM | 按文意译为“从膜到超对称量子力学”，留 `% [Tutor Note]`，不加译注 |
| B.3.6 | “the Higgs field **C**” | 照原文保留 \(C\)，留 `% [Tutor Note]`；其余各处均为 \(\Phi\)，疑为笔误，待审 |
| D.1 | “\(E_H\)**.,**” | 多余逗号，按正常标点排，留 `% [Tutor Note]` |
| D.1 | “\(M_H(C,\mathbf{G_F})\)” | 按上下文应为 \(G_H\)；照原文保留 \(G_F\)，留 `% [Tutor Note]`，待审 |
| B.3.7 | “[24] An obvious family…” | 原文缺句号，译文正常断句 |
| 参考文献 [20] | “A.Braverman and D.Gaitsgory” | 补作者间空格；姓氏疑为 Gaitsgory，照原文拼写保留 |
| 参考文献 [15] | “Thesis (2015) .” | 去掉句号前空格 |
| 参考文献 [18] | “in preparation .” | 去掉句号前空格 |

## 术语

perfect complex 完美复形；quasi-isomorphism 拟同构；skyscraper sheaf 摩天层；structure sheaf 结构层；spectral curve 谱曲线；ground state 基态；commutant 中心化子；normalizer 正规化子；Slodowy slice Slodowy 切片；hyper-holomorphic 超全纯；hyperkähler 超凯勒；Nahm pole Nahm 极点；Chan–Paton bundle Chan–Paton 丛；SQM 超对称量子力学（首次出现括注，其后用缩写）。

## 译注 / 脚注

- 脚注 1（附录 C）：Del Zotto–Bhardwaj 合作来源，对应原文脚注 8。
- 脚注 2（D.1）：\(N_{G'}(G)/G'\) 的刻画，对应原文脚注 9。
- 脚注 3（D.2）：切片的 \(s,\Phi s,\Phi^2 s\) 旗描述，对应原文脚注 10。
- 块内未额外加 `yizhu` 框：术语与记号均可由正文上下文确定，避免注释密度超标。

## 编译

- 命令：`xelatex -interaction=nonstopmode main.tex`（ctexart + 工程 preamble + `\input{ch07}`，两遍），在独立临时目录 `_ch07_build/` 中编译，未动工程 `main.tex`。
- 结果：6 页，0 error，0 Missing character，0 Overfull；仅 1 处 Underfull hbox（badness 1117，参考文献 [9] 行，属长斜体标题的两行段落，可接受）。
- 已目检 6 页渲染图：(D.1)、三个脚注、C/D 标题层级、文献表编号与斜体均正常。

## 遗留

- \(G_F\) 与 Higgs 场 \(C\) 两处是否按原文保留，建议终审时与 ch06/ch08 的记号统一后决定。
- 参考文献 [20] 姓氏拼写（Gaitsgory / Gaitsigory）保持原文，未擅自改。
- (D.1) 编号位置受全局 `leqno` 影响在左，与原文右侧不同；如需全书统一，应在 preamble 层面处理，不在本块改。
- 本块未处理 TOC 页码/书签的最终样式，待整本编译时复核。
- 一致性：ch04、ch05 正文节均用自动编号的 `\section{...}`（编号跨块连续）。本块附录必须保留字母节号，故用 `\section*`+手写字母；若 lead 决定附录也走自动编号（会得到 11、12…），只需把 C/D 两处标题改回 `\section{附录 C …}` 并删掉对应的 `\addcontentsline`，B.3.6/B.3.7/D.1/D.2 同理。
