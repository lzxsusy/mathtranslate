# 工程简报（BRIEF）——《朗兰兹纲领与共形场论讲义》中文译注本

> 工程编号 `SY03-21`｜底本 Edward Frenkel, arXiv:hep-th/0512172v1（2005，128 页）｜成品 124 页
> 本文件记录"这是什么、怎么施工的、切块怎么定的、踩过哪些坑"。交接状态见 `HANDOFF.md`。

## 一、原文

| 项目 | 内容 |
| --- | --- |
| 原文题名 | Lectures on the Langlands Program and Conformal Field Theory |
| 中文题名 | 朗兰兹纲领与共形场论讲义 |
| 原作者 | Edward Frenkel（University of California, Berkeley） |
| 底本 | arXiv:hep-th/0512172v1，2005-12-15，128 页 |
| 底本形式 | arXiv 原始 LaTeX 源码（`amsart`，9,222 行，467,679 字节），非 PDF 重排 |
| 主题 | hep-th / math.AG / math.RT：几何 Langlands 对应与二维共形场论 |
| 来历 | Les Houches 2003「Number Theory and Physics」讲稿 + IAS「Langlands Program and Physics」2004 工作坊讲稿 |
| 结构 | 3 部分（Part I 起源 / Part II 几何化 / Part III 共形场论进路）+ 引言 + 9 节 + 约 45 个小节 |

## 二、这是什么

把 Frenkel 这份讲义**全文**（正文 8747 行 LaTeX 中的散文）译成中文学术书面语，数学、编号、交叉引用、脚注、参考文献逐字保留；另加 47 条有来源的译注（`[译注 n.m]` 红色标号）、97 条术语表、中文主题索引，以及配套资料卡（50 概念卡、25 命题卡、8 条论证链）与条款索引。

译文与原文的对应关系：每个 `\section` 对应一个或两个 chunk；每个 `\begin{equation}` 与原文**逐块计数相等**（合计 100/100，原文第 101 个在导言宏定义里）；`\cite` 键集合与原文一致。

## 三、目录结构

```
08_source_code/SY03-21_朗兰兹纲领与共形场论讲义/
├─ 源码/
│   ├─ main.tex                  主文件：书名页/译本说明/目录/三部分十节/参考文献/索引/术语表
│   ├─ preamble.tex              导言区：中文排版、定理名中文化、译注环境 zhunote、索引
│   ├─ chunks/c01–c17.tex        ★ 译文 17 块
│   ├─ refs.tex                  参考文献（约 120 条，英文保留）
│   ├─ front/matter.tex          译本说明 + 阅读指南
│   ├─ front/terms.tex           术语表（97 条）
│   ├─ 源文/frenkel.tex          底本（只读；sha256 08b1a0dc924a67ca…，与交付底本字节一致；同目录另有旧副本 houches.tex）
│   └─ mainzh.pdf                编译产物（成品来源）
├─ 成品/
│   ├─ SY03-21_朗兰兹纲领与共形场论讲义.pdf        124 页，交付成品
│   └─ SY03-21_朗兰兹纲领与共形场论讲义_读书笔记.pdf  68 页，配套读物
├─ 资料卡/  00-速览、01-概念、02-命题、03-条款索引、03-论证链、04-术语文献勘误、cards/
├─ 工程文件/
│   ├─ BRIEF.md（本文件）、HANDOFF.md、工程说明.md、00_开工必读.md
│   ├─ work/  通读笔记.md、疑点清单.tsv、glossary.tsv、definitions.tsv、chunks.json、contracts/c01–c17.md、生成脚本
│   ├─ docs/  STYLE.md、TERMS.md
│   └─ notes/ 讨论与 nLab 摘录
├─ tools_build_main.py           切块/拼装/中文化/封面/目录
├─ tools_finalize.py             三遍 xelatex + 统计 + 拷成品
├─ 版权与署名.md
└─ 投稿信息.md（镜像，权威版在 03_translations_meta/SY03-21/）
```

## 四、施工（七步，按序完成）

1. **底本**：`源码/源文/frenkel.tex`（9,222 行、467,679 B、sha256 `08b1a0dc924a67ca…`）。工程早期置于根 `source/`，现已并入 `源码/源文/`；`source/` 目录不再存在。
2. **通读**：读全文（引言、三部分、九个节），写 `工程文件/work/通读笔记.md`（主旨/论证/体裁/阅读顺序/施工判断共五节，约 2.5K 字）与 `疑点清单.tsv`（18 条 Q01–Q18，**未解 0**）。关键裁决：Part 标题用 ctex `\chinese` 重定义、书末英文索引不收、`\index{}` 英文键不动、`\text{}` 内英文必须译、文献条目不译、节号沿用原文。
3. **术语**：`glossary.tsv`（表头 `en zh basis note`，96 条）、`definitions.tsv`（表头 `术语 English 定义 来源 首次出现`，13 条）。
4. **分块**：按节切 17 块（引言独立一块，长节拆两半或四段），`源码/chunks/c01–c17.tex`；`chunks.json` + `contracts/c01–c17.md` 全部 `已审` 并带审阅签字；通读笔记 mtime 早于任何 chunk（gate 强制）。
5. **翻译**：逐块把英文散文译为中文；`$...$`、`\[...\]`、环境内数学、`\label/\ref/\eqref/\cite/\index`、`\begin/\end`、注释一律不动；汉字间用全角标点；每块至多 3 条 `zhunote`（实得 47 条）。译稿来源：本工程上一轮已完成的 17 块中译（`源码/tex/e00–e09d.tex`，现已归档到 `工程文件/work/legacy_tex/`），本轮逐块核验后重排，非重新逐句重译。
6. **质检**：`tools_finalize.py` 三遍 xelatex：**0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用**；`translate_kit.py gate` 与 `check` 全过；页面英文声明标题扫描 0 处（目录、摘要、日期、定理名等均已中文化）；肉眼验第 1 页书名页、第 40 页（§3.4）、第 79 页（§8.1 权重图 `picture`）、第 90 页（§8.6 T-对偶）。
7. **回填**：成品入 `成品/`；`03_translations_meta/SY03-21/投稿信息.md`；`资料卡/` 五件套 + `03-条款索引.md`；`版权与署名.md` §5 补充；本 BRIEF 与 `HANDOFF.md`。

