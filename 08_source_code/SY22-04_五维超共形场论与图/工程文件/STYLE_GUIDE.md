# SY22-04 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md` 与 `17_仓库理念与上传规范.md`；本文件只写本工程的差异与裁决。
> 上位文件冲突时以《纪律》为准。术语已冻结，见 `工程文件/work/glossary.tsv`；定义见 `definitions.tsv`。

## 一、文体

1. 中文书面语，物理论文语体；一句一个逻辑重心，主谓早出现。不用「被……所……」「进行……的讨论」「对于……而言」「使得……得以」。
2. 英文术语、人名与汉字之间留半角空格：`5d SCFT`、`CFD`、`Calabi–Yau 三维流形`、`Witten 等`；行内公式与汉字间由 xeCJK 自动加间距（源文不强加显式空格，与原译稿统一）。
3. 汉字之间一律全角标点（，。；：、（）「」《》——）；数学模式内部不加中文标点。英文人名/基金/机构/会议名内部保留原标点。
4. 人名保留原文，不音译：Seiberg、Morrison、Apruzzi、Lawrie、Lin、Schäfer-Nameki、Wang、Distler、Heckman、Mekareeya、Tomasiello、Zafrir、Weidner、Dynkin、Chern、Simons、Calabi、Yau 等；Chern–Simons 不写「陈–西蒙斯」。
5. 原文的 `We propose` / `we predict` / `It would be interesting` / `are evidence` 等语气照译，不升格为断言，也不弱化；「预言」「证据」「一致」「有待确定」等词与原文对应。

## 二、数学零改动（硬规则）

以下一律原样照排，一个字符都不改（`tools_checkchunks.py` 与 `tools_matheq.py` 机器核对）：

- 行内 `$...$`；`equation`/`align`/`aligned`/`split`/`array` 等环境内的全部内容（含空格、换行、`\cr`、`\,`、`\;`、`\quad`）；
- 自定义宏 `\be...\ee`、`\ba...\ea`、`\nn`、`\mc`、`\ptl`、`\mb`、`\mbf`、`\bp/\ep`、`\fracs`、`\argmax`、`\argmin` 原样使用；不换成「标准」写法；
- `\label{}`、`\ref{}`、`\eqref{}`、`\cite{}` 的参数（底本疑似笔误也不改；本工程正文的公式/引用未发现需改的数学笔误）；
- `\includegraphics` 的文件名/星号/选项：只对图 1 高度 `.5\textheight`→`.78\textheight` 并加 `\centering`、图 2 `.919\textheight`→`.90\textheight` 做版式调整（见 HANDOFF 偏差 2），其余逐字不变；
- 图环境、图注里的数学与 `\label{fig:...}` 原样；`\caption{...}` 只译人话。

**要译的**：正文人话；节标题；`\caption{}` 的人话；`\footnote{}`（原文 2 个脚注）的人话；`\hbox{}`/`\text{}` 里的人话（本稿仅式 (6) 表头 `\hbox{SCFT Flavor Symmetry $G_F$}`→`\hbox{SCFT 味对称性 $G_F$}`，`$G_F$` 保留）；`\emph{}`/`{\it ...}` 内的人话并保留命令；`\href{url}{here}` 的链接文字 `here`→`此处`，URL 原样。

**断行**：不改公式本体；靠 `\emergencystretch=6em`、`\tolerance=5000`、`\allowdisplaybreaks[1]` 与行宽控制；重公式页无 Overfull（实测 0）。

## 三、结构与编号

- 底本为 revtex4-1 letter：`\section{Introduction}` … `\section*{Acknowledgements}`。成品用 article+ctex，`\thesection` 重定义为 `\Roman{section}`，保持 **I–VI**；致谢为 `\section*{致谢}`（不编号）。
- 公式、图、脚注、参考文献编号由 LaTeX 自动生成：**式 (1)–(16)**、**图 1–2**、**脚注 1–24**（其中 1–2 为原文脚注、其余为 `\zhnote` 译注；`\footnote` 顺序排版）、**参考文献 [1]–[28]**，与底本一致。
- 原文脚注 2 个保留：§II 的单边情形说明（含 `\cite{ALLSWPartI}`）；§IV 的补充材料链接（URL 原样）。
- 分块规则：块边界=节边界或公式密集段的自然边界（见 `chunks.json`）；块文件只含 `\section`/正文/环境，不含导言区；保留源块 `%` 注释行（可译，但不删信息）。本稿 chunk 首行注释为 `% chNN 译稿（源：src_chunks/chNN_src.tex，原文行 a–b）`。

## 四、译注（`\zhnote`，22 条，每块 2–3 条）

