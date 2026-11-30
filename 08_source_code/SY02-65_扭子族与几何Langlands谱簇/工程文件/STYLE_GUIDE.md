# STYLE_GUIDE —— SY02-65《扭子族、Higgs 丛计算与几何 Langlands 对应中的谱簇》译稿约定

> 本文件是译稿的硬性约定，与 `工程文件/BRIEF.md`、`工程文件/work/glossary.tsv` 配合使用。
> 底本：C. Simpson, *Twistor families of connections, Higgs bundle calculations and applications to spectral varieties in the geometric Langlands correspondence*, Chern Lectures, YMSC Tsinghua, 2024-05-28–30，15 页，4 节。

## 0. 不补写

- **不补写、不改写、不合并、不调整顺序。** 原文的段落、编号、条目、公式位置一律照搬。
- 原文是讲义，不是论文：不要给定理补证明，不要把「we expect / should / it is natural to」改写成「可以证明」。
- 原文没给的常数、维数、覆盖次数，不许替作者补；必要时用 `yizhu` 写「原文如此」或登记到 `work/疑点清单.tsv`。
- 拿不准的读法，宁可写「译者按（无外部依据）：……」。

## 1. 文件与流程

- 每个 chunk 一个文件：`源码/chunks/chNN.tex`，只写正文，**不要**写 `\documentclass`、`\begin{document}`、`\input`。
- 只用 `preamble.tex` 已有的宏与环境；不要改 `main.tex` / `preamble.tex`。
- 写完必须编译：`cd 源码 && xelatex -interaction=nonstopmode main.tex`，三遍。要求 **0 error / 0 Missing character / 0 Overfull / 0 Underfull**，且无 hyperref 警告。

## 2. 语言与标点

- 一句一逻辑重心，长句拆到 **60–70 汉字以内**。
- 全角标点（，。；：！？「」（））；英文术语与汉字之间留**半角空格**（如 `Higgs 丛`、`$\lambda$-联络`、`Hodge 模空间`）。
- 术语按 `work/glossary.tsv`；首次出现可括注英文，之后不再注。
- 人名一律保留拉丁字母：Simpson、Hitchin、Deligne、Mochizuki、Donagi、Pantev、Gaitsgory、Drinfeld、Laumon、Narasimhan、Seshadri、Beauville、Ramanan、Goldman、Millson、Kapustin、Witten、Hausel、Thaddeus。
- 讲义口吻用「我们」「下面」「可以证明」；不要用「笔者」「本文作者」。

## 3. 已有宏（直接用，别重定义）

| 宏 | 输出 | 宏 | 输出 |
|---|---|---|---|
| `\C` `\R` `\Z` `\Q` | 数域 | `\PP` `\GG` `\Aff` | $\mathbb P$ / $\mathbb G$ / $\mathbb A$ |
| `\cM` `\cB` `\cO` `\cE` `\cF` `\cG` `\cL` `\cV` `\cW` | 花体 | `\fD` `\fX` | $\mathfrak D$ / $\mathfrak X$ |
| `\GL` `\SL` `\PGL` `\PSL` | 群 | `\Bun` `\Prym` `\Tw` `\Exc` `\Higgs` `\Hecke` | 算子名 |
| `\coker` `\Zero` | 算子 | `\dR` `\Dol` `\Betti` `\tp` `\an` `\parab` `\vrt` `\horiz` | 上下标文本 |
| `\barX` `\barY` | $\overline X$ / $\overline Y$ | `\Aff` `\tp` `\vrt` | 为避免与 `\AA` `\top` `\vert` 冲突而设 |

## 4. 公式

- 原文公式号用 `\begin{equation}\tag{2.1}` 手排；原文没有编号的公式用 `\[...\]` 或 `equation*`，**不新增编号**。
- 长公式按 amsmath 重排（`aligned`、`split`），不改变符号与顺序；交换图用 `tikzcd`。
- 上下标逐个核对：$c_2^{\parab}$、$M_\lambda^{\tp}$、${}^L G$、${}^L f^{-1}(b)$、$\bar C^{\,16:1}C$ 都不要漏。
- 文本层常把上标压平（`c2par`、`LG`、`X¯`），排公式前必须回 `original/pageNN.png` 核对。

## 5. 译注

- 用 `yizhu` 环境，自动编号「译注 n」，橙色方框。
- 只写在会误解处：记号冲突（$\bar X$、$X$、谱簇）、原文笔误、跳步的关键背景。密度 ≤3 条/千字。
- 每条译注必须能指回原文的具体句子或公式；纯推断标「译者按（无外部依据）」。
- 不在译注里写「初译稿如何如何」这类工程内部过程。

## 6. 编号与引用

- 节、小节、定理、命题、猜想编号一律照原文：§1、§2.3、定理 2.2、猜想 4.1。
- 原文用方括号引用（[DPS 2016]、[DP 2019]、[DPS 2024]），照抄；原文没有参考文献表，不补条目、不补 arXiv 号。
- 定理环境头部已有编号，正文引用写「定理 2.2」「猜想 4.1」，不写「定理 2.2.」。

## 7. 成品

- `源码/main.pdf` 编译通过后复制为 `成品/SY02-65_扭子族与几何Langlands谱簇_中译注本.pdf`。
- 标题页、译者说明、目录、8 个 chunk 的顺序固定；改动 chunk 后必须整书重编译并目检受影响页。