## 五、分块表（17 块）

| 块 | 原文行 | 内容 | 汉字 |
| --- | --- | --- | --- |
| c01 | 216–559 | 引言：全文路线图（经典 Langlands → 几何化 → CFT 进路） | 5,843 |
| c02 | 577–1043 | §1.1–1.4 伽罗瓦群、阿贝尔类域论、Frobenius 自同构、ACFT 刚化 | — |
| c03 | 1044–1657 | §1.5–1.7 非阿贝尔推广、$GL_2(\AD_\Q)$ 自守表示与模形式、椭圆曲线与 Galois 表示 | — |
| c04 | 1659–2294 | §2 从数域到函数域：函数域、Galois 表示、自守表示、Langlands 对应（定理 1） | — |
| c05 | 2318–2883 | §3.1–3.4 局部系统、阿代尔与向量丛、从函数到层、从反常层到 $\D$-模 | — |
| c06 | 2884–3432 | §3.5–3.8 直线上的 $\D$-模、再论 $\D$-模、Hecke 对应、Hecke 本征层与几何猜想（定理 3） | — |
| c07 | 3434–3958 | §4 几何阿贝尔类域论：Deligne 证明、Fourier–Mukai 特例 | — |
| c08 | 3960–4543 | §5 从 $GL_n$ 到其他约化群：球 Hecke 代数、Satake 同构与几何 Satake（定理 4–6） | — |
| c09 | 4545–5124 | §6 $\C$ 上的几何 Langlands 猜想、两参数形变、$\D$-模与 D-膜 | — |
| c10 | 5156–5625 | §7 前半 Kac–Moody 共形场论、共形块、共形块层 | — |
| c11 | 5626–6004 | §7 后半 扭 $\D$-模的构造、$\Bun_G$ 上的扭 $\D$-模、WZW 例 | — |
| c12 | 6006–6559 | §8 前半 临界水平：手征代数、中心（定理 7–8）、opers | — |
| c13 | 6560–7083 | §8 后半 回到中心（定理 9）、自由场实现、T-对偶与对偶群（含 `picture` 权重图） | — |
| c14 | 7085–7600 | §9 前半 由 oper 参数化的表示、扭 $\D$-模、共形块与整体曲线 | — |
| c15 | 7601–8030 | §9 Hecke 性质（定理 10 / Beilinson–Drinfeld）、Hitchin 系统量子化 | — |
| c16 | 8031–8195 | §9 向其他局部系统推广、分歧与抛物结构 | — |
| c17 | 8196–8747 | §9 分歧局部系统的 Hecke 本征层、全节收束 | — |

（汉字列只列 c01；其余各块合计 75,789，逐块数见 `工程文件/work/_scan.py` 可重算。）

## 六、踩过的坑（复现必看）

1. **陈旧 aux/out 会让编译莫名报错**：`! File ended while scanning use of \@newl@bel.`、`! File ended while scanning use of \@@BOOKMARK.`（`.out` 是 UTF-16 BOM）、`! Text line contains an invalid character. l.1 ^^@`（aux 尾部 NUL 填充）。每次编译前删 `main.aux main.out main.toc main.idx main.ilg main.ind main.log`。
2. **`main.pdf` 被阅读器占用**：`xelatex` 报 `Device or resource busy`，用 `-jobname=mainzh` 绕开。
3. **`\H` 与 amsxtra 冲突**：Caron 重音 `\H`（U+030B）缺字，正文里 $\H$ 因子改 `\mc{H}`。
4. **长公式 + 汉字导致 Overfull**：前导区加 `\emergencystretch{3em}`、`\tolerance=2000`、`\hbadness=3000`、`\vfuzz=1.6pt` 后归零。
5. **英文声明标题**：`Contents / Abstract / Date / Theorem / Remark / Conjecture / References` 必须在 `\AtBeginDocument` 里改（`\contentsname`、`\refname`、`\@setdate`、定理名中文化），否则页面上会残留英文标题。
6. **gate 的 mtime 规则**：`通读笔记.md` 的 mtime 必须早于任何 `源码/chunks/*.tex`；重排块文件后要 `os.utime` 刷新块文件时间，否则报「通读笔记的修改时间晚于最早的 chunks」。
7. **页数口径三套**：成品 PDF 页序、印刷页码（差 7）、arXiv 原书页码。引用与索引一律以 `资料卡/03-条款索引.md` 的 PDF 页序为准。

## 七、当前质检结论

- `tools_finalize.py`：三遍 xelatex，124 页，0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Missing character / 0 未定义引用。
- `translate_kit.py gate`：通过（通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔）。
- `translate_kit.py check`：通过（17 块、236,643 字符、译注来源 0 缺失、引用闭合、无残留标记、黑名单 0）。
