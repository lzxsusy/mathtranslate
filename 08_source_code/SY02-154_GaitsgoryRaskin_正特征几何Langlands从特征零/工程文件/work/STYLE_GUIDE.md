# SY02-154 体例指南（STYLE_GUIDE）

> 适用范围：本工程 `源码/chunks/ch01.tex`–`ch10.tex` 的译文施工。与 `工程文件/work/译块须知.md` 冲突时，以译块须知及 Lead 的书面裁定为准；本指南只做细化与提醒。

## 1. 文档与编译环境

- 正文主文件为 `源码/main.tex`，文档类 `amsart`；Lead 已在导言区追加载入 `ctex`（`UTF8, fontset=fandol, scheme=chinese`）与 `geometry`、`marginnote`。
- `\zhnote` 已由 Lead 统一定义为蓝色【译注】脚注；`\ysrc` 已定义为页边原文页码标记。**译手不得在 chunk 中重定义这两个宏，也不得重新加载宏包。**
- 输出文件一律 UTF-8 无 BOM、LF 换行；不写 Git 操作，不改 `源码/main.tex`、`源码/refs.tex`、`源码/chunks/` 下他人文件及 `工程文件/work/` 公共文件。
- 原文页码以 `工程文件/work/pages/pNNN.txt` 的 PDF 页为准；正文里数式与结构以 `工程文件/work/excerpts/chNN.tex` 为唯一权威。

## 2. 数学零改动（最高优先级）

- 以下内容必须与 excerpt **逐字符一致**，复制后不得重排、改写或压缩空白：
  - 所有 `$...$`、`$$...$$`、`\[...\]`，以及 `equation`、`multline`、`align`、`gather` 等环境；
  - 所有 `\label`、`\ref`、`\eqref`、`\pageref`、`\cite`（含可选参数）的键；
  - 所有 `\begin{...}` / `\end{...}` 结构、`\CD...\endCD`、`\begin{tikzcd}...\end{tikzcd}` 与箭头、节点、`\arrow` 参数；
  - 所有原文自定义宏的调用与大小写，如 `\cG`、`\cM`、`\Bun`、`\Shv`、`\IndCoh`、`\LS`、`\Nilp`、`\Sat`、`\Eis`、`\Whit`、`\bH`、`\bW`、`\sfe`、`\sK`、`\sk`、`\sR_0`、`\BL`、`\sfp`、`\sfq`。
- **不要**把 `$$...$$` 改成 `\[...\]`，也不要把 `\CD` 改写成 `tikzcd` 或反过来。原文数学中的空格、换行与注释位置按原样保留。
- 只翻译人话：正文句子、`\title`/`\section`/`\ssec`/`\sssec` 标题中的人话部分、`abstract`、`\caption`、item 文本、`\footnote` 正文、`\emph{}` 内的英文词。原文 `%` 注释保持原样（包括被注释掉的整段公式，不译作正文）。
- 结构自检以 `python 工程文件/work/verify_chunk.py <chunk>` 为准，必须输出 `OK <chunk>`；`label/ref/cite` 键集合、`equation/multline/align/gather/itemize/enumerate/proof/tikzcd` 计数必须与 excerpt 一致。

## 3. 中文与术语体例

- 中文句子用学术中文，忠实、不增删、不改写论证强度。原文 `we argue` 译「我们论证」，原文的开放问题保留开放，不替作者下结论。
- 中文之间用全角标点：，。；：？！（）「」；中文与英文术语、数学符号之间按本库惯例留一个半角空格（如「几何 Langlands 猜想」「$\ell$-adic 层」）。
- 不使用「笔者」「我们看到」「值得注意的是」这类原文没有的语气词；不把长英文句机械切成短句而丢掉逻辑连接。
- 术语以 `工程文件/work/glossary.tsv` 为唯一裁决书；表外词先查 `D:\数译发布\gitee_shuyi\01_corpus_zh\数语规范\TERMS.tsv` 与 SY02-151/148/153 既有 glossary，都没有则保留英文、首次出现括注原文，并在交接卡报告 Lead，**不得自造中文**。
- 已冻结的关键写法：
  - `几何 Langlands`（人名与汉字间留空格）、`IndCoh`（归纳凝聚层）、`Shv`（保留宏）、`受限变差`（LS^restr 的 with restricted variation，待 Lead 最终统一）、`幂零奇异支撑`、`奇异支撑`（从 TERMS，不写「奇点支撑」）、`普遍局部无环（ULA）`、`邻近轮`、`消没轮`、`Poincaré 对象`、`Kirillov 模型`、`Zastava 空间`、`Hecke/Whittaker/Eisenstein` 等按 glossary 原样。
  - 保留英文不译的：Betti、étale、Frobenius、shtuka、Artin–Schreier、Satake、Harder–Narasimhan、Drinfeld、Laumon、Langlands 等；复合词按 glossary。
  - `「co」范畴` 的引号与下标 co 保留，不意译「余范畴」。
