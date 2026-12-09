# HANDOFF — SY02-60《相对朗兰兹对偶》

> 交接班文档。每次班次结束更新：做到哪、下一步、坑。**没做完就写没做完，不许写「基本完成」。**

## 当前状态（2026-12-09 13:30，校对与资料卡班）

- 阶段：**校对 + 资料卡扩充已完成，已推 atomgit main（最新提交见 `git log -1`）**；成品 `成品/相对朗兰兹对偶_中译注本.pdf`，**461 页**，xelatex 三遍 **0 error / 0 Overfull \hbox / 0 Missing character**（1 处 1.3pt 的 Overfull \vbox，属页面高度微调，非文本溢出；本轮 13:25 复编译确认）。
- 结构：5 部分 18 章 + 附录 A–E；354 条编号条目；术语表 133 条；`\srcpage` 页锚 176 处；底本 arXiv:2409.04677v1（474 页）。

### 交付物与入口（全量入库）

- 成品：`成品/相对朗兰兹对偶_中译注本.pdf`（461 页；按 L3 不入库，`.gitignore` 已排除，仅工作区/外链）。
- 源码：`源码/chunks/` 43 块 + `源码/main.tex`、`main.toc`、`main.aux`、`main.log`。
- 勘误：`03_translations_meta/SY02-60/` 下 `校对勘误表.tsv`（23 条：19 已合入 / 4 只记不改）、`校对覆盖.md`、`投稿信息.md`、`校对交棒单.md`。
- 资料卡：`资料卡/00–15`（16 个文件）+ `figs/`（3 图 × `.tikz/.svg/.png/.pdf` + `README.md`），共 29 个跟踪文件。
- 说明：`HANDOFF.md`（本文件）、`BRIEF.md`、`版权与署名.md`。
- 校验：xelatex 三遍 0 error / 0 Overfull hbox / 0 Missing character（1 处 1.3pt vbox）；git 工作区干净，`atomgit/main` 已同步。

### 本轮（校对班）做了什么

1. **全书校对**：43 块抽查 26 块（底本 p10–p473，覆盖 ch1/ch3/ch5–ch13/ch15/ch17/ch18/ch20–ch24/ch26/ch28/ch33/ch34/ch37/ch38/ch39/ch41/ch42/ch43），产出 `03_translations_meta/SY02-60/校对勘误表.tsv` 共 **23 条**（高 0 / 中 12 / 低 11），逐条对照底本源核验（底本源在仓外 `_bsv_build/`，文本层 L4，未入库）。
2. **修正合入 19 条**至 `源码/chunks/`（勘误表第 1,2,3,6,7,8,10–21,23 行，含补 `\cite{Segal:1987sk}`、`\mathfrak{a}` 加粗、`\Res` 符号、§ 号、术语统一等）；`源码/main.tex` 未手改。
3. **4 条只记不改**（勘误表第 4,5,9,22 行 = `资料卡/04-术语文献勘误.md` §四 E08–E11）：经底本源核对，问题出在底本本身（括号不平衡、上标位置、记法不一致、漏反斜杠），按「数学原样」保留，记入 04 待与作者沟通。
4. **资料卡体检**：`资料卡/05-卡片体检报告.md` —— 对既有 5 卡（00–04）逐项体检：00 通过；01（2 硬错/2 缺口）、02（2/0）、03（11 硬错/40 缺口）、04（3/0）需修，合计 18 硬错/42 缺口。报告写就后整合阶段已修复：01 的 C03/C05/C06/C08/C16、03 补入 40 个 label（929→969 行，与源码 969 个 `\label` 全覆盖）、04 的 E01/E02/E03/E05 与 `04:192` 断表；现状硬错 0、缺口 0，余 02 的 7 条内容表述与 03 的 16 处类型归类（见 05 报告复核补记）。
5. **新增 10 张主题资料卡**：`06-超球对偶总览`、`07-剪切与几何Satake`、`08-Plancherel代数与公式`、`09-周期三件套`、`10-相对L函数与L层`、`11-整体几何猜想`、`12-P1算例`、`13-数值猜想与GGP`、`14-局部整体图表`、`15-附录工具速查`；每张含主旨/陈述（带页码与 label）/与主线关系/英文原文+中译证据/caveat/关联卡。`00-速览.md` 追加「资料卡清单」。
6. **配图 3 张**（`资料卡/figs/`，TikZ 自绘，非底本截图）：`fig-spherical-duality`、`fig-plancherel`、`fig-local-global`，各带 `.tikz/.svg/.png/.pdf`，`figs/README.md` 记录依据页码与两处措辞修正。
7. **勘误表口径**：`03_translations_meta/SY02-60/校对勘误表.tsv`（TSV，UTF-8，CRLF）与 `投稿信息.md` 已同步（474 页 / 969 行 / 11 条说明，`资料卡` 计数 16）。
8. **提交**：本轮卡片/勘误/文档修正已推 atomgit main；历史节点：`1b948f484`（初版）、`2215c59fb`（HANDOFF）、`5d6e67dd3`（04/05 复核补记）。

## 下一班可做的（非阻塞）

1. **校对剩余 17 块**：ch2/ch4/ch14/ch16/ch19/ch25/ch27/ch29–ch32/ch35/ch36/ch40 尚未抽查，可按 `校对勘误表.tsv` 的「位置」列续做。
2. **ch29 与底本非逐字符差异**（`资料卡/04-术语文献勘误.md` 第五节）建议成对精读：这是译注本与底本改动最大的一章。
3. 索引质量：现为英文/数学键 `\index{}`；如需中文索引可做一轮键名规范化（`preamble.tex` 的 `\indexsetup` 已就位）。
4. 显示式内英文 `\mbox` 统一译否、`\yizhu` 全书 0 处（如需译注可整书补），属体例决策。

## 坑（踩过的）

- 作者源码 `\documentclass`/`\newcommand` 只在 BZSVpaper.tex；切块时若整文件当正文会重复 documentclass → 已用 build_skeleton 剥掉导言区。
- `abstract` 在 amsart 里必须在 `\maketitle` 之后；本工程手工排标题+摘要，不用 `\maketitle`。
- `nomencl`+`makeindex` 组合会卡批量模式 → 已改用 `\index`+`\printindex`。
- `translate_kit.py check` 只扫 `chunks/`：`\label{part:structure}`（main.tex）与 `\label{index}`（preamble 生成）必报悬空引用，属工具误报。
- 底本 PDF 页图/文本层属 L4：不入库、不放 `08_source_code/`；只在仓外 `_bsv_build/` 读文本层，用完即删。
- 大文件手写 `\begin{equation}` 注意 `Overfull \hbox`：`\xymatrix` 宽图需 `\resizebox` 或拆行。
- 本仓 `git status` 里有大量**其他工程**的未提交改动（SY02-110/111 等）；提交只能逐路径 add 本工程 + `03_translations_meta/SY02-60`，绝不 `git add -A`。推送用 `atomgit HEAD:main`（master 是旧分支）。
