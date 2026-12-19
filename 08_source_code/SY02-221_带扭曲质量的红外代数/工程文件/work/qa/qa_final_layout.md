# SY02-221 终校排版 QA

工程：`SY02-221_带扭曲质量的红外代数`（Khan–Moore, arXiv:2408.08372v1 中译本）  
日期：2026-12-19  
范围：只做排版 token 修复；未改自然语言译文、术语、数学符号/上下标/编号、`label`/`ref`/`cite`，未删公式、图、表或文字，未改 `_meta`、登记文件、README、STATUS、glossary、contracts、handoff。

## 1. 最终结果

在 `源码/` 下实际执行 `xelatex -interaction=nonstopmode -halt-on-error main.tex` 连续三遍，三遍均 exit 0；第三遍日志末行：`Output written on main.pdf (95 pages).`

| 门禁项 | Lead 交接基线 | 终版 | 说明 |
|---|---:|---:|---|
| error（`^! `） | 0 | **0** | 三遍均 exit 0 |
| Overfull `\hbox` | 2 | **0** | 2 条均实质修复 |
| Overfull `\vbox` | 0 | **0** | 全量日志无 |
| Underfull `\hbox` | 12 | **0** | 1 条图题局部 raggedright；11 条参考文献由环境级 raggedright 消除 |
| Underfull `\vbox` | 44 | **0** | 由 `\raggedbottom` 按自然页高排版消除，不是调阈值 |
| Missing character | 0 | **0** | 全量日志无 |
| undefined references / citations | 0 | **0** | 无 undefined reference/citation；字体形状替换警告另见 §4 |

最终 PDF（排版终版，尚未包含 Lead 后续 QA 文字补丁）：

- 页数：**95**（Letter，612×792 pt，PDF 1.7）
- 字节数：**2,456,648 bytes**
- SHA-256：`6CDD8EB84D3FFBA2212E8BF2291AD543B10DD0718261E949469581A19934D603`
- `源码/main.pdf` 与复制到 `成品/SY02-221_带扭曲质量的红外代数.pdf` 的字节数、SHA-256 完全一致。
- 基线 PDF 为 2,457,891 bytes、95 页；终版页数不变，字节数减少 1,243。

> 上述 SHA-256 是本次排版终版的快照。若 Lead 随后应用 QA 文字补丁并重编，PDF 字节与哈希会变化，届时应以重编后的成品重新登记。

## 2. 改动清单

手工修改的源文件只有以下 3 个，均为纯排版 token：

1. **`源码/main.tex`**（导言区，`\tolerance=5000` 之后新增两行）
   ```tex
   \raggedbottom
   \AtBeginEnvironment{thebibliography}{\raggedright}
   ```
   - 原有 `\setlength{\emergencystretch}{6em}`、`\tolerance=5000` 原样保留，未再加大。
   - **没有**设置或修改 `\hbadness`、`\vbadness`、`\tolerance`、`\emergencystretch`；没有用提高报告阈值的方式隐藏警告。
   - 未改 geometry/页边距/正文高度、行距、`\parskip`，未改任何正文、标题或引用。
2. **`源码/chunks/ch08.tex`**
   - 在含 `\label{eq:example_label}` 的整段 `align`（式 (6.27)，源文件约 155–162 行）外包一个局部组：
     ```tex
     {\footnotesize
     \begin{align}
     ...
     \end{align}
     }
     ```
   - 只缩小这一段长公式组的字号；全部数学 token、增广/上划线、上下标、`\notag`、`\label` 及原稿用于首行定位的细分隔符均保留，没有删除公式或改符号。局部 `\footnotesize` 让最宽行回到版心内。
3. **`源码/chunks/ch06.tex`**
   - 只在该图（`\label{zetatriangle}`，终版 PDF 图 18）的 `\caption{...}` 参数开头加入 `\raggedright`：
     ```tex
     \caption{\raggedright（稳定）... }
     ```
   - 图题文字、数学式、标点一字未改；只取消该图题最后一行的强制两端拉伸，允许自然参差的右边界。其他图题不受影响。

编译时由 xelatex 正常重写的产物：`源码/main.pdf`、`main.aux`、`main.log`、`main.out`、`main.toc`（未手工改这些内容）。新增本 QA 记录，并复制最终 PDF 至成品。**未手工改 `源码/refs.tex`**（参考文献排版通过 `main.tex` 的 `\AtBeginEnvironment` 钩子实现），也未改 `front/导读.tex` 或其他章节内容。

## 3. Warning 逐条前后对比

定位方法：把交接基线复制到临时目录，在每个 `\input{...}` 前后插入 `\typeout{[[INPUT:...]]}`/`\typeout{[[ENDINPUT:...]]}` 标记编译，按日志中的标记归属到文件。最终数字取自实际 `源码/main.log`（三遍后的最后一遍）。以下行号均为交接时源文件行号。

### 3.1 Overfull `\hbox`（2 → 0）

