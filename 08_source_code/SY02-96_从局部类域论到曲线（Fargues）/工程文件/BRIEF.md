# SY02-96 施工单与完稿对账

## 一、任务

把 Laurent Fargues 的会议报告 *From local class field to the curve and vice versa*（HAL `hal-01216763v2`，16 页含 HAL 封面，正文 15 页）译成中文译注本，工程号 **SY02-96**。底本无 LaTeX 电子源，必须由 PDF 逐页重建 LaTeX 后翻译。

## 二、底本

- 文件：`source/main.pdf`（523,473 字节，16 页；第 1 页为 HAL 封面，正文 PDF 第 2–16 页 = 文章 p1–p15）。
- 来源：https://hal.science/hal-01216763v2 ；会议：AMS 2015 Summer Research Institute on Algebraic Geometry（Salt Lake City，2015 年 7 月）；正文日期 February 3, 2017。
- 权限层：**L4**，只存本机 `source/`，不入库、不进 `site/`。

## 三、步骤（对照 04_playbook/30 七步流程）

1. **交接**：读 `04_playbook/30_几何Langlands讲座每日翻译计划_2026-11.md`、`17_*.md`（五层资产）、`02_*.md`（引进标准），参照 SY02-95（Raskin）与 SY02-87（Nadler–Yun）的目录与文件清单。
2. **底本**：复制 PDF 入 `source/main.pdf`；PyMuPDF 抽全文（`工程文件/work/fulltext.txt`，40,727 字符）+ 150 dpi 渲染 16 张页图（`工程文件/work/png/`）。
3. **通读**：写 `工程文件/work/通读笔记.md`（主旨/论证/体裁/阅读顺序，含结构表与 28 条文献）。
4. **术语**：`glossary.tsv`（114 条）、`definitions.tsv`（17 条）先落，chunks 后写（gate 要求笔记 mtime 早于 chunks）。
5. **分块译**：`translate_kit.py prep` 默认切 8 块（p001–p016），写 8 张契约卡 `contracts/ch01–ch08.md`（状态：已审），再逐块重建 + 翻译为 `源码/chunks/ch01–ch08.tex`。
6. **质检**：`translate_kit.py gate` / `check`；`tools_finalize.py` 三遍 xelatex；逐页渲染核对版面（标题、目录、公式、脚注、定理编号）。
7. **回填**：`疑点清单.tsv`（20 条，全部已解）、资料卡五件套、`03_translations_meta/SY02-96/投稿信息.md`、本文件、`HANDOFF.md`、`版权与署名.md`。

## 四、完稿对账

| 项 | 数值 |
| --- | --- |
| 成品 | `成品/SY02-96_从局部类域论到曲线.pdf`，21 页，485,984 字节 |
| sha256（前 16 位） | `4cfea23ace94e521` |
| xelatex | 三遍，0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用 |
| 块数 | 8（ch01–ch08） |
| 汉字数（各块） | 940 / 345 / 507 / 1,166 / 941 / 687 / 460 / 1,615，合计 6,661 |
| 译注 | 10 处（ch01 1、ch02 1、ch03 1、ch04 2、ch05 1、ch06 1、ch07 1、ch08 2） |
| 术语 / 定义 / 疑点 | 114 / 17 / 20（未解 0） |
| gate | 通过（通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔） |
| check | 通过（黑名单 0、译注来源 0 缺失、引用闭合、无残留标记；译注密度 1.3 条/千字） |
| 编号一致性 | 定理 2.1、定理 4.1–4.4、命题 4.5、命题 5.1、定理 6.1–6.2、猜想 7.1–7.3/7.5/7.7、问题 7.4、定理 7.6、式 (1)，与原文逐一对应 |

## 五、已知坑（施工记录）

1. **无 LaTeX 源**：全部靠 `pdftotext` 式抽取 + 页图重建；公式、上下标、花体、矩阵、箭头图（p3 的展开映射、p9 的两列表、p13 的德式/澳式结构映射）须对照页图逐字重建。
2. **amsart 细节**：
   - `\thanks` 必须单独成句，不能塞进 `\author{...}`（否则 "Class amsart Error: \thanks should be given separately" 并引发 capacity exceeded）。
   - `\section*` 在 amsart 中**也会**写目录项，故不能再 `\addcontentsline`（否则目录出现两条「引言」）。
   - 节标题用 `\scshape`（小型大写），因此西文标题词会渲染成大写形态；`\uppercasenonmath` 已在 `\AtBeginDocument` 中置空，避免标题被强转大写。
3. **字形**：`\acute{e}`（如 `\mathrm{\acute{e}t}`）在 8pt 字号下会报 `Missing character: There is no ^^S`，改用 `\text{\'et}`；Fandol 无 `sc` 字形，会有 `TU/FandolSong-Regular(0)/m/sc undefined` 的 Font Warning（不影响输出，未计入质检指标）。
4. **脚注落点**：`\zhnote` 若写在一段末尾的 `\end{itemize}` 或显示公式之后，脚注标记会独占一行（垂直模式），须挂到正文句子中间。
5. **版式**：`\raggedbottom` + `\emergencystretch 6em` 消除 Overfull；过宽的显示公式改 `gathered` 折行。
6. **术语**：`perfectoid`→完全胚、`isocrystal`→等晶体 与术语库/同门工程存在多写法，见资料卡 04 §C；若要统一需全局替换。
