# SY02-225 终稿版式、字体与编译验收记录（Lead，2026-12-23）

## 1. 起点与发现

- 49 块译文齐后首次完整编译（旧 `main.tex`，ctex fandol）：xelatex exit 1；摘要小字号下 `\scriptfont 8`/`\textfont 8` undefined（后定位随包加载变为 6/7）；xelatex 仍产出 190 页但有 116 条 Overfull hbox、1 条 Overfull vbox、1 条 Missing character、首轮 1533 条未定义引用。
- **字体关键缺陷**：即使去掉 esint/mathrsfs 让编译通过，日志虽报已建立 FandolSong/FandolKai 字族，`pdffonts` 中却无任何 CJK 字体，`pdftotext` 与 `pdftoppm` 渲染均显示汉字全部缺失（只余公式与拉丁字符）。仓库此前个别已交付 PDF 在本机同样无 CJK 字形。Lead 没有沿用该坏输出，而是修复字体链，使最终 PDF 真正可读、可检索；这一项超出单纯排版。

## 2. Lead 对 main.tex 的版式/字体改动（不改公式与作者宏）

1. 文档类保持 `amsart`，A4；在 ctex 之前加载 `\usepackage[no-math]{fontspec}`，使 fontspec 不再把 legacymaths 塞入数学字族；ctex 用 `fontset=windows,scheme=chinese`（系统 SimSun/SimHei/KaiTi）。移除作者源加载但全文未用到的 `esint`、`mathrsfs`，未加载 `euscript[mathscr]`（全文 `\mathscr` 使用 0 次；只使用标准 `\int,\oint`）。数学字体为标准 Computer Modern/AMS；希腊字母、花体 `\mathcal`、作者宏均照源。
2. `\numberwithin{equation}{section}`、`figure`、`table` 保持既有；`\allowdisplaybreaks[3]`、`\raggedbottom`、`\linespread{1.2}` 保持；`\addtolength{\textheight}{12pt}`：windows 字体度量下满页与脚注同页时 p.59/104/111 等只纵向超出 1.3–2.9pt，加宽版心 12pt 后满页有正常伸缩余量；不改 `\textwidth`、字号、任何阈值命令。
3. 文件编码：`源码/chunks/*.tex` 及 front/refs 保持 UTF-8 无 BOM、LF（原有；Lead 编辑处统一回 LF）。最终 `main.tex` 头部注释记录了字体原因。

## 3. Overfull / Underfull / Missing character 清零明细

- 脚本 `work/qa/apply_layout_sizes.py`（读取 `layout_warnings_p0.json`；初版 main.log 由 `parse_layout.py` 摘要）对 102 处超宽展示式按超出量在环境外就地加**局部字号组** `{<size> ... }`：按初始量 ≤25pt→`\small`、≤58pt→`\footnotesize`、≤93pt→`\scriptsize`、>93pt→`\tiny`；第一轮后剩余 13 条 hbox，逐一调档（scriptsize→tiny 等）后剩 7 条微小残余。
- 对仍微超的 7 处 tiny 展示式仅在组内赋值数学间距 `\thinmuskip/\medmuskip/\thickmuskip`（不给公式增删任何符号）：ch04 L74-81、L95-99，ch20 L53-57，ch27 L125-134，ch38 L97-110，ch45 L94-117，ch47 L118-130；其中前六处最终用 0–2mu 的间距组合，ch47 最后一处用全 0mu。它们都是 tiny 字号的超宽长公式。
- 最终局部字号包装统计（grep 终稿 chunks）：共 **104 处**包装 = 展示式 **102** + 等变表 **2**；分布 `\small` 44（含表 2 的一处）、`\footnotesize` 37（含表 1 的一处）、`\scriptsize` 13、`\tiny` 10。数学间距赋值 **7 行**（7 个展示式组内）。
- **两张表**（`ch31.tex`，原文 $\mu=1/2$ 与 $\mu=0$ 的等变 K 理论配分函数）：初始分别超 48.1pt 与 1.44pt。只在 `tabular` 外局部 `\footnotesize`（表1，L151–199）与 `\small`（表2，L209–238），题注仍正常字号；单元格、行、数值与 `\caption/\label` 未改。终稿 p.123/124 渲染目检两表完整入版、无裁切。
- **Missing character**：唯一一处为 `ch31:L144` 作者源数学模式 `|n_I|,|n’_I|\ge5` 的 U+2019 右弯引号，cmr10 无此字形。按同义排成 ASCII 撇号 `|n_I|,|n'_I|\ge5`；`mech_check.py` 在 `norm_math` 作书面规范化并注释。无其他缺字。
- **Overfull vbox**：6pt/12pt 两轮加宽版心后降到零（在 windows 字族下还自动消失 ch48 的一处）；最终日志 0 Overfull vbox。