| # | 基线日志归属 | 现象 | 修法 | 终版 |
|---|---|---|---|---:|
| 1 | `chunks/ch08.tex`，`detected at line 161`（该 `align` 起于 155 行，止于 161 行） | `50.71829pt too wide`；式 (6.27) 的长 `align` 组最宽行右伸出约 50.7 pt | 整组局部 `{\footnotesize ...}`，见 §2 第 2 项 | 0 |
| 2 | `refs.tex`，`in paragraph at lines 320--324` | `19.52615pt too wide`；Lurie《Higher Algebra》条目的 harvard 长 URL 挤出版心 | `thebibliography` 环境级 `\raggedright`（`main.tex` 钩子），长 URL 单独换行，不拆 URL、不删字 | 0 |

### 3.2 Underfull `\hbox`（12 → 0）

| # | 归属与基线行号 | badness | 基线位置/原因 | 修法 | 终版 |
|---:|---|---:|---|---|---:|
| 1 | `chunks/ch06.tex` 127–127 | 1616 | 图 18（`zetatriangle`）图题，中文+行内数学在窄图题框中两端拉伸 | 该 `\caption` 局部 `\raggedright` | 0 |
| 2 | `refs.tex` 65–70 | 1509 | 参考文献条目两端对齐时行内空格拉伸 | 环境级 `\raggedright` | 0 |
| 3 | `refs.tex` 97–102 | 1009 | 同上 | 同上 | 0 |
| 4 | `refs.tex` 123–126 | 1694 | 同上 | 同上 | 0 |
| 5 | `refs.tex` 128–131 | 1292 | 同上 | 同上 | 0 |
| 6 | `refs.tex` 163–168 | 1199 | 同上 | 同上 | 0 |
| 7 | `refs.tex` 187–192 | 1127 | 同上（条目后半行） | 同上 | 0 |
| 8 | `refs.tex` 187–192 | 1077 | 同上（同条另一行） | 同上 | 0 |
| 9 | `refs.tex` 236–240 | 1052 | 同上 | 同上 | 0 |
| 10 | `refs.tex` 254–258 | 10000 | Hutchings 博客长 URL 条目，强制拉伸 | 同上（最终 PDF 第 94 页该 URL 自然单独成行） | 0 |
| 11 | `refs.tex` 279–282 | 1184 | 参考文献条目 | 同上 | 0 |
| 12 | `refs.tex` 352–355 | 1412 | 参考文献条目 | 同上 | 0 |

参考文献的 11 条是同一原因（窄栏、长技术词/URL 下两端对齐），由一次环境级 `\raggedright` 实质消除（各行不再被拉伸），没有用 `\hbadness` 掩盖，也未改任何参考文献字符。图 18 只对单一图题局部处理。

### 3.3 Underfull `\vbox`（44 → 0）

基线 44 条全部是 `has occurred while \output is active []`，即页面在 `\flushbottom` 下竖直 glue 不足、页底被拉伸时产生的页盒警告；不存在 Overfull `\vbox`。基线 badness 多为 10000，也有 1072–7869 等较小值。按插入标记归属到具体输入文件后，逐条 badness（按日志出现顺序）如下：

| 归属文件 | 条数 | 基线 badness 序列（日志顺序） | 终版 |
|---|---:|---|---:|
| `chunks/ch02.tex` | 3 | 7869, 10000, 10000 | 0 |
| `chunks/ch03.tex` | 2 | 1939, 2213 | 0 |
| `chunks/ch04.tex` | 7 | 2512, 5359, 4954, 10000, 10000, 10000, 10000 | 0 |
| `chunks/ch05.tex` | 5 | 10000, 5388, 10000, 1342, 1072 | 0 |
| `chunks/ch06.tex` | 8 | 10000, 10000, 1168, 6625, 10000, 7116, 2635, 1552 | 0 |
| `chunks/ch07.tex` | 3 | 3343, 10000, 10000 | 0 |
| `chunks/ch08.tex` | 4 | 10000, 10000, 1314, 10000 | 0 |
| `chunks/ch09.tex` | 5 | 10000, 10000, 10000, 10000, 2582 | 0 |
| `chunks/ch10.tex` | 1 | 10000 | 0 |
| `chunks/ch11.tex` | 4 | 10000, 4765, 4217, 10000 | 0 |
| `refs.tex` | 2 | 10000, 10000 | 0 |
| **合计** | **44** | 每条前的 `Underfull \vbox` 终版均为 0 | **0** |

修法：`main.tex` 导言区加入 `\raggedbottom`。作用说明：amsart 默认 `\flushbottom` 要求每页正文填到同一底线，遇到不可分的行间公式、浮动体、图表或段落收尾时会拉伸页面竖直 glue，glue 不足即报 Underfull `\vbox`。`\raggedbottom` 是 LaTeX 标准的页面底部排版选项，给页面底部加入自然填充，使每页按内容自然高度收尾、不强行拉齐底线；这是真实的页面排版方式变更，不是提高 `\vbadness` 隐藏报告。全篇未设置 `\vbadness`，也没有使用 `\enlargethispage`、强制分页、删段或改 `\parskip`。代价是部分页底保留自然留白（目检代表页见 §5），这是该选项的预期效果。

