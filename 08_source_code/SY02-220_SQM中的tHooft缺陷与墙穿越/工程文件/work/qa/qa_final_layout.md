# SY02-220 终校排版报告（qa_final_layout.md）

- 日期：2026-12-19（Asia/Shanghai）
- 范围：只做排版层修复。未改动自然语言译文内容、数学符号/上下标/编号/标签、术语；未删除任何公式、编号、文字、label、图或参考文献。未执行任何 `git add/commit/push`；未触碰 `_meta`、`RELEASE_REGISTER`、`.gitignore`。
- 结论：**排版门通过**。xelatex 三遍退出码均为 0；最终 `main.log` 中 error 0、Overfull \hbox 0、Overfull \vbox 0、Underfull 0、Missing character 0、undefined reference/citation 0。初稿残留的 13 条（12 条 hbox + 1 条 vbox）全部清除，无未解决的数学行。

## 1. 最终成品

| 项目 | 初稿（修前） | 终稿（修后） |
|---|---:|---:|
| 页数 | 99 | **99** |
| 字节 | 974,574 | **983,825** |
| sha256 | `acb17d947236bbdd492a613b1be72a411777df11c7acffc16c96da77731c1f70` | `49a39be4b60a9e2e286e25c72a0530fd6edf89211d9a084789cbb25a82efc46f` |

- 源：`源码/main.pdf`；交付：`成品/SY02-220_SQM中的tHooft缺陷与墙穿越.pdf`。两者逐字节相同（已复核大小与 sha256）。
- 复现：在 `源码/` 下 `xelatex -interaction=nonstopmode -halt-on-error main.tex` 连跑三遍（最终轮三遍均 exit 0，约 4.3 s/遍）。

## 2. 最终日志计数（第三遍 `源码/main.log`）

| 解析项 | 初稿 | 终稿 |
|---|---:|---:|
| `^!`（error） | 0 | **0** |
| `^Overfull` / 其中 hbox / 其中 vbox | 13 / 12 / 1 | **0 / 0 / 0** |
| `^Underfull` | 0 | **0** |
| `Missing character` | 0 | **0** |
| `undefined references` / 未定义引用或引文 | 0 / 0 | **0 / 0** |

说明：`\hbadness=10000`、`\vbadness=10000` 是初稿原有设置，本次未改；`^Underfull` 日志行数修前修后均为 0。

日志仍有两条初稿已存在的**非排版门禁**提示，均不是 Overfull/Underfull/缺失字符/未定义引用：

1. `Package inputenc Warning: inputenc package ignored with utf8 based engines.`（preamble 原有的 `\usepackage[utf8]{inputenc}` 在 XeLaTeX 下被忽略）。
2. `LaTeX Font Warning: Command \large invalid in math mode on input line 427.` 来自 `源码/chunks/ch03.tex` L427 原式中的 `{\large \lesssim}`。它不影响编译，也无数值/内容改动；属于源数学写法，未擅动。

## 3. 初稿 13 条警告的精确归属与修法

| 文件:行（初稿行号） | 类型与超出量 | 对象 | 修法（仅排版） |
|---|---|---|---|
| `chunks/ch02.tex:97` | Overfull \hbox 3.91833pt | TikZ `hexs` 节点内 `$\Sigma_{N-1}$` 超出固定 `text width=1.7em` | `hexs` 节点 `text width` 1.7em→2.2em |
| `chunks/ch02.tex:98` | Overfull \hbox 8.53047pt | TikZ `hex` 节点内 `$\Gamma_{N-1,N}$` 超出 `text width=2em` | `hex` 节点 `text width` 2em→2.9em |
| `chunks/ch02.tex:153` | Overfull \hbox 2.96378pt | TikZ `hex` 节点内 `$\Gamma_{I,I+1}$` | 同上 |
| `chunks/ch02.tex:172` | Overfull \hbox 2.96378pt | 同上（第二幅 `hex` 节点） | 同上 |
| `chunks/ch02.tex:185–209` | Overfull \hbox 3.129pt | `IntroBranes.pdf` 自然宽 469.46935pt > `\linewidth` 466.34035pt（实测 `\sbox`） | `scale=1`→`width=0.99\linewidth,keepaspectratio`（trim/clip 保留） |
| `chunks/ch03.tex:21` | Overfull \hbox 3.62914pt | 拉氏量 `align/split`（式 (29)） | 整块外包 `{\small … }` |
| `chunks/ch07.tex:256` | Overfull \hbox 13.52594pt | 经典真空 `\CM_H` 的 `align/split`（式 (257)，含 `\label{Cvaccua}`） | 整块外包 `{\small … }` |
| `chunks/ch09.tex:57–113` | **Overfull \vbox 116.92561pt**（while \output is active） | 九列表格（约 50 行）在 11pt 下高于版心：初稿第 76 页表格下部越过页脚，末几行与页码 76 重叠 | 该 `center` 内加 `\footnotesize`（只作用于该表）；表格全部行回到版心内、页码在表下方 |
| `chunks/ch09.tex:137` | Overfull \hbox 3.57927pt | 分量拉氏量长 `align/split`（式 (342)） | 整块外包 `{\small … }` |
| `chunks/ch09.tex:212` | Overfull \hbox 19.08975pt | `U` 与 `H_I` 长 `align/split`（式 (353)） | 整块外包 `{\small … }` |
| `chunks/ch09.tex:332` | Overfull \hbox 26.31224pt | 有效超荷 `Q_{{\rm eff},A}` 长单行（式 (371)） | 该 `\be…\ee` 外包 `{\small … }` |
| `chunks/ch10.tex:34` | Overfull \hbox 43.89818pt | `\CQ_1` 的 8×8 `array`（式 (382)） | 该 `\be…\ee` 外包 `{\small\setlength{\arraycolsep}{3pt} … }` |
| `chunks/ch10.tex:55` | Overfull \hbox 22.83128pt | `\hat\CQ_1` 的 8×8 `array`（式 (385)） | 同上 |

