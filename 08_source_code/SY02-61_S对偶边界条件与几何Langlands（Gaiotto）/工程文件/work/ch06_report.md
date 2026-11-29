# ch06 报告（附录 B.2 末 -- B.3.5）

## 1. 交付物

- 文件：`源码/chunks/ch06.tex`，340 行，只含正文（无 preamble/document/input）。
- 节标题：**星号 + 显式编号**（`\subsection*{B.3\texorpdfstring{\quad}{ }Dirac 算子}` + `\addcontentsline`），共 1 个 `\subsection*` + 5 个 `\subsubsection*`（B.3.1–B.3.5）。理由见 §9「编号方案」。
- 公式：(B.15)--(B.44) 共 30 个，编号连续、无缺号，全部用 `\begin{equation}...\tag{B.x}\label{eq:B.x}\end{equation}`。
- 译注：4 条（`yizhu` 环境，编号由环境自动生成）。
- 未改动：`main.tex`、`preamble.tex`、`ch01.tex` 及其他 chunk 一律未动（只写了 `ch06.tex` 与本报告）。

## 2. 页数范围（注意页偏移）

| 项 | 值 |
| --- | --- |
| 工程分页 | `work/pages/p041.txt` -- `p048.txt`（8 页） |
| 纸面页码（原书） | pp.40--47 |
| PDF 页码 | 43--50（`bookpage n = doc[n+2]`） |
| 内容跨度 | 附录 B.2 末（“In particular, the supersymmetric ground states…”）到 B.3.5 末（“…continuum of states touching the ground states.”） |

`work/pages/pNNN.txt` 的页眉标号整体比纸面大 1；ch06.tex 内的页标记按纸面写 `% [原书 p.40]` 等。

与 ch05 的接缝：本块从 (B.15) 起，开头 “In particular” 承接 ch05 末的 (B.14)（`{Q_α,\bar Q_β}=ε_{αβ}H`）。若 ch05 结尾没有排到 (B.14)，需在合稿时补。

## 3. 逐式核对方法

1. 底本 PDF（arXiv:1609.09030v2）200 dpi 整页渲染，先定位每式的行位置；
2. 对**凡有上下标、分块矩阵、箭头方向、正负号的式子**，用 PyMuPDF 600 dpi 局部裁切复核（`C:/Users/admin/Downloads/ch06_tmp/mk.py`，`bookpage n = doc[n+2]`）；
3. 特别复核并已确认的点：

| 式 | 易错点 | 结论 |
| --- | --- | --- |
| (B.16) | 指数 | \((\bar Q_\zeta)^\dagger=\zeta^\dagger Q_{-1/\zeta^\dagger}\)，指数确为 \(-1/\zeta^\dagger\) |
| (B.17) | 左端 | 原文左端印作 \(\partial_uQ_1\)；因题设 \(\partial_uQ_2=0\)，与 \(\partial_u(Q_1+\zeta Q_2)\) 自洽，**不是笔误**，照排 |
| (B.18) | 第二组 | \(\partial_{\bar u}Q_2=[Q_1,C_{\bar u}(\zeta)]\)，与 \(\partial_uQ_1=[Q_2,C_u]\) 不对称，照排 |
| (B.20) | 两个导数的 bar | \(\partial_{\bar u}+\zeta\partial_v\)、\(\partial_{\bar v}-\zeta\partial_u\)（第二式的 bar 在 \(v\) 上） |
| (B.23) | 指标 | \(\partial_{I(\alpha}Q_{\beta)}=0\)（\(I(\alpha\) 与 \(\beta)\) 分列，是原文写法） |
| (B.27) | 负号 | 第一行第一个箭头带负号：\(W\xrightarrow{-\bar A_\alpha}V\)；第二行两条箭头均无负号 |
| (B.29) | 两处正负号 | \(Q_\alpha\) 首项为 \(-\xi_+\bar A_\alpha x_-\)；\(\bar Q_\alpha\) 为 \(x_+A_\alpha\xi_-+\xi_+\bar A_\alpha y_-\)（末项是 \(\bar A_\alpha\)，不是 \(A_\alpha\)） |
| (B.31) | bar 的分布 | \(\bar p_y\eta_\alpha+\bar\eta_\alpha\bar p_x+\psi\bar A_\alpha x+yA_\alpha\bar\psi\)；第二式 \(p_y\bar\eta_\alpha-\eta_\alpha p_x-\bar xA_\alpha\bar\psi+\psi\bar A_\alpha\bar y\) |
| (B.32) | 末两项 | \(\psi\bar A_\alpha\eta^\alpha+\bar\eta^\alpha A_\alpha\bar\psi\)（\(\eta\) 的上指标与 \(\psi\) 的 bar 位置） |
| (B.33) | 第二行符号 | \(J^\dagger,\ B_2^\dagger+z_2^\dagger,\ -B_1^\dagger-z_1^\dagger\) |
| (B.34) | 列向量 | \((J;\ B_2+z_2;\ -B_1-z_1)\)，行向量 \((I\ \ B_1+z_1\ \ B_2+z_2)\) |
| (B.39) | 分块 | \((\bar D_A,\Phi;\ \bar\Phi,-D_A)\) |
| (B.41) | 分块 | \((-\bar D_1,\bar D_2;\ D_2,D_1)\) |
| (B.42) | 箭头标签 | \((\bar D_2;\bar D_1)\) 与 \((-\bar D_1\ \ \bar D_2)\) |
| (B.43) | 与 (B.42) 的差别 | 标签为 \((\bar D_2+\zeta D_1;\ \bar D_1-\zeta D_2)\) 与 \((-\bar D_1+\zeta D_2\ \ \bar D_2+\zeta D_1)\) |
| (B.44) | 第二个导数 | \(Q_2=\tilde\partial_y+Q_2^{\mathrm{aux}}(y)\)，是 **tilde** 不是 bar（与 (B.40) 的 \(\partial_x\) 对应） |

