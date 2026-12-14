# SY02-157 体例指南（译块施工用）

适用范围：`源码/chunks/ch01.tex`–`ch05.tex` 的译文；只约束译块，不改公共文件与 `源码/main.tex`。

## 0. 文件与编译
- 中文成品版按任务书用 **amsart + ctex/fandol、10pt** 装配；chunk 内不写导言区，不改文档类、字号、页面设置。底本电子源是 amsart 11pt，与中文成品版字号不同，这不属于 chunk 的修改范围。
- 只写 `源码/chunks/<chunk>.tex` 与 `工程文件/work/handoffs/<chunk>.md`；不改 `main.tex`、`main.bbl`、`refs.tex`、其他 chunk、glossary/definitions/contracts/通读笔记/疑点清单，不做 git 操作。
- 每个 chunk 必须能由主文件装配并通过 `python 工程文件/work/verify_chunk.py <chunk>`，输出 `OK <chunk>`。

## 1. 数学零改动（铁律）
以下内容逐字符保留，与 `excerpts/<chunk>.tex` 完全一致：
- 所有 `$...$`、`\[...\]`、`equation`/`align`/`align*`/`gather`/`multline` 环境及其上下标、分式、花体、括号层级；
- 所有 `\begin{...}`/`\end{...}`、`\begin{tikzcd}...\end{tikzcd}`（含 `\arrow` 的方向、标签、`[swap]`、行列顺序）；
- `\label`、`\ref`、`\eqref`、`\cite`、`\pageref` 的键与 `\begin{theorem}` 等的可选参数（如 `[\cite{dhy}]`）；
- 原文自定义宏：`\fg`、`\sC`、`\sD`、`\sE`、`\sF`、`\sG`、`\sH`、`\Bun`、`\Shv`、`\IndCoh`、`\QCoh`、`\on`、`\Gr`、`\fz`、`\Hecke`、`\Heckenaive`、`\regnaive`、`\bD`、`\check` 等；
- 源文件中同一意义的两种宏写法不得「顺手统一」：如 `\mod_{\on{reg,naive}}` 与 `\mod_{\regnaive}`、`\Gamma^{\Hecke}` 与 `\Gamma^{\Heckenaive}`、`\mathbb{D}` 与 `\bD`；照 excerpt 原样。
- 原文注释 `%` 行原样保留，不译、不删；`\begin{comment}` 块不动。
- 公式编号由 LaTeX 自动生成；不手写「(3.1)」式硬编码，不改 `\label{main}` 等标签。

## 2. 翻译范围
- 只译「人话」：正文句子、`\section`/`\subsection`/`\subsubsection` 标题文字、`abstract`、`\caption`、`\footnote` 正文、`\emph{...}` 内的英文词、`item` 与 `enumerate` 文本、图/表环境的说明文字、`\begin{conjecture}` 等定理类环境的说明文字（不是环境名）。
- `\texorpdfstring{...}{...}` 的第一参数可译，第二参数与标签不动；不确定就保持原样。
- 不译 `\operatorname{...}`、`\DeclareMathOperator` 名称、`\cite`/`\ref` 参数、宏名、`\label` 键。
- 不补写原文省略的论证、不删作者的评论句与 Remark、不改「we argue」为别的人称。

## 3. 术语冻结
- 以 `work/glossary.tsv` 为唯一裁决表（已含本块所需的核心词）；同一英文词全书统一。
- 高频定译：affine Grassmannian = 仿射 Grassmann 形（不写「簇」）；critical level = 临界水平；Kac–Moody algebra = Kac–Moody 代数；Moy–Prasad = Moy–Prasad（人名保留）；depth filtration = 深度滤过；depth zero = 零深度；purely of depth zero = 纯零深度；Hecke eigensheaf = Hecke 特征层；Hecke functor = Hecke 函子；t-structure = t-结构；t-exact = t-正合；generation = 生成（在余极限下），不取「代」；oper = oper（不译）；induction 相关术语按 glossary。
- 表外新词：先查 `01_corpus_zh/数语规范/TERMS.tsv` 与 `08_source_code` 既有工程术语表；无定译则保留英文并在首现处括注，或按上下文给通行译名并注明依据；不得自造。新词写入 `handoffs/<chunk>.md` 交 Lead 入表，禁止改 `glossary.tsv`。
- 人名与机构名保留原文（Beilinson、Bernstein、Frenkel、Gaitsgory、Moy、Prasad、Iwahori、Harish–Chandra、Hecke、Satake、Feigin–Frenkel 等），与汉字之间留半角空格；用 en dash 表示双人名时照原文（如 `Frenkel-Gaitsgory` 在摘要中原文用连字符，照录）。
- 术语与汉字之间、数字/公式与汉字之间留半角空格；中文标点用全角，英文/数学内部标点照原文。