### 3.4 其余门禁项

- `Overfull \vbox`：基线 0，终版 0。
- Missing character：基线 0，终版 0（全量日志无 `Missing character`）。
- LaTeX undefined references/citations：基线 0，终版 0（`main.log` 无 undefined reference/citation，重跑三遍后交叉引用稳定）。
- `^! ` error：基线 0，终版 0。

## 4. 仍存在的非门禁警告（如实记录）

以下均为交接基线日志已有、本次排版修复未新增且不属于本次六项盒/缺字/引用门禁的内容；因不允许改内容、标签或工程配置，未擅自处理：

- LaTeX Font Warning：5 个字体形状请求（`TU/ppl/m/n`、`TU/ppl/m/it`、`TU/ppl/b/n`、`TU/ppl/m/sc`、`TU/FandolSong-Regular(0)/m/sc`）显示 `undefined`，由已有字体配置作形状替换，并有一条 `Some font shapes were not available, defaults substituted.`。这是**字体形状替换**，不是缺字（Missing character 为 0），也不是文献/交叉引用 undefined。若按字面 grep `undefined` 会命中这些字体警告，故在此明确区分。
- `LaTeX Warning: Label \`eq:CurlyLIntersect' multiply defined.`（及 `There were multiply-defined labels.`）：源文已有重复 label，属标签/内容层，按“不改 label”的约束未动；它不计入 error、盒子或 undefined 引用，但如实保留记录。
- `Class amsart Warning: Abstract should precede \maketitle...`：原有摘要/导读包裹结构所致，未改。
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode)` 共 15 行（章节书签标题中的数学 token 被去掉），以及 `Package amsmath Warning: Cannot use \`split' here; trying to recover with \`aligned'` 1 条：均为基线已有的非门禁提示，未新增、未改内容。

终版 `main.log` 中没有 Overfull/Underfull 行，也没有重跑文件提示或新的错误。

## 5. 目检记录

用 `mutool draw -r 110 -o ... 源码/main.pdf <页>` 从**实际终版**重新渲染并查看了以下代表页（PDF 物理页序号，从 1 起；不是印刷页码）：

| PDF 页 | 内容/目的 | 目检结果 |
|---:|---|---|
| 1 | 首页：标题、作者地址、摘要、译者导读开头、页脚 | 中文/英文/数学均在版心内，标题摘要完整无缺字；页底作者邮箱脚注正常。 |
| 49 | 图 18（`zetatriangle`，彩线图）+ 已改为局部 `\raggedright` 的图题 | 图像与图题均在左右版心内；图题末行自然收尾、无溢出；正文随后的行与公式正常。 |
| 56 | 矩阵/分段式页：式 (5.100) 的 `pmatrix` 与式 (5.101) 的 `cases` | 大圆括号、矩阵上下标与编号均在版心内，无重叠、无越界；页底有自然留白（`\raggedbottom` 的预期效果）。 |
| 62 | 含图表的页：章末三线表、章节标题、脚注 | 表格边框与所有单元格/数学均在版心内，脚注与正文不重叠。 |
| 66 | 长期重点：式 (6.27) 的长 `align`（`eq:example_label`）及周围公式 | 修改前原图右边明显越过版心右界；终版局部 `\footnotesize` 后整组五行均在左右边界内，左侧编号 (6.27) 保留，公式符号、`\notag` 行与上下文完整，无重叠或裁切。 |
| 94 | 参考文献中段（含原 badness 10000 的 Hutchings 博客长 URL 条目） | 采用 raggedright 后各条左对齐悬挂，长 URL 在自己的行内完整显示、不出界；文字未缺。 |
| 95 | 末页（含原 Overfull 的 Lurie 长 URL 条目） | 最后一条 Zumino 参考文献完整；Lurie 条目的 URL 在悬挂缩进内换行，未越过右边界，页脚/页末正常。 |

未声称逐页目检全部 95 页：目检覆盖上述 7 个代表页（首页、图题页、矩阵页、图表页、长公式页、参考文献页、末页）；其余页面的排版通过全量日志 0 盒警告核查。基线问题页 66 的原版与终版渲染已对照。

## 6. 交付与复核命令

- 源 PDF：`源码/main.pdf`
- 成品：`成品/SY02-221_带扭曲质量的红外代数.pdf`
- 终版统计：95 页，2,456,648 bytes，SHA-256 `6CDD8EB84D3FFBA2212E8BF2291AD543B10DD0718261E949469581A19934D603`
- 复现：在 `源码/` 下连续三遍 `xelatex -interaction=nonstopmode -halt-on-error main.tex`，均 exit 0；最后一遍 `main.log` 中 Overfull/Underfull/Missing/undefined reference 计数全为 0。
- 手工改动汇总：`源码/main.tex`、`源码/chunks/ch08.tex`、`源码/chunks/ch06.tex`；另有 xelatex 重写的构建产物和本 QA 记录。未运行任何 git 写操作。
