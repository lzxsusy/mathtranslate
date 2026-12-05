# SY02-100 工程简报（BRIEF）

## 这是什么

两篇同卷、页码连续的 arXiv 论文的合译：

1. Liam Rogel, Ulrich Thiel, *The center of the asymptotic Hecke category and unipotent character sheaves*，arXiv:2307.07276v3，34 页。
2. Jens Niklas Eberhardt, *K-theory Soergel Bimodules*，arXiv:2208.01665v1，20 页。

两篇在主题上互为背景：第一篇研究渐近 Hecke 范畴的 Drinfeld 中心与 Lusztig 的 unipotent 特征层/ Fourier 矩阵猜想；第二篇用等变 $K$-理论（$K$-动元）给出 Soergel 双模的 $K$-理论类比，正是第一篇所依赖的 Soergel 双模技术的"下一层"。

## 底本与源

- 底本 PDF：`source/paper1.pdf`（34 页）、`source/paper2.pdf`（20 页）；合并本 `source/volume.pdf`（54 页，页码 1–34、35–54）。
- **翻译底本是 arXiv LaTeX 源，不是 PDF 文字层**：
  - 第一篇：`curl -L https://arxiv.org/e-print/2307.07276` → `source/tex_a/lusztig.tex`（1125 行）+ `ulthiel.sty` + `lusztig.bbl`。
  - 第二篇：`curl -L https://arxiv.org/e-print/2208.01665` → `source/tex_b/main.tex` + `Inhalt/*.tex`（6 个文件 649 行）+ `preamble/{Pakete,Befehle}.sty` + `main.bbl`。
- 拼版：`source/slices/<id>.tex` 是逐块原文切片（只读基准），`源码/chunks/<id>.tex` 是可译副本。

## 技术路线（为什么这么做）

两篇**分别编译、最后合并**，而不是硬塞进一个 `main.tex`：

- 第一篇用 `biblatex`+`biber`（`lusztig.bbl` 是 biblatex 3.3 格式），第二篇用传统 `thebibliography`（34 个 `\bibitem`）——两种文献机制不能共存；
- 定理环境定义方式不同（`ulthiel.sty` 用 `aliascnt` 共享计数器，`Pakete.sty` 用 `[theorem]`）；
- 各自的 `\section` 都从 1 起编。

所以：`源码/main.tex`（第一篇）与`源码/main2.tex`（第二篇）各自三遍 xelatex，`tools_finalize.py` 把第一篇页数 $N$ 回填进第二篇的 `\setcounter{page}{N+1}` 保证页码连续，再用 PyMuPDF 合并成 `成品/SY02-100_渐近Hecke范畴的中心与K理论Soergel双模.pdf`。这样编号、标签、文献与原文逐字一致。

本地化注入一律放在 `\AtBeginDocument{}` 里：`\uppercasenonmath` 置空、`\contentsname`/`\abstractname`/`\refname` 中文化、`\@setdate` 中文化、定理名中文化（在 preamble 的 `.sty` 里改）、`\zhnote{}`（蓝色脚注）、`\emergencystretch=6em`、`\tolerance=5000`。ctex 用 Fandol 字体（`fontset=fandol`），因为本机没有别的完整中文字体族。

## 分块（15 块）

| 块 | 篇 | 原文 | 行 | 底本页 |
| --- | --- | --- | --- | --- |
| c01 | 一 | §1 引言 | 57–152 | 1–5 |
| c02 | 一 | §2 渐近 Hecke 范畴 | 153–270 | 6–9 |
| c03 | 一 | §3.1–§3.3 多融合/中心/H-归约 | 271–355 | 10–12 |
| c04 | 一 | §3.4–§3.5 Weyl 群与例外胞 | 356–456 | 13–15 |
| c05 | 一 | §4.1–§4.3 二面体情形 | 457–597 | 16–18 |
| c06 | 一 | §4.4–§4.5 渐近范畴与 $A_n$ 中心 | 598–717 | 19–21 |
| c07 | 一 | §4.6 $\mathrm{Ad}(C_n)$ 的中心 | 718–858 | 22–24 |
| c08 | 一 | §5 $H_3$、$H_4$ | 859–965 | 25–27 |
| c09 | 一 | §6 无限 Coxeter 群 | 966–1123 | 28–34 |
| d01 | 二 | §1 引言 | intro.tex 1–104 | 35–38 |
| d02 | 二 | §2 等变 $K$-理论与 $K$-动元 | equivariantkmotives.tex 1–101 | 39–41 |
| d03 | 二 | §3 分层等变 $K$-动元 | stratifiedkmotives.tex 1–147 | 42–45 |
| d04 | 二 | §4 前半 $K$-理论 Soergel 双模 | flagvariety.tex 1–117 | 46–48 |
| d05 | 二 | §4 后半 对应与定理 | flagvariety.tex 118–230 | 49–50 |
| d06 | 二 | §5 用 $K$-动元描述 | kmotivesonflagvarieties.tex 1–39 | 51–54 |

## 验收标准

- 编译：xelatex 三遍，**0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用**。
- 结构：每块 `python tools_check_chunk.py <id>` 必须 `RESULT: PASS`（环境配对、label/ref/cite 序列、数学片段多重集、译注 2–4 条、无半角标点、无残留标记）。
- 流程：`python ../../04_playbook/tools/translate_kit.py gate .` 与 `check .` 都通过。

## 关键工具

| 脚本 | 作用 |
| --- | --- |
| `tools_prepare_sources.py` | 从 arXiv 源生成 `源码/preamble/*.sty`、`main.bbl`、`refs2.tex`（去 inputenc/mmap/fontenc、定理名中文化、去 `\AtEndDocument{\printbibliography}`） |
| `tools_split_chunks.py` | 切 15 块，原文切片留 `source/slices/` |
| `tools_pagemap.py` | 把每块首句定位到 `work/pages/` 得页码区间 |
| `tools_check_chunk.py` | 块级一致性自查（结构/数学/译注/标点） |
| `tools_make_workfiles.py` | 生成 `glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`contracts/*.md` |
| `tools_make_chunks_json.py` | 生成 kit 要的 `work/chunks.json`（flat list，`from`/`to` 为 PDF 页） |
| `tools_finalize.py` | 两篇各三遍 xelatex → 统计 → 回填页码偏移 → 合并 → 报 pages/bytes/sha256 |

## 已知坑（都写进 `work/疑点清单.tsv`）

- `mmap`、`amsaddr`、`ngerman`、`paratype`、`dynkin-diagrams`、`calrsfs`、`import` 本机 MiKTeX 缺装，且 `mpm` 装不了（仓库未注册）——已把能删的包删掉、能下载的 `.sty` 放进 `源码/preamble/`。
- xelatex 下 `fontenc`/`inputenc` 会让 `–`、`—` 报 Missing character，必须去掉。
- 第二篇 `\pazocal` 依赖 Zapf Chancery（`zplmr7y.tfm`），本机没有；改用同 OMS 编码的 `rsfs` 花体（DI-03）。
- 切块脚本在文件末尾会少取最后一行：d03 缺 `\end{proof}`、d06 缺 `\end{remark}`，均已补（DI-01）。