合计：ch02 5 条 hbox；ch03 1；ch07 1；ch09 3 条 hbox + 1 条 vbox；ch10 2 条 hbox。

## 4. 各轮修改与验证

### 第 0 轮（基线）

- 记下初稿 `main.pdf`：99 页、974,574 字节、sha256 `acb17d94…c1f70`；备份 `main.tex` 与 11 个 chunk 到系统 temp 以便逐行比对。
- 日志复算：13 条 Overfull（12 hbox + 1 vbox），其余门禁计数为 0；用 mutool 110 dpi 渲染受影响页，确认第 76 页长表下部越界、第 82 页式 (371) 越出右边距等处。

### 第 1 轮

- `main.tex` L45/L47 与 `chunks/ch02.tex` L86/L88：`hex`/`hexs` 的 `text width` 先试 2em→3.4em、1.7em→2.6em。
- `chunks/ch02.tex` L185：图宽选项；`ch03/ch07/ch09` 的公式块 `\small`；`ch09` 表格 `\footnotesize`；`ch10` 两矩阵 `\small` + `\arraycolsep=3pt`。
- 三遍 exit 0；日志 12 条 hbox 与 1 条 vbox 全清零，仍 99 页。
- **但逐页看图发现第 1 轮不可直接交付**：第 10 页第一幅箭图中加宽后的六边形/五边形相邻边相碰（节点中心距仍是 2.2cm）。因此不把第 1 轮当终稿，继续第 2 轮。

### 第 2 轮（定稿样式）

- `hex` 改为刚好覆盖实测超出量的 **2.9em**，`hexs` 改为 **2.2em**（`main.tex` 与 `ch02.tex` 的定义保持一致）。
- `chunks/ch02.tex` L92：第一幅箭图的 `node distance = 2.2cm`→`2.6cm`，只加大这一幅的间距；其余三幅仍为各自的 `1.3cm`/`2.4cm`。
- 三遍 exit 0；门禁计数全部为 0；99 页。用 mutool 渲染复查：第 10 页各节点字形均在六/五边形内，图形间留有清楚间隙，整幅仍在版心内；其余各修点均正常。

### 第 3 轮（最终源码定稿复跑）

- 恢复 `apply_patch` 顺带吃掉的文末空行（ch02/ch03/ch07/ch09 的文件尾空白，不涉任何正文/数学），使源码 diff 只剩上表列出的排版改动；随后对最终源码重新跑三遍 xelatex，三遍均 exit 0。
- 最终计数与第 2 轮一致：0/0/0/0/0/0。
- 最终 PDF 与第 2 轮渲染的页面 PNG（第 10、11、17、62、76、77、78、79、82、84 页）逐文件 sha256 相同，证明文末空行恢复不改变版面。

## 5. 成品目检记录

以 `mutool draw -r 110 -F png` 渲染最终 `main.pdf` 并查看（这是带完整中文字形的渲染；pdftoppm 在本机缺 Adobe-GB1 语言包，不用于目检）。