- 人名统一：Gaitsgory、Raskin、Laumon、Drinfeld、Lafforgue、Vinberg、Beilinson、Zastava、Kirillov、Whittaker、Eisenstein（正文复合词可用 Eisenstein，首次或独立出现可按 glossary 括注「艾森斯坦」）。

## 4. 译注（`\zhnote`）用法

- 每块约 2–5 条，放在被注内容正后方。格式必须是下列之一：
  - `\zhnote{[来源：原文 §1.3 p.11；…] ...}`；或
  - `\zhnote{[依据：原文 p.9；…] ...}`（只依赖原文上下文）；或
  - `\zhnote{[译者按（上下文推断，无外部依据）：…] ...}`（无 A/B/I 级来源）。
- 外部来源只允许 A/B/I 级：A 级为原文与原始论文/经典教材；B 级仅 nLab、Stacks Project、ProofWiki（须给条目/链接或 `Tag`，并与 A 级交叉）；I 级为本库既有工程术语表/批注，注明工程编号（如 `本库:SY02-151 glossary`）。
- **禁止** playbook §2.5.9 所列全部黑名单来源（低质二手内容平台、问答/视频课笔记、个人博客、AI 摘要、搜索引擎卡片等）进入任何译注、交接卡或工作文件；不编造页码、定理号、链接与访问日期。
- 解释性译注要给出具体信息（符号约定、跳步理由、与前后块的关系），不写「很重要」「值得注意」这类空话。禁止在 `\zhnote{...}` 内再嵌套 `}` 导致花括号失衡，也不要在注中写跨行公式。
- 原文疑似笔误：按原意译出，必要时在同处用 `\zhnote` 说明「原文作 X，应为 Y，理由……」，并写入交接卡；不得悄悄改数学。已登记项见 `疑点清单.tsv`：Q01（主定理 1.3.9(i) 重复带撇号）、Q02（we, we consider）、Q03（categorries）、Q04（Whttaker）、Q05（is a isomorphism）、Q06（evaluated an objects）、Q07（fomalism）。

## 5. 图、公式与引用

- 所有带编号公式（`equation`）照抄环境与 `\label`；不要手动输入「(1.3)」之类的编号，让 LaTeX 自动编号，正文用 `\eqref{}`/`\ref{}`。
- `\CD...\endCD` 与 `tikzcd` 都是原文的交换图：逐节点、逐箭头、逐上下标照抄，不改箭头方向、不省略 `\arrow[r, "f"]` 的可选参数。图不重画、不裁图、不并图。
- 遇到 `\begin{align}`/`\begin{multline}`：保留原环境类型与换行位置，不要合并；`multline` 不可换成 `align`。
- 公式中的人话（如 `\text{ is ULA }`）按原文照录；只译正文里、环境外的人话。定理环境名由 `main.tex` 自动生成中文（定理/命题/引理/推论/主定理/猜想/定义/注），不要手写「定理 1.3.9」去替代 `\ref`，除非原文正文本身是文字编号（原文几乎全部用 `\thmref` 等宏）。
- `\cite` 键与可选参数（如 `\cite[Theorem 14.3.2]{AGKRRV1}`）原样保留；不翻译参考文献标题、不改 `refs.tex`。

## 6. 原文笔误与边界处理

- 数学公式的疑似笔误（如 Q01）不得直接改正；正文照原式保留并在 `\zhnote` 说明，以原文他处或正确版本为准。中文语法/拼写笔误（Q02–Q07）按正确中文译出，不把英文错拼留在正文。
- 摘要与正文用语不一致（如「stack of Langlands parameters」与「prestack」，见 Q18）不得静默统一；按原文层次翻译，必要时加注。
- 术语冲突（「受限变差」vs「受限局部系统」Q08；「奇异支撑」vs「奇点支撑」Q09；ULA 的两种旧译 Q10）按本工程 glossary 与 `疑点清单.tsv` 结论执行，并报告 Lead；未裁定的 `待核` 项只可写「译者按（上下文推断）」降级批注，不得写成已核定论。
- 原书没有的推导、例子、背景，不写进正文；确需说明的只进 `\zhnote` 且给来源或注明「上下文推断」。

## 7. 交接与自检

- 每块只写两个文件：`源码/chunks/<chunk>.tex` 与 `工程文件/work/handoffs/<chunk>.md`（≤200 字：覆盖范围、译注数、存疑、verify 结果）。
- 交活前在工程根运行 `python 工程文件/work/verify_chunk.py <chunk>`；必须 `OK`。译文中不得残留 `TODO`、`FIXME`、`待补`、`待核`、`XXX`、`???`；黑名单词命中必须为 0。
- 交接卡中列出：块号、汉字数、译注数、verify 结果、需 Lead 裁定事项（若有）；不要复述正文。