## 4. 最终编译记录（自干净 aux）

工作目录 `源码/`，清掉 main.aux/out/toc/log/pdf 后连续执行四轮 `xelatex -interaction=nonstopmode -file-line-error main.tex`：

| 轮次 | exit | PDF 页数 | 字节 | O-hbox | O-vbox | U-hbox | U-vbox | Missing | undefined ref/cite | rerun 提示 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 冷首轮（`latex_cold_pass1.log`） | 0 | 182 | 1,458,989 | 0 | 4 | 0 | 0 | 0 | 1533 | 3 |
| 稳定第1轮=总第2轮（`latex_final_pass1.log`） | 0 | 186 | 1,557,464 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 稳定第2轮=总第3轮（`latex_final_pass2.log`） | 0 | 186 | 1,557,478 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 稳定第3轮=总第4轮（`latex_delivered.log`） | 0 | 186 | 1,557,479 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

- 冷首轮 182 页/4 条 O-vbox/1533 条未定义引用是 aux 未建立时的暂态，随第二轮目录与交叉引用就绪而消失；如实保留 `latex_cold_pass1.log`、`latex_cold_pass2..4.log` 与 `latex_cold_stdout_pass*.txt`。**第 2–4 轮（稳定连续三轮）均 0 error、0 Overfull hbox、0 Overfull vbox、0 Underfull hbox、0 Underfull vbox、0 Missing character、0 undefined reference/citation**；第 3、4 轮 rerun=0，页数与字节数稳定（最终 1,557,479 字节；PDF 元数据时间戳使每次重编的哈希可变）。其后 `latex_look` 以已稳定 aux 再复核两遍（186 页，各项全零）并输出最终 `main.pdf`，随即原样复制到成品；最终交付为 **1,557,479 字节、sha256 `a76f37b28c2c509efc6986737445cacc6854616dec1f14b40f067b41c2e7c7cf`**，`源码/main.pdf` 与 `成品/...pdf` 逐字节相同，`latex_delivered.log` 为该最终日志。
- 最终 `main.log`：`Output written on main.pdf (186 pages)`；`!` 错误 0；file-line 错误 0。非阻断提示统计：LeTeX Font Warning 2（SimSun 无 sc 形状，用 m/n 代替；`Some font shapes were not available`）、amsfonts Warning 1（源文旧 `\frak` 建议 `\mathfrak`，照源不改）、hyperref PDF string 提示 471（书签中含数学 token，hyperref 自动去除，照常不影响正文）。**0 error / 0 Overfull / 0 Underfull / 0 Missing char** 的门禁结论不依赖这些非阻断提示。
- 终稿 PDF 度量与哈希：186 页，**1,557,479 字节**，sha256 `a76f37b28c2c509efc6986737445cacc6854616dec1f14b40f067b41c2e7c7cf`。

## 5. 字体与中文可见性验收

- `pdffonts 成品/...pdf`：含 `SimSun`、`SimHei`、`KaiTi`（CID TrueType，emb=yes、sub=yes、uni=yes）及 LM/CM 数学字体；不再是“只有拉丁字体”的空中文 PDF。
- `pdftotext -enc UTF-8 -layout`：汉字正常抽出，`work/qa/final_text.txt` 由终稿直接生成；页眉、摘要、正文中文可全文检索。页数 split(`\f`) 187 项末项空，对应 186 页。
- `pdftoppm -r 110 -png` 抽检终稿并存 `work/qa/render/final_p*.png`：p.1（题名/摘要/导读，中文与公式完整）、p.59（ch14 含 tiny 长作用量式与中文段落，无裁切）、p.123、p.124（两张等变 K 理论表，局部小字号可读）、p.170（附录 K 含小字号多行留数式，中文与编号完整）。另目检 p.1/59/104/111 修复前后对比确认中文由缺失变为完整可见。
- 原始图片与 L4 PDF 不入库；`render/` 为本地抽检 PNG（`.gitignore` 排除，不入库）。排版/字体改动以外的所有文字与公式变化均见 `apply_qa_fixes.py` 与 `qa_disposition_lead.md`。