- **第 10 页**：四幅箭图。第一幅 `Γ_{0,1}`、`Σ_1`、`Γ_{1,2}`、`Σ_2`、`Σ_{N-1}`、`Γ_{N-1,N}` 全部完整落在各自六/五边形内，相邻图形不再相碰；第二幅 `Σ_I` 五边形正常；第 3/4 幅 `Γ_{I,I+1}` 六边形与 `=`、圆圈链间有正常间距，底部页码不挤。
- **第 11 页**：图 1 的 `IntroBranes.pdf` 位图边缘在版心内；图下可接正文。图 1 的 (a)–(d) 标签与图注完整。
- **第 17 页**：式 (29) 拉氏量（`\small`）完整在版心内，编号 (29) 在右侧，公式后正文/上标/脚注(27)(28) 照常。
- **第 62 页**：式 (257) 的 `\CM_H` 第二行、右花括号与 `/U(1)` 均在右边界内；编号 (257) 仍在公式下方右侧；`\label{Cvaccua}` 与后文 `\eqref{Cvaccua}` 正常。
- **第 75–76 页**：第 75 页为附录 B 开头、两幅箭图与式 (340)(341)；第 76 页整张九列表格从表头到最后一行 `\tilde\eta_2` 全部在版心内，页码 76 在表下方，无越界/压字/裁切。`\footnotesize` 后仍清晰可读。
- **第 77 页**：式 (342) 的三大块（`L_{vec}+L_{FI}`、`e^2L_{hyp}`、`e^2L_{bf}`）行行在版心内，编号 (342) 在右；式 (343)–(345) 与正文继续排在同一页，无重叠。
- **第 78–79 页**：第 78 页为式 (346)–(352)；第 79 页式 (353) 的 `U` 与 `H_I` 各行在版心内，编号 (353) 在右下，后接式 (354)–(356)。
- **第 80–83 页**：式 (357)–(379) 正常；第 82 页式 (371) 的长单行在版心内、编号 (371) 在右下；第 83 页 B.2 小节开头完整。
- **第 84 页**：式 (382) 与式 (385) 两个 8×8 矩阵同时容纳在本页，左右括号均在版心内，编号 (382)/(385) 在各自右侧，列距 3pt 后各行清晰；式 (381)(383)(384)(386) 与 B.2.1 标题正常。
- **第 85 页**：式 (387)–(392)、B.2.2 标题正常。
- 版式自动有少量重排：图 1 由初稿的单独浮动页（原第 11 页仅图）改为第 11 页顶部排图、图下接正文；2.2 节起若干目录页码前移（目录已自动重算，例如 2.2 节 12→11、3.2.1 节 30→29、3.4 节 34→33、4.1.1 节 41→40、4.3.4 节 51→50、5.1.1 节 55→54、5.1.2 节 56→55、B.2.1 节 85→84、B.2.2 节 86→85）；第 84 页现同时容纳两个矩阵。**总页数仍为 99。** 若资料卡/投稿信息引用旧稿页码，请登记时按终稿 PDF 复核。

## 6. 改动文件清单

源码（6 个，均为排版 token；git diff 共 21 行插入 / 20 行删除）：

1. `源码/main.tex` — 仅 preamble 中 TikZ `hex`/`hexs` 样式 `text width`（2em→2.9em、1.7em→2.2em）。全局 `\emergencystretch`/`\tolerance`/geometry/`\hbadness`/`\vbadness` 均未改。
2. `源码/chunks/ch02.tex` — 同两项节点样式；第一幅箭图 `node distance` 2.2cm→2.6cm；`IntroBranes.pdf` 的宽选项。
3. `源码/chunks/ch03.tex` — 仅首块拉氏量 `align/split` 外包 `{\small … }`（L14、L21）。
4. `源码/chunks/ch07.tex` — 仅 `\CM_H` 的 `align/split` 外包 `{\small … }`（L251、L256）。
5. `源码/chunks/ch09.tex` — 仅该长表加 `\footnotesize`（L58）；式 (342)/(353)/(371) 三处 `\small` 包裹（L116/L138、L202/L213、L331/L333）。
6. `源码/chunks/ch10.tex` — 仅两个 8×8 矩阵 `\be…\ee` 外包 `{\small\setlength{\arraycolsep}{3pt} … }`（L23/L34、L44/L55）。

未改：`源码/chunks/ch01、ch04、ch05、ch06、ch08、ch11`、`refs.tex`、`front/`、`figures/`、任何资料卡、README、STATUS、HANDOFF、投稿信息、`_meta`、`RELEASE_REGISTER`、`.gitignore`。

编译生成物（xelatex 自动写）：`源码/main.pdf`（最终成品）、`源码/main.aux`、`源码/main.log`、`源码/main.toc`、`源码/main.fls` 等辅助文件；`成品/SY02-220_SQM中的tHooft缺陷与墙穿越.pdf` 已由最终 `main.pdf` 覆盖复制并由 sha256 验证一致；新增本报告 `工程文件/work/qa/qa_final_layout.md`。

## 7. 保真与 diff 自检

- 源码 diff 只包含：节点样式宽度数值、一个 `node distance` 数值、一个 `\includegraphics` 的宽度选项、若干 `\small`/`\footnotesize`/`\arraycolsep` 包裹。没有任何汉字、数学符号、上下标、公式内容、编号、`\label`/`\ref`/`\eqref`/`\cite` 被增删或改写。
- 所有新加的字体/列距设置均用 `{ … }` 局部成组，不泄漏到后文；带 `\label{Cvaccua}` 的公式编号与引用不受影响；align/equation 计数器未重置，所以公式编号全保留。
- 未改自然语言译文；未做任何术语裁定或译文润色。

## 8. 仍存项

- **排版门禁：无剩余**（Overfull hbox 0、Overfull vbox 0、Underfull 0、Missing character 0、error 0、undefined 0）；无“无法在不改数学前提下消除”的条目。
- 非门禁、初稿已有的两条提示（`inputenc` 被忽略；ch03 L427 原式中的 `\large` in math mode）仍在日志中，未影响输出，不计入本任务六项门禁。
- 本报告只覆盖排版。前八块 QA 的 A3「最小/极小」等术语建议、资料卡页码复核、README/STATUS/投稿信息/登记文件同步由 Lead/相应 QA 处理；本次未修改这些文件。
