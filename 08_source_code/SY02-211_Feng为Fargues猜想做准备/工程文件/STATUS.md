# SY02-211 状态报告

## 一、底本与完成度

- 底本：`C:\Users\admin\Downloads\GL_待译_47\Z_基础补充\Feng_Preparations-for-Fargues-Conjecture.pdf`
- 底本 PDF 共 **88 页**，**有文字层**（pdfTeX 生成，非扫描件），可直接抽取文本。
- 底本实际题名为 **《Geometrization of the Local Langlands Program》**（McGill，2019 年 5 月 6--10 日，Tony Feng 记录），共 5 部分 11 章。任务所称的《Preparations for Fargues' Conjecture》是底本第 7 章第 2 节的小节标题，并非全书标题；已按底本全文翻译，并在译本说明与标题页注明这一差异。
- **全文 11 章已全部译完**，无剩余未译页码。
- 翻译块：`源码/chunks/ch01.tex` 至 `ch11.tex`，共 11 块；另有 `源码/front/preface.tex`（译本说明）。
- 成品 PDF：**58 页**（`成品/SY02-211_Feng为Fargues猜想做准备_中译注本.pdf`）。
- 底本页码锚 `\ysrc{...}` 共 70 个，覆盖全部有正文的底本页（9--88 中除仅含分部页/空白页的 22--24、37--38、53--54、73--74、80 外，逐页设置；底本空白页以「此页无正文」标出）。

## 二、块数与编号条目对比

底本编号条目（定理、命题、引理、推论、定义、例、注、警告、猜想、事实）按章统计，译文使用共享计数器按「节.序号」自动编号，逐节数量与底本一致：

| 章 | 底本条目数 | 译文条目数 | 页码 |
|---|---:|---:|---|
| 1 走向几何 Langlands | 12 | 12 | 9--14 |
| 2 $p$-进几何的闪电导引 | 42 | 42 | 15--21 |
| 3 Fargues--Fontaine 曲线 | 26 | 26 | 25--30 |
| 4 Fargues--Fontaine 曲线上向量丛的乐趣 | 20 | 20 | 31--35 |
| 5 Fargues--Fontaine 曲线上的 $\Bun_G$ | 8 | 8 | 39--43 |
| 6 局部类域论与 Fargues--Fontaine 曲线 | 15 | 15 | 45--51 |
| 7 局部 Langlands 与 Fargues 猜想 | 10 | 10 | 55--60 |
| 8 Drinfeld 对 $\GL(2)$ 整体 Langlands 对应的证明 | 15 | 15 | 61--68 |
| 9 猜想从何而来（上） | 6 | 6 | 69--71 |
| 10 猜想从何而来（下） | 1 | 1 | 75--79 |
| 11 诸猜想 | 12 | 12 | 81--88 |
| **合计** | **167** | **167** | |

## 三、术语

- `工程文件/glossary.tsv` 共 **99 条**（三列：术语、译名、首见页）。
- 与 SY02-26、SY02-41 一致的译名包括：Fargues--Fontaine 曲线、局部 Langlands 对应、几何化、几何 Satake 等价、Hecke 特征层、反常层、完满空间、菱形、adic 空间、Bun_G、shtuka（不译）等。
- 任务提示中的「归纳凝聚层」「幂零奇异支撑」在本讲义全文中**没有出现**，已在术语表中保留为对照条目（首见页记为「—」），未强塞入正文。

## 四、编译结果

- `xelatex` 连续三遍（`tools/build.sh`）。
- **error = 0**，**Missing character = 0**，未定义引用 = 0。
- 告警：Overfull hbox 1 处（第 8 章一长行公式，29pt；不影响阅读）。
- PDF 页数 58，字体正常嵌入，中文无缺字。

## 五、体例与处理说明

1. 仅翻译散文；数学公式、定理环境、编号、显示公式保持底本内容。底本无 `\label/\ref` 源文件，译文用 `\label`/`\eqref`/`\tag` 对少量编号公式（如 (2.1)--(2.9)）作了对应。
2. 译者注使用 `\tn{...}`，共 2 处（Ch.6 关于 Cartier 除子定义的脚注、Ch.10 关于 Laumon 会议幻灯片的脚注），克制使用。
3. 章节用 `\mysection{编号}{标题}`，未使用 `\chapter`；节用 `\mysubsection{节号}{标题}`。
4. 底本页 26 的手绘示意图以简化 TikZ 图重绘；第 88 页「Y_{[0,∞),S} 示意图」底本仅一行提示，译文中以文字说明保留，未复制原图。

## 六、疑点（供复核）

1. **书名不一致**：底本实际为《Geometrization of the Local Langlands Program》，工程代号来自第 7 章第 2 节；已在标题页与译本说明中说明。
2. PDF 文本层存在符号丢失/错位（如 $\overline{\mathbb{Q}}_\ell$ 的 bar、花体、上下标）；关键公式已逐页对照页面图像订正，个别处按数学内容与上下文重建。
3. 已修正的底本明显笔误：Ch.1 “Lie bundles” 按上下文译「线丛」；Ch.4 短正合列 $H^0(\mathcal{O}^n)$ 按前文改为 $H^0(\mathcal{O}^{n-1})$；Ch.8 引理 6.1 中 $\operatorname{Hom}(\mathcal{O}_X,\mathcal{L})$ 按上下文理解为 $\operatorname{Hom}(\mathcal{E},\mathcal{L})$。
4. Ch.11 Remark 1.5 中底本写作 $\pi_{\mathrm{HT}}^{-1}(\mathcal{O}(1/2n))=\Omega$，照录原文，疑为 $\mathcal{O}(1/n)$ 的笔误。
5. 所有 88 页中空白页（14、36、44、52、60、68、72、88 等）译文仅标「此页无正文」，页码锚保留；如不希望保留空页可在装配时删除对应行。

## 七、产物

- 工程目录：`08_source_code/SY02-211_Feng为Fargues猜想做准备/`
- 主文件：`源码/main.tex`
- 导言：`源码/preamble.tex`
- 译文块：`源码/chunks/ch01.tex`--`ch11.tex`
- 前置件：`源码/front/preface.tex`
- 术语表：`工程文件/glossary.tsv`
- 自检报告：`工程文件/work/reports/BUILD.md`
- 成品：`成品/SY02-211_Feng为Fargues猜想做准备_中译注本.pdf`
