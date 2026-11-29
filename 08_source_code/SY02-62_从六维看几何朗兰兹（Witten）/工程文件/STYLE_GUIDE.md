# STYLE_GUIDE —— SY02-62《从六维看几何 Langlands》译稿约定

> 本文件是译手的硬性约定，与 `工程文件/BRIEF.md`、`工程文件/work/glossary.tsv` 配合使用。
> 底本：E. Witten, *Geometric Langlands From Six Dimensions*, arXiv:0905.2720v1, 30 页。

## 0. 一件事都不要自作主张

- **不补写、不改写、不合并、不调整顺序。** 原文的段落、编号、条目、公式位置一律照搬。
- 原文是讲稿，不是论文；不要把 “we will sketch” 改写成 “我们证明”，也不要把物理启发写成数学定理。
- 原文缺定义、省略常数因子的地方，**不许替作者补**；必要时写 `yizhu` 译注说明「原文如此」。
- 拿不准的读法，宁可写 `[译者按（无外部依据）：…]`。

## 1. 文件与流程

- 每个 chunk 一个文件：`源码/chunks/chNN.tex`，只写正文，**不要**写 `\documentclass`、`\begin{document}`、`\input`。
- 只用 `preamble.tex` 已有的宏与环境。不要改 `main.tex` / `preamble.tex`；确缺宏就在文件头用 `% NEEDMACRO: \foo` 注明。
- 写完必须编译：`cd 源码 && xelatex -interaction=nonstopmode main.tex`。要求 **0 error / 0 Missing character / 0 Overfull**。

## 2. 语言与标点

- 一句一逻辑重心，长句拆到 **60–70 汉字以内**。
- 全角标点（，。；：！？「」（）），英文术语与汉字之间留**半角空格**（如 `Taub-NUT 空间`、`D 模`、`BPS 态`）。
- 术语按 `work/glossary.tsv`；首次出现可括注英文，之后不再加。
- 人名用通行译名：Witten、Langlands、Kapustin、Gaiotto、Nekrasov、Beilinson、Drinfeld、Hitchin、WZW。
- 讲稿体用“我们”“下面简述”“可以证明”“物理上期望”等；不要用“笔者”“本文作者”。

## 3. 已有的宏（直接用，别重定义）

| 宏 | 输出 | 宏 | 输出 |
|---|---|---|---|
| `\Bun` | $\mathrm{Bun}$ | `\Coh` `\QCoh` | $\mathrm{Coh}$ / $\mathrm{QCoh}$ |
| `\Dmod` | $\text{D-mod}$ | `\Rep` | $\mathrm{Rep}$ |
| `\Loc` | $\mathrm{Loc}$ | `\Spec` | $\operatorname{Spec}$ |
| `\cM` `\cH` `\cO` | $\mathcal M$ / $\mathcal H$ / $\mathcal O$ | `\cG` `\cW` `\cF` | $\mathcal G$ / $\mathcal W$ / $\mathcal F$ |
| `\Cs` `\R` `\Z` | $\mathbb C$ / $\mathbb R$ / $\mathbb Z$ | `\TN` | $\mathrm{TN}$ |
| `\GL` `\SL` `\PGL` | $\mathrm{GL}$ 等 | `\rank` `\tr` | $\operatorname{rank}$ / $\operatorname{tr}$ |

原文的 $G^\vee$ 直接写 `G^\vee`；$\mathfrak g$ 直接写 `\mathfrak g`。

## 4. 公式

- 原文公式号用 `\begin{equation}\tag{3.1}` 手排，**不要**依赖自动编号。
- 长公式按 amsmath 重排（`aligned`、`split`），不改变符号与顺序。
- 原文跨行断开的公式（如 Taub-NUT 度规）重排为一行或 `aligned`，编号位置不变。
- 星号用 `\ast`；Hodge 星写 `\ast`。

## 5. 脚注与译注

- 原文脚注 1–9 用 `\footnote{}`，位置照原文。
- 译注用 `yizhu` 环境或 `\zy{}`；每条译注都要有出处或明确标“无外部依据”。
- 译注密度控制在每块 ≤2 条；能用术语表解决的不要开译注。

## 6. 参考文献

- 保留英文原貌，编号 `[1]`–`[30]` 照原文；只把标题 “References” 译为“参考文献”。
- 不在正文里新增引用；原文引用编号照抄。
