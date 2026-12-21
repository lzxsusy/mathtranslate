# SY02-224 STYLE_GUIDE（译注本体例）

## 1. 底本与范围
- 底本为 arXiv:hep-th/0501015v3 的 LaTeX 源（`工程文件/work/arXiv源.tex`）；中文译文不删节，含摘要、§1–§5、附录 A、致谢；参考文献保留英文原貌。
- 引用的「原文 p.N」一律指 arXiv v3 PDF 第 N 页（1–34）。每一节/子节开头与原页跃迁处用 `\ysrc{N}` 作页边锚，置于两个段落之间，绝不放进标题参数、数学环境或表格。
- 保留原 `\section` 英文标题的中译与 `\label{...}`（内部 label 不改，供交叉引用）。公式编号由公共导言 `\numberwithin{equation}{section}` 自动生成，必须与底本一致：§3 六个、§4 十三个、附录 A 一个。

## 2. 术语与语体
- 强制使用 `工程文件/work/glossary.tsv` 的译名；新术语首次出现给「中文（English）」或括注，之后只用中文/固定英文。人名（Wilson、't Hooft、Montonen–Olive、Weyl、Goddard–Nuyts–Olive、Chern、Dirac、Higgs、Coulomb、Thirring、sine–Gordon、Majorana、Ising、Mandelstam、Seiberg、Maldacena 等）不音译。
- `operator` 用「算符」，`line/loop operator` 分别「线/圈算符」；`Wilson-'t Hooft` 译写 `Wilson--'t Hooft`（LaTeX 两个连字符）；`'t Hooft` 的撇号保留。不要将 't Hooft 译成「后测」。
- 「simply-laced」=「单边（simply-laced）」，不用旧译「单链」；「dyon」=「双荷子」；「scaling weight」=「标度权重」（$h_W$），「scaling dimension」=「标度维数」；「weight」在表示论用「权」非「重量」；「magnetic weight」=「磁权」。
- 文风：学术中文，简洁、忠实，保留作者的语气与论断强度。`we propose / we have to guess / conjecture / evidence` 分别译「我们提出/只能猜测/猜想/证据」，绝不写成「证明」「定理」。物理直观可以顺，但不得加原文没有的因果或结论。
- 英文缩写 SYM、CFT、BPS、GNO、ANO、SUSY、AdS、QCD 保留；首次可出现全称。

## 3. 公式、记号与源码卫生
- 数学照原稿逐符号转写（可整理空白，不改符号）。所有原始 `\label{eq}` 保留；所有 `\cite{key}` 保留且不改 key。不要使用 Unicode 数学字符，正文用 LaTeX 数学。
- 原稿 preamble 宏在 `源码/preamble.tex` 已定义；chunks 中不再重定义。常用：`\g,\t,\hg,\tG,\hG,\W,\ZZ,\RR,\CC,\PP,\TT,\tQ,\tq,\tA,\tF,\bD,\O,\Tr,\Re,\Im,\ot,\ra`。特别 `\t` 是mathfrak t，不是文本重音；`\O` 是花体 O；`\SS` 是黑体 S。
- 标点：中文用全角；数学、英文和引用 `\cite{}` 周围的空格自然；破折号用 `---`（中文语境可保留）；避免直引号，中文引号用「」。
- 脚注：原稿若出现 footnote 要保留原脚注内容（转译），不要用译注替代。译者的补充一律 `\zhnote{...}`，并在末尾括注 `[来源：原文 p.N]` 或 `[来源：本库 SY02-113 glossary/原文 §...]`；无外部依据时写 `[译者按，无外部依据]`。每块 0–3 条，确有歧义/笔误/术语首次处才加，不要满页译注。
- 不改原稿数值因子、不「修正」公式；发现疑点记合同下的存疑栏（或报告给 Lead），由 Lead 决定是否加译注。
- 不在 chunks 写 `\documentclass`、`\usepackage`、`\begin{document}`；只写正文。中文摘要和参考文献不归施工手。

## 4. 每块交付
- 只写自己的 `源码/chunks/chNN.tex`，保留所有原公式、段落、脚注的语义；从 chunk 开头到最后一句（含紧邻的致谢如属于本块）。
- 自检：`chNN.tex` 内 `\begin{equation}`/`\end{equation}`、`\label`、`\cite` 计数与原文相应行段一致；括号平衡；没有残留连续英文正文（人名、术语/参考文献除外）。
- 在 `工程文件/work/contracts/chNN.md` 的「交付记录」追加 3–5 行：完成/公式与标签计数/译注数/存疑=无。
- 不在对话框贴全文；用写文件工具落盘。