## 4. `\zhnote` 用法
- 每块约 3–5 条，放在被注内容正后方（句号后或定理、公式后），只注真正需要的信息：易错记号/约定、原文「显然」跨过的步骤、背景直觉（一两句）；禁止空话。
- 两条固定形式，二选一：
  - `\zhnote{[来源：原文 §x p.y；…] …}`（A 级；页号以 `pages/` 实际页为准，来源可加 B/I 级并写工程编号或 Tag）
  - `\zhnote{[译者按（上下文推断，无外部依据）：…]}`
- 解释性译注必须有 A/B/I 级可追溯来源（A 级为主，B 级须与 A 交叉；I 级用于本库既有译法/术语）；无来源只能写「译者按（上下文推断，无外部依据）」。
- 禁止编造页码、定理号、链接、访问日期；禁止引用黑名单来源（§2.5.9）；不粘贴外部句子，只转述。
- 批注中不要再出现 `%`；不在注释里写跨行公式；不写成「待核」「TODO」。

## 5. 公式与图（含 tikzcd）
- 公式一律照抄：不改符号、不补括号、不调换箭头、不把 `\begin{equation*}` 改 `\[...\]` 或反之；不重新排版交换图。
- 图表编号（图、表、公式）保持原文；`tikzcd` 的列间距、行距、箭头标签按 excerpt；如某个标签是英文单词需译，只译 `\arrow[...]` 中引号内的文字字符串，并确认 LaTeX 可编译。
- 公式中的 `\Hecke_{\fz}`、`\Gamma^{\Hecke}`、`K_{x,r+}^{\circ}`、`\sC_{\le r}`、`\bD\sF` 等按原样；`\bD\sF` 在附录 A.1 是 $\Hom(\sF,-)$，不是 Verdier 对偶（§3.3 用 `\mathbb{D}\sF`），不要合并解释。
- 疑似公式笔误：照录，不悄悄改；在紧邻处用 `\zhnote` 说明「原文作 X，疑为 Y（待核）」并写入交接卡。

## 6. 原文笔误与歧义的处理
- 已知底本问题（不得在 chunk 中直接改正）：
  - §4.2 Theorem 4.6 与 4.7 证明中 $\Op_{\check{\fg}}$ 与全文 $\Op_{\check G}$ 不一致（疑点 Q16，记法待核）。
  - 附录 A.3 p29 的 `\sC\otimes_A D(X)` 按上下文应为 `\otimes_H`（疑点 Q17，待核）。
  - 附录 A.2 Lemma A.10 (5) 两端同式，应读作 coact 诱导的 $\QCoh(H)$-线性自等价（疑点 Q18，已解）。
  - 主定理编号是 Theorem 3.10（§3.4），不是 3.4.1（疑点 Q01）。
- 处理法：保留原文；在译文同处加 `\zhnote{[来源：原文 p.y；...] 原文作…；…}`；在 `handoffs/<chunk>.md`「存疑」栏登记；不将「修正」写进正文。
- 不改原文的「原书疑似笔误」为「正确公式」，也不以现代记号替换原文记号。

## 7. 中文文风
- 学术中文，一句一个逻辑重心，主语尽量早出现；避免「被……所」「进行……的讨论」「对于……而言」「其」指代不明。
- 长句（超过约 60–70 汉字）拆开；公式列举句可放宽。保持数学条件、方向、量词与范围词（「对所有」「存在」「当且仅当」）不被弱化。
- 保留原文的「we conjecture / we expect / it is unclear」等语气；原文是开放问题就译开放，不改成断言。
- 不使用「笔者」「我们可以看到」等添加语；不把作者的调侃删掉；不增删信息。

## 8. 交付前自检
- 运行 `python 工程文件/work/verify_chunk.py <chunk>`，必须 `OK <chunk>`；有 FAIL 就地修。
- 自检：数学命令与 excerpt 逐字符一致（可 diff 提取数学片段）；`\label`/`\ref`/`\cite` 未变；无 TODO/FIXME/待补/待核/XXX/???；中文无黑名单来源；每块 3–5 条 `\zhnote` 且都带来源标记。
- 交接卡 `handoffs/<chunk>.md`（≤200 字）写：块号、覆盖范围、汉字数、译注数、verify 结果、遗留/需 Lead 裁定事项、新增术语候选。
- 排版与编号异常、编译警告：记入交接卡，不擅自改全局设置。
