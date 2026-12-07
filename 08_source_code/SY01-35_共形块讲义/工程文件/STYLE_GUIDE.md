# STYLE_GUIDE · SY01-35 共形块讲义

本书体例继承 `04_playbook/01_数学文献翻译纪律.md` 与仓库既有 Neitzke 系列（SY01-27/28/29、QFTG、SNFN）；本文件只记差异与本书特有决定。

## 一、文体与标点

- 中文书面语；禁「被……所」「进行……的」「对于……而言」；长句拆分，一句 60–70 字以内。
- 全角标点；拉丁字母/缩写与汉字之间留一个半角空格（`顶点代数 $\vertex$`、`Virasoro 代数`、`Stokes 矩阵`）。
- 人名、人名命名的术语保留拉丁：Neitzke、Sugawara（菅原构造例外，按惯例中文）、Drinfeld–Kohno、Narasimhan–Seshadri、Beauville–Laszlo、Witten、Huang–Lepowsky、Turaev、Verlinde。
- 数字与数学符号用 `$...$`；公式内的中文（如「当」「对」「若」）用 `\text{}` 包裹。

## 二、公式与编号

- **公式编号照源码原样**：每个 `equation`/多行公式的编号行都给号，全书 307 个；这与底本 PDF 显示 43 个号不同（理由见 `工程文件/work/03_分块与编号对账.md`）。正文引用一律 `\eqref{}`/`\autoref{}`，不手写式号。
- 定理、命题、推论、引理、定义、例共用一个「节内计数器」（与原文一致）；练习单独计数。
- 多行公式用 `align`/`multline`/`aligned` 断行，不合并原文独立编号；超宽行优先拆行、其次缩排，不用 `\small` 硬压。

## 三、图表

- 14 幅图全部保留源码形态 `\input{figures/...}`（tikz/pgfplots），**无图注**（原文无 caption）。
- 三幅超宽图（`coherence-diagram-2/3/4`）与 `braiding-overcrossing` 等按需套 `\fitwidth{...}`（自动缩到版心宽，不改图内容与比例）。
- `\fitwidth` 只包裸 tikzpicture 或 `\begin{center}` 外的对象；`center` 环境内的图不能包（LR mode 报错）。

## 四、译注

- 原文作者批注（`\fixme`）以橙色〔…〕照译，不改写、不删；内容为字面省略号者不臆补文献。
- 译者补充一律用「译者按」并注明依据；无依据者标「（上下文推断，无外部依据）」。
- 原文笔误：**照译 + 在 `02_疑点清单.md` 登记**；唯一结构性修补是 ch12 一处多余右括号（补左括号），已在 04 卡登记。

## 五、术语

唯一真值是 `工程文件/work/glossary.tsv`（177 条）。易错约定：

- unitary → **酉**（不用「幺正」）；Riemann surface → **黎曼曲面**（不用「黎曼面」）；eigenvalue → **本征值**（character → 特征标）；irregular module → **不规则模**；skein → **拆接**（首次出现加英文）；premodular tensor category → **预模张量范畴**；mode → **模式**（与 module「模」区分）；primary → **初级**。
- 与 `04_shared/术语/glossary_master.tsv` 的对应关系见 `资料卡/04-术语文献勘误.md`。

## 六、源码约定

- 每块首行注明源行范围（`% chNN —— 底本 conformal-blocks.tex 第 a–b 行`）。
- 不改 `\label`/`\ref`/`\eqref`/`\cite`/`\input` 的键；不新增、不删除数学内容；不合并相邻公式。
- 源文件整段 `%` 注释掉的草稿不译、不带入。
