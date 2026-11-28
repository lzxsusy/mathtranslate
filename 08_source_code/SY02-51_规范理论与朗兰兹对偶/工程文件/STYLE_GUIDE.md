# STYLE_GUIDE —— SY02-51《规范场论与朗兰兹对偶》译稿约定

> 本文件是给译手（含 subagent）的硬性约定。与 `工程文件/BRIEF.md`、`工程文件/work/glossary.tsv` 配合使用。
> 底本：E. Frenkel, *Gauge Theory and Langlands Duality*, Séminaire Bourbaki no 1010 (2009), arXiv:0906.2747v1, 32 页。

## 0. 一件事都不要自作主张

- **不补写、不改写、不合并、不调整顺序。** 原文的段落、编号、条目、公式位置一律照搬。
- 原文是讲稿，不是论文；不要把 “we will sketch” 改写成 “我们证明”，也不要把物理启发写成数学定理。
- 原文缺定义、缺证明、自相矛盾的地方，**不许替作者补**；写成 `yizhu` 译注说明「原文未交代」并给可核的出处。
- 拿不准的读法，宁可写 `[译者按（无外部依据）：…]`。

## 1. 文件与流程

- 每个 chunk 一个文件：`源码/chunks/chNN.tex`，只写正文，**不要**写 `\documentclass`、`\begin{document}`、`\input`。
- 只用已有的宏与定理环境（见 §3）。**不要**改 `main.tex` / `preamble.tex`；确实缺宏就先在文件头用 `% NEEDMACRO: \foo` 注明，正文里照常用 `\foo`。
- 写完必须编译一遍：`cd 源码 && xelatex -interaction=nonstopmode main.tex`。要求 **0 error / 0 Missing character / 0 Overfull**。报错就自己修到干净。

## 2. 语言与标点

- 一句一逻辑重心，长句拆到 **60–70 汉字以内**。避免“的的不休”。
- 全角标点（，。；：！？「」（）），英文术语与汉字之间留**半角空格**（如 `Hitchin 模空间`、`D 模`、`A-模型`）。
- 术语按 `glossary.tsv` 与 `01_corpus_zh/数语规范/TERMS.tsv`；首次出现可加英文原文于括号内，之后不再加。
- 人名用通行中文译名：Langlands、Weil、Drinfeld、Lafforgue、Beilinson、Hitchin、Kapustin、Witten、Ngô、Gaiotto、Arthur；首次出现不必括注英文。
- 讲稿体用“我们”“下面简述”“可以证明”“物理上期望”等；不要用“笔者”“本文作者”。

## 3. 已有的宏（直接用，别重定义）

| 宏 | 输出 | 宏 | 输出 |
|---|---|---|---|
| `\LG` | ${}^LG$ | `\Lg` | ${}^L\mathfrak g$ |
| `\LT` `\LB` `\LH` | ${}^LT$ / ${}^LB$ / ${}^LH$ | `\LGc` | ${}^LG_c$ |
| `\Bun` | $\mathrm{Bun}$ | `\Loc` | $\mathrm{Loc}$ |
| `\Rep` | $\mathrm{Rep}$ | `\Dmod` | $\mathrm{D}\text{-}\mathrm{mod}$ |
| `\Coh` `\QCoh` | $\mathrm{Coh}$ / $\mathrm{QCoh}$ | `\Spec` | $\operatorname{Spec}$ |
| `\MH` | $M_H$ | `\Y` | $Y$ |
| `\cN` | $\mathcal N$ | `\SL` `\PGL` `\GL` | $\mathrm{SL}$ 等 |
| `\Hitchin` | $\mathrm{Hitchin}$ | `\Bun_G` | $\mathrm{Bun}_G$ |
| `\rank` `\tr` | $\operatorname{rank}$ / $\operatorname{tr}$ | `\Aut` `\Hom` `\End` | $\operatorname{Aut}$ 等 |

**Langlands 对偶的前缀**：LaTeX 里写 `\LG`、`{}^{L}\Lambda`、`{}^{L}P`。**绝不能写 `\L `（会变成波兰字母 Ł）**。

## 4. 定理环境（编号手写，因原文编号不连续）

原文是讲稿，几乎没有定理环境；若出现 “Theorem/Lemma/Proposition”，用：

```latex
\begin{thm}[2.1] … \end{thm}
\begin{lem}[2.2] … \end{lem}
\begin{prop}[2.3] … \end{prop}
\begin{cor}[2.4] … \end{cor}
\begin{defn}[2.5] … \end{defn}
\begin{rem}[2.6] … \end{rem}
```

