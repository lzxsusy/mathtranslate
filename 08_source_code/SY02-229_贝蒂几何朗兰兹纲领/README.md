# 《贝蒂几何朗兰兹纲领》中文译本 · 工程说明

## 一、来源

- 原文：David Ben-Zvi, David Nadler, *Betti Geometric Langlands*，arXiv:1606.08523（v1，2016-06-27 提交稿）
- 取用文件：arXiv 源码包 `https://arxiv.org/e-print/1606.08523`（gzip 压缩的单个 `.tex` 文件，解压后 2981 行、约 163 KB，无外部插图与独立 `.bib`，参考文献表内嵌于 `thebibliography` 环境）
- 英文基线：审校时在本地对 `英文原文.tex`（仅修复 5 处非 UTF-8 字节造成的排印损坏）及 `en_parts/` 分节原文逐节核对；按仓库 L4 规范，英文原文与分节切片不入库

## 二、仓库目录

| 路径 | 说明 |
| --- | --- |
| `成品/SY02-229_贝蒂几何朗兰兹纲领.pdf` | 成品（39 页，XeLaTeX + Fandol 编译） |
| `源码/中文译本.tex` | 中文主文件：沿用原文 preamble，定理名中文化，以 `ctex` 的 Fandol 字体集排版，按节 `\input` |
| `源码/zh_parts/00_标题与摘要.tex` | 标题、作者、摘要 |
| `源码/zh_parts/99_译者说明.tex` | 译者说明与术语对照表 |
| `源码/zh_parts/01_第1节_引言.tex` | §1 引言（含 1.1–1.4） |
| `源码/zh_parts/02_第2节_两个玩具模型.tex` | §2 两个玩具模型 |
| `源码/zh_parts/03_第3节_谱侧.tex` / `03b_…续.tex` / `03c_…再续.tex` | §3 谱侧（§3.1–3.13，分三个文件） |
| `源码/zh_parts/04_第4节_自守侧.tex` / `04b_…续.tex` | §4 自守侧（§4.1–4.10，分两个文件） |
| `源码/zh_parts/05_参考文献.tex` | 参考文献表（115 条，按学术惯例保留原文未译） |
| `源码/编译.sh` | 一键编译脚本（XeLaTeX 三遍） |
| `工程文件/审校报告.md` | 本次逐图核对、译文修订与编译验收记录 |

## 三、编译


```bash
cd 源码
./编译.sh
```

脚本在 `源码/` 依次运行三遍 `xelatex -interaction=nonstopmode -halt-on-error -file-line-error 中文译本.tex`，最后输出 `中文译本.pdf`。手动复现时可执行同样命令三遍。

依赖：TeX Live 或 MiKTeX 的 `xelatex`、`ctex`、`amscls`、`xypic`、`longtable`，以及发行版自带的 Fandol 字体（`FandolSong-Regular.otf`、`FandolHei-Regular.otf` 等）。主文件使用 `\usepackage[UTF8,heading=false,fontset=fandol]{ctex}`，不依赖系统安装 Noto CJK；这是本次为可复现构建作出的字体配置变更。

## 四、翻译约定

1. 只译正文文字。数学公式、宏定义、`\cite`（除一处经核实的键名排印错误）、`\ref`、`\label`、`xymatrix` 图、环境结构原则上照原样保留。
2. 原文中以 `%` 注释掉的段落原样保留、不翻译（不参与排版）。`\xymatrix` 在源码中共出现 59 次，其中 51 次参与排版，另 8 次位于整行注释中。
3. 参考文献表保留原文；人名、期刊名及 oper、gerbe、brane、cluster 等无通行定译者保留原文并在首次出现处说明。
4. 定理环境名中文化：Theorem 定理、Proposition 命题、Lemma 引理、Corollary 推论、Conjecture 猜想、Claim 断言、Expectation 预期、Definition 定义、Summary 小结、Note 说明、Remark 备注、Example 例、Notation 记号、Question 问题、Acknowledgments 致谢。
5. 章节编号、页眉页脚尺寸与原文一致；为避免含长公式的中文段落越界，仅增加 `\emergencystretch=3em` 的应急断行余量，不改变字号、页边距或版心。