- 命令：`\zhnote{...}`（前导区定义为蓝色脚注，带 `\ifhmode\nobreak\fi` 防标号单独成行）。
- 每条以来源标记开头：`[来源：原文 §x pN]`（依据底本自身位置与内容）或 `[译者按：…]`（译者补充的解释）。`translate_kit check` 实测：译注 22 条，缺来源 0。
- 内容限于：疑似笔误/原文用词、易混记号（$n$ 非自旋、$F_i$ 是标记曲线、$R_n$ 的两分量是 $SO(4)\cong SU(2)\times SU(2)$ 表示指标）、图内英文保留说明、式 (11) 箭图竖直链、式 (6) 列布局、式 (5) 下标类型、$Sp$ 计数口径、DOE 编号照录、术语首次出现（marginal、simply-laced、CFD 等）。
- **修订记录**：初稿 ch06 式 (11) 译注（叉形误述）与 ch05 式 (6) 译注（列布局说反）经独立审校 review04 指出后已改正；ch04 式 (5) 下标类型按建议写清；详见 `reports/审校.md`。

## 五、术语（冻结，详见 glossary.tsv / 04-术语文献勘误.md）

- `Combined Fiber Diagram (CFD)` → **组合纤维图（Combined Fiber Diagram，CFD）**；正文以 CFD 为主，§I 首次给全称，§II 定义处再次给出；**不译图内已有英文标签**。
- `marginal theory` → **边缘（marginal）理论**；`marginal / top CFD` → **边缘 / 顶层 CFD**；`descendant` → **后裔**；`CFD-transition` → **CFD 跃迁**；`edge` 无。
- `flavor symmetry` → **味对称性**（与全库「味对称」同义）；`superconformal flavor symmetry` → **超共形味对称性**；`flavor enhancement` → **味对称性增强**；`flavor rank` → **味秩**。
- `conformal matter (CM)` → **共形物质（CM）**；`minimal CM` → **极小共形物质**。
- `quiver` → **箭图**；`linear quiver` → **线性箭图**；`hypermultiplet` → **超多重态**；`bifundamental` → **双基本超多重态**；`flavor hypermultiplet` → **味超多重态**；`fundamental` → **基本超多重态**；`matter hypermultiplets` → **物质超多重态**。
- `Coulomb branch` → **库仑分支**；`BPS state` → **BPS 态**；`BPS spectrum` → **BPS 谱**；`little group` → **（有质量）小群**；`moduli space` → **模空间**；`spin 0` → **自旋 0**（保留原文引号含义，见注）。
- `M-theory / F-theory` → **M 理论 / F 理论**；`Calabi–Yau threefold` → **Calabi–Yau 三维流形**；`canonical singularity` → **典范奇点**；`resolution` → **消解**；`holonomy` → **和乐**；`wrapped M2-brane` → **缠绕的 M2-膜**。
- `Chern–Simons level` → **Chern–Simons 能级**（记 $\kappa$；$SU(k-2)_\kappa$）；`theta angle` → **θ 角**（原文 `$Sp(k-3)_0$`、`$Sp(k-3)_\pi$` 的下标是离散 θ 角，不是 CS 能级，见 ch04 注）；`simply-laced` → **单边（simply-laced）**；`rank one` → **秩一**；`isolated SCFT` → **孤立 SCFT**。
- 符号照原文：$G_F$、$G_{6d}$、$H_F$、$F_i$、$C_i$、$\mathcal S$、$\mathcal M_C$、$\Phi_C$、$R_n$、$\widehat D_{2k}$、$\widehat{G_{6d}}$、$\kappa$、$\theta$、$\pi$、$\mathrm{rk}(H_F)$、$SU$、$Sp$、$SO$、$U$、$E_1$、$\tilde E_1$、$E_0$、$N_F$ 等不替换、不音译。

## 六、块内结构与自检

1. 每块首行注释；块内保留源文的公式环境、脚注（脚注只译人话）、`\label`/`\ref`/`\eqref`/`\cite`。
2. 交稿前机器自查：`python 工程文件/work/tools_checkchunks.py -v`（8/8 PASS）、`python 工程文件/work/tools_matheq.py -v`（16 + 113 条一致）。
3. 译注不得放进行间公式内部；放在中文句子末尾或句号后。本稿已按此排；式 (6) 注在公式后正文句末。
4. 标点：中文之间全角；数学后中文句号紧接 `$`；`\zhnote` 前不留半角空格。`check` 中文间半角标点 0。
5. 残留标记（TODO/FIXME/待补/待核/XXX/???）0；黑名单来源 0。
6. 图注译后结尾用中文句号；`\label{fig:...}` 置于 `\caption` 内末尾（源文即如此）。公式 `\label` 保留在 `equation` 开始处（源文位置）。
7. 版式调整（非数学）必须登记 HANDOFF：图 1 `\centering` + 高度 `.78\textheight`；图 2 高度 `.90\textheight`；`\raggedright` 用于参考文献消 Underfull；`\renewcommand{\href@noop}[2]{#2}`、`\natexlab` 忽略、`\unskip` 收尾为参考文献显示层修正。