- 可选参数写原文编号的纯数字形式（如 `[2.1]`），环境头会印成“定理 2.1.”。
- **不要**给环境加 `\label` 之外的自动编号；原文没有编号的，就不要加可选参数。
- 证明用 `\begin{proof}…\end{proof}`。

## 5. 公式

- 原文**有编号**的公式用 `\begin{equation}…\tag{2.1}\label{eq:2.1}\end{equation}`；编号由 `\tag` 手写，**不要**依赖自动计数器（原文编号按节，且有 (0.1) 这类节前编号）。
- 原文**无编号**的公式用 `\[ … \]` 或 `align*`。
- 分式、大算子优先 `\begin{gathered}`/`aligned` 断行，避免 Overfull。
- 可交换图：小图用 `array`；结构复杂的用 `tikz`/`tikz-cd`（preamble 已加载）。
- **笔误留痕**：在对应行末加
  `% [Tutor Note: 原文 "xxx"，译文照原文保留，已在 reports/chNN.md 登记。]`

## 6. 译注（只写在会误解处，每处 ≤120 字）

```latex
\begin{yizhu}
……[来源：原文 §2；或 arXiv:hep-th/0604151, §3]
\end{yizhu}
```
- 译注头「译注 N：」由环境自动生成，**正文里不要再写**。
- 没有外部依据时写：`[译者按（无外部依据）：…]`（不要编文献）。
- 来源分级：A = 原著/原始论文/经典教材；B = nLab / Stacks Project / ProofWiki（单用要标「待核」）；I = 本库既有译注。**禁用**知乎/百度/CSDN/博客/AI 摘要。

## 7. 与底本对读的方法（重要）

PDF 文本层**会丢重音、连字、上下标**：

1. 先读 `工程文件/work/pages/pNNN.txt` 摸清结构；
2. 凡遇到 **重音 / 上下标 / 黑体花体区分 / 交换图 / 容易读错的符号**，必须开 `工程文件/work/pages/pNNN.png` 核对；
3. 170 dpi 看不清时用 PyMuPDF 局部高倍裁切：
   ```
   python.exe -c "import pymupdf; d=pymupdf.open('...'); p=d[N]; pix=p.get_pixmap(clip=pymupdf.Rect(x0,y0,x1,y1), dpi=900); pix.save('out.png')"
   ```
   页面坐标单位是 PDF 点，A4 页面 595×842。
4. 本工程的已知重音/连字坑见 BRIEF §8。

## 8. 环境

- Python：`C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe`
- 编译：`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe`
- Windows 控制台是 GBK：**不要把含中文的字符串 `print` 出来**，写到 UTF-8 文件再用文件工具读。
- 工程根：`C:/Users/admin/Desktop/数译发布/gitee_shuyi/08_source_code/SY02-51_规范理论与朗兰兹对偶/`

## 9. 本工程特殊约定

- 标题：*Gauge Theory and Langlands Duality* → 《规范场论与朗兰兹对偶》。
- 作者：Edward Frenkel → 爱德华·弗伦克尔（正文首次出现可括注 Edward Frenkel；之后用“Frenkel”）。
- Séminaire Bourbaki：保留法文原名，首次出现括注“布尔巴基讨论班”。
- “geometric Langlands correspondence” → 几何 Langlands 对应；“categorical version” → 范畴化版本。
- “Hecke eigensheaf” → Hecke 特征层；“Hecke functor” → Hecke 函子；“Hecke operator” → Hecke 算子。
- “flat bundle” → 平坦丛；“local system” → 局部系统；“oper” 保留英文。
- “endoscopy” → 内窥；“endoscopic” → 内窥的；“fractional brane” → 分数膜；“fractional Hecke eigensheaf” → 分数 Hecke 特征层。
- “S-duality” → S-对偶；“T-duality” → T-对偶；“Mirror Symmetry” → 镜像对称；“brane” → 膜。
- “A-model/B-model” → A-模型/B-模型；“topological field theory” → 拓扑场论；“twisting” → 扭化。
- “surface operator” → 曲面算子；“Wilson operator” → Wilson 算子；“'t Hooft operator” → 't Hooft 算子。
- “lacing number” 保留英文并括注“花边数”；不强行意译。
- “DG stack” → DG 叠；“gerbe” 保留英文。