## 五、最终核验指标

下列计数为去掉 `%` 注释后的有效排版计数；英文与中文分别统计。

| 项目 | 英文源稿 | 中文终稿 | 说明 |
| --- | --- | --- | --- |
| XeLaTeX 退出码 | — | 0（连续三遍） | 无致命错误 |
| Missing character | — | 0 | Fandol 字体下无缺字 |
| 未定义交叉引用/文献引用 | 原稿 `\cite{twisted}` 未定义 | 0 | 已改为 `\ref{twisted}`，并补回原稿置于 `\end{document}` 之后的 Solis 条目 |
| `\label` 数 | 40 | 40 | 一一对应，无重复标签 |
| `\ref`/`\eqref` 数 | 39 | 41 | 中文净增 2 处（含上述键名修正） |
| `\cite` 键调用数 | 154 | 153 | 英文多出的 1 处即 `twisted` |
| 参考文献条目 | 115 | 115 | 中文把 Solis 条目移入文献表 |
| 有效 `\begin{}` / `\end{}` | 77 / 77 | 81 / 81（仅 `zh_parts` 为 80 / 80） | 英文完整源与中文终稿装配口径；中文另有译者说明的 `quote`、两个 `itemize` 和一个 `longtable` |
| `\xymatrix` 出现数 | 59 | 59 | 其中有效 51、整行注释 8 |
| 有效交换图块 | 51 | 51 | 51 块逐一核对，源码逐块比较 |
| PDF 页数 | 源包所附旧中文成品 39 | **39** | 重编后总页数不变 |

最终日志中还剩 Overfull/Underfull 的精确条数及位置见 `工程文件/审校报告.md`；它们不涉及缺字、坏引用或交换图缺失。

## 六、源文与旧成品的已知问题

1. 修复源码中 5 处非 UTF-8 字节：`Expos\'es`、`Ast\'erisque`、Kashiwara 条目页码 `137--174`、Simpson 条目 `Algebraic geometry---Santa Cruz 1995`。
2. §4.9 `Remark~\cite{twisted}` 应为 `Remark~\ref{twisted}`，已改并加脚注。
3. §3.9 定理中 `adjoint-equivaraint` 为 `adjoint-equivariant` 之排印讹误，已加脚注。
4. 原文 §1.2 定义 `\D(M)` 时写“on $X$”，按上文显系 `$M$` 之笔误，译文按上下文作“$M$ 上”并在审校报告记录。
5. 以下原文缺陷译文照录、未擅改：§2.1 中不可约局部系统一处作 `\cL_\sigma`、一处作 `L_\sigma`；§3.6 中 `$\Coh(\Loc_\Gv(S^2))$ 是 $\Coh(\Loc_\Gv(S^2))$ 上的 $E_1$-模`（疑一处应为 `$\Loc_\Gv(S)$`）；`\cH^{\hat u}_{\Gv}=\Coh(\St^u_\Gv)` 的上标；`\St^u_\Gv` 定义中 `\wt\cN^\vee/B^\vee` 与 `\wt\cN^\vee/G^\vee` 不一致；§4.9.1 中未定义的 `\eta`（疑指 `\theta^\vee`）。
6. 原稿把 `\bibitem[Sol]{solis}` 放在 `\end{document}` 之后，故正文引用在原始排版中显示为问号；该文献条目真实存在，已移入参考文献表。原稿末尾此后还有不属于正文的残稿段落，未译。
7. 旧成品 PDF 的目录中“译者说明”“术语对照表”各重复一次，且目录页码与重编后的实际页码不对应；这是旧 `.toc`/旧编译状态与源码不同步造成的，不是正文重复。重编时已删除旧 `.toc/.aux`，并去掉 `\section*` 之后重复的 `\addcontentsline`，新 PDF 目录两项各只出现一次。

本译本未经原文作者审定，如有讹误由译者负责，引用请核对原文。逐图与逐条修订的完整记录见 `工程文件/审校报告.md`。
