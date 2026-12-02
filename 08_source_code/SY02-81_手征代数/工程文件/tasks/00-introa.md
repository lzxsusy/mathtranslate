# 翻译任务书 · 00-introa

## 你的块
- 工程：《手征代数》（Beilinson–Drinfeld, AMS Colloquium Publications 51, 2004）中译注本
- 块 id：`00-introa`
- 原书印刷页：**p.1 – p.8**（共 **8** 页）
- 对应 PDF 页：3 – 10（PDF 页 = 印刷页 + 2）
- 源文本（英文，UTF-8）：`C:\Users\admin\Downloads\bd_src\chunks\00-introa.txt`
- 输出文件（你写这个）：`C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters\00-introa.tex`
- 块报告（你写这个）：`C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\工程文件\block-reports\00-introa-report.md`

## 必须先读
1. 体例与硬规则：`C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\工程文件\STYLE_GUIDE.md`（完整读一遍，照做）
2. 术语表：`C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\工程文件\术语表.tsv`（只读，不许改）
3. 你的源文本（上面那个 .txt）

## 块首格式（严格照写，一个字都别改）
```latex
\frontchapter{导言}{intro}
```

## 硬指标（自检必须等于）
- `\srcnum` 个数：**0**（源文件里 `^\d+\.\d+\.\d+\.` 开头的编号段落数；一个不多一个不少）
- 页标记 `% [p.N]` 个数：**8**（每个源页一个，N 取 printed 页码；页眉页码不要译）
- 中文字数：建议不少于 13863 字（原文 25206 字符）

## 做法
- 逐页逐段翻译；**不省略、不合并、不概括**。原文每个编号段落都要有对应 `\srcnum{...}`；
  编号之间没有编号的段落（Definition./Theorem./Proof./Remark./Exercise./Example. 与续段）也要全译。
- 源文本每一页以 `% ===== PDF page N (printed N-2) =====` 开头；译文在该页内容开头写
  `% [p.<printed>]`。
- 页眉（running head，如 `2.5. LIE*-ALGEBRAS AND ALGEBROIDS`）和页码是排版残留，**不要译、不要抄**。
  节标题只在块首 `\section` 出现一次；节内小节标题（如 `2.5.6.` 后的斜体标题）作为编号段落的一部分译出。
- 公式：文字层上下标会掉行、分式会散开，必须按数学含义用 LaTeX 重建。
  拿不准时用 `read_image` 打开 `C:\Users\admin\Downloads\bd_src\pages\pNNN.png`（NNN = PDF 页码，150 dpi 灰度）；
  只读存疑页，不要整块全读。
- 带原书编号的公式用 `\begin{equation*}\tag{2.1.8.1} ... \end{equation*}`；无编号用 `\[...\]`。
- 交换图用 `tikzcd`；实在画不出的复杂图用 `% DIAGRAM-MISSING: ...` 标记并简述，**不许默默丢掉**。
- 术语严格按表；首次出现写“中文（English）”，同块后文只用中文。新术语写进块报告，不要改术语表。
- 不写 `\label` / `\ref` / `\newcommand` / `\def` / `\usepackage`。
- 不输出 Markdown 代码围栏；用 write 工具直接写 .tex 文件。

## 交付
1. 写 `C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters\00-introa.tex`（纯 LaTeX 片段，无导言区、无 `\begin{document}`）。
2. 写块报告 `C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\工程文件\block-reports\00-introa-report.md`，含：
   - 页范围与页标记数
   - `\srcnum` 实际个数
   - 新术语（english → 中译 → 依据）
   - 存疑公式/图表清单（页码 + 说明）
   - 跳过内容（必须写“无”；若有，逐条说明）
   - 自检结论（环境配对、`$` 成对、英文残留）
3. 最后只回一句话：`00-introa 完成，中文字数 X，srcnum=Y，页标记=Z`。
