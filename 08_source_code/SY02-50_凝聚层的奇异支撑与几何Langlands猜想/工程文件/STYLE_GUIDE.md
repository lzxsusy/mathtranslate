# STYLE_GUIDE —— SY02-50《凝聚层的奇异支撑与几何 Langlands 猜想》

> 只写**差异**：通用体例见 `04_playbook/15_翻译工程模板.md` 与 SY02-49、SY02-33 等既有工程。
> 本文件是本工程（尤其并行译者）唯一的体例裁决依据。

## 1. 底本与页码

- 底本 arXiv:1201.6343v4，**158 页，印刷页 = PDF 页，偏移 0**。
- 每一页原文开头写 `\srcpage{N}`（N 为印刷页），页界落在段中时用 `\srcpageinl{N}`。
- 分节与编号**完全照底本**：`\section` 1–13、`\appendix` 后 A–H；小节用 `\subsection` 得 2.1、2.2 …；
  三级标题 `2.2.6.` 这类在底本是**无标题的编号段落**，一律写成
  `\numthm{2.2.6}` 紧跟 `\begin{definition}`？——不：底本 2.2.6 只是段落编号，不挂环境。
  处理办法：`\par\noindent\textbf{2.2.6.} 正文……`（保持编号，不造环境）。
- 定理类环境（Theorem/Proposition/Lemma/Corollary/Definition/Example/Construction/Remark/Conjecture/Claim）
  的编号 `X.Y.Z` 用 `\numthm{X.Y.Z}` 写在 `\begin{...}` **之前**（`\numthm{4.1.8}` 换行 `\begin{lemma}`）。
  原因：`\numthm` 只是 `\renewcommand{\thetheorem}`，而 amsthm 在 `\begin` 时就排出「定理 X」的标题头，
  写在环境里对编号**无效**。全库已统一，新增内容务必照此；
  底本跳号就跳号，不补号。证明体例：`\begin{proof}...\end{proof}`，底本末尾的 □ 不用手写。

## 2. 页眉与前置件

- 与 SY02-49 相同：`\pagestyle{plain}`（前置件），正文 `\sectionmark` 已由 preamble 处理。
- 不做章（`\chapter`），全书只有节；目录深度 `\setcounter{tocdepth}{2}` 已在 main 里由默认值给出（节+小节）。

## 3. 术语（与全库 termbase 对齐）

用 `工程文件/work/glossary.tsv`；关键裁决：
`singular support` 奇异支撑；`ind-coherent sheaves` 归纳凝聚层；`quasi-smooth` 拟光滑；
`DG scheme` DG 概形；`scheme of singularities` 奇点概形；`perfect complex` 完美复形；
`dualizing complex` 对偶复形；`Gorenstein` 保留；`geometric Langlands conjecture` 几何 Langlands 猜想；
`Hecke eigensheaf` Hecke 特征层；`spherical Hecke category` 球 Hecke 范畴；`geometric Satake` 几何 Satake；
`Eisenstein series` 艾森斯坦级数；`global nilpotent cone` 整体幂零锥；`oper` 保留 oper；
`flat connection` 平坦联络；`D-module` D-模；`local system` 局部系统；`deformation theory` 形变理论；
`cotangent complex` 余切复形；`Hochschild cochains` Hochschild 上链；`categorical trace` 范畴迹；
`proper` 紧合；`stack` 叠；`quotient` 商；`Springer resolution` Springer 消解。
- 中文与行内公式之间允许**一个半角空格**（原稿要求不留，实测 2500+ 处，改动无益且伤可读性，放宽）。
- 中文与拉丁字母之间**不加空格**；惟「人名 + 汉字」保留一个半角空格（`Koszul 对偶`、`Hecke 特征层`）。
- 首次出现的缩写给全称：`归纳凝聚层（IndCoh）`。

## 4. 公式与图表

- **文本层公式是坏的**，一律以页面 PNG（`工程文件/work/pages/pNNN.png`）为准逐符号重建；
  不确定处宁可写 `\yizhu`/`\yizhuw` 说明，不许猜一个"看起来像"的公式。
- 交换图用 `tikz-cd`：节点用 `\mathrm{Bun}_G` 这类语义宏，箭头标签贴原文。
- 底本公式编号 `(1.1)`、`(2.3)` 等：`\begin{equation}\label{eq:1.1}...\tag{1.1}\end{equation}`。
- 纯文本的 `→` 在正文用 `$\to$`；`≃` 用 `$\simeq$`；`∨` 上标（`G^\vee`）用 `^\vee`。

## 5. 脚注

- 底本脚注：`\ofn{...}`；译注：`\yizhu{内容}{来源}`（来源必须可查：`底本 §X.Y`、`nLab "词条"`、`[IndCoh, Def. 7.3.2]` 等），
  无外部依据写 `\yizhuw{...}`。**每节译注不超过 4 条**，只在术语/记号/勘误处加。

## 6. 文风

- 学术书面语，忠实直译，不增删论证；长句按中文习惯拆，但**不许丢条件**（"quasi-compact"、"eventually cocompact" 这类限定词必须译出）。
- 底本行文里的 "we" 译"我们"；"the reader" 译"读者"；"i.e." 译"即"；"cf." 译"参看"。
- 人名保留原文拼写（`Gaitsgory`、`Beilinson`、`Drinfeld`），不音译。
- 不使用第一人称口语、不写"译者认为"式议论（除 `\yizhu` 内）。

## 7. 每块自检

`python 工程文件/tools/check_section.py 源码/sections/<file>.tex`（检查未闭合环境、裸 `&`、中文夹空格等）。
至少保证：环境配对、`$` 配对、无 `TODO`、无本机绝对路径。

## 8. 附录

`\appendix` 之后 `\thesection` 已是 `附录~\Alph{section}`，`\thesubsection` 为 `\Alph.\arabic`；
附录文件里只写 `\section{中文标题}`，不写 `\appendix`、不手写编号。
本机跑 `check_section.py` 若报路径错（写手 tr-e 反馈过拼接 `.tex.tex`），直接改用
`xelatex -interaction=nonstopmode -halt-on-error` 单测该文件（前面加三行 `\documentclass`/`\input{../preamble}`/`\begin{document}`）。