## 4. 术语

按 `STYLE_GUIDE.md` §9 与 `TERMS.tsv`：

- Hamiltonian → 哈密顿量（T0825）；eigenvalue/eigenvector → 特征值/特征向量（T0557 frozen，未用「本征值」）。
- Dirac operator → Dirac 算子；zero mode → 零模；Fock space → Fock 空间；Hilbert 空间；instanton → 瞬子；superpotential → 超势；hyperkähler → 超凯勒（商/流形）；hyperholomorphic → 超全纯；hypermultiplet → 超多重态；Berry connection → Berry 联络；Hitchin 方程/模空间；Higgs 丛/场。
- SQM 在 §B.3 首次出现处括注「超对称量子力学（SQM）」。
- 保留了英文：BAA/BBB/BPS/Nahm/ADHM/Dirac--Higgs 丛、de Rham、Dolbeault、Beltrami、Kähler、twisted（见译注 4 说明为何不译「扭化」）。

## 5. 译注（4 条）

1. **(B.19) 后**：取 \(T_u(\zeta)=C_u/\zeta\)、\(T_{\bar u}(\zeta)=\zeta C_{\bar u}\)，(B.17) 化为 (B.18)，即 (B.19) 的 Lax 算子来源。[来源：原文 (B.17)--(B.19)]
2. **(B.23) 后**：\(I\) 标记复结构方向，\((\alpha\beta)\) 为对称化；原文未展开 \(I\) 的取值。[来源：原文上下文]
3. **(B.30) 后**：\((\det Z)^{-1/2}\) 是原文所取的归一化，未说明来源。[来源：原文上下文]
4. **(B.31) 后**：twisted hypermultiplet 与 hypermultiplet 并列，标量分处两个 \(SU(2)_R\) 三重态；不是「拓扑扭化」后的多重态。[译者按（无外部依据）]

## 6. 原文笔误登记（正文按正常拼写排，行末留 `[Tutor Note: …]`）

| 纸面页 | 原文 | 处理 |
| --- | --- | --- |
| p.42 | “are then used produce the desired output”（缺 to） | 译作「被用来产生所需的输出」 |
| p.45 | “de Rahm”（2 处） | 排作 de Rham |
| p.45 | “de Rahm comonology” | 排作 de Rham 上同调 |
| p.42 | “if we model locally the deformation space on \(C^{2n}\)” | 排作 \(\mathbb C^{2n}\)（原文该处 C 为黑体 \mathbb C） |

## 7. 编译验证（未编译整本）

在临时目录 `C:/Users/admin/Downloads/ch06_tmp/` 用 **同一份 preamble.tex** 生成 `test.tex`（ctexart + `\input{preamble}` + `\input{ch06}`）单独编译：

- `xelatex` 两遍通过，输出 7 页；
- 日志中 **0 个 Overfull / Underfull box、0 个 error**；
- 过程中发现并修掉一处真问题：正文里内联的 `% [Tutor Note: …]` 注释会吞掉同一行其后的整段文字，已把注释改为独占行尾（`(B.26)` 后与 de Rham 段各一处），修复后已核对“具体地说…”“另一方面，\zeta=0 处…”两句确实出现在 PDF 文本中；
- 未触碰 `main.tex`，未在工程目录产生任何辅助文件。

## 8. 遗留与建议

1. **(B.34)/(B.42)/(B.43) 的箭头标签字号**：用 amsmath 的 `\xrightarrow` 排标签，字号为 scriptstyle，与原书（约 7pt）相近但略小；若合稿后觉得偏小，可统一改用 tikz-cd 重排，属排版取舍，不影响内容。
2. **(B.23) 的 \(I\)**：原文未说明 \(I\) 的取值范围，译文照排并加译注；若后续与 Kapustin--Witten 的记号对读，可再补一处交叉引用。
3. **页偏移**：本块按纸面页标注；若全书的页眉/页码方案统一改用 PDF 页码，需要全局替换 `% [原书 p.N]` 注释。
4. **ch05 接缝**：ch06 以 (B.15) 开头、(B.14) 应在 ch05 末尾，合稿时请确认。
