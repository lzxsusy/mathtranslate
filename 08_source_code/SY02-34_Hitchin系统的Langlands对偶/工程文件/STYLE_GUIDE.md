# STYLE_GUIDE —— SY02-34《Hitchin 系统的 Langlands 对偶》译稿约定

> 本文件是给译手（含 subagent）的硬性约定。与 `工程文件/BRIEF.md`、`工程文件/work/glossary.tsv` 配合使用。
> 底本：R. Donagi, T. Pantev, *Langlands duality for Hitchin systems*, arXiv:math/0604617v3, 75 页。

## 0. 一件事都不要自作主张

- **不补写、不改写、不合并、不调整顺序。** 原文的段落、编号、条目、公式位置一律照搬。
- 原文的**笔误照原文保留**，只加代码注释留痕（见 §5），不得在正文里"顺手改正"。
- 原文缺定义、缺证明、自相矛盾的地方，**不许替作者补**；写成 `yizhu` 译注说明「原文未交代」并给可核的出处。
- 拿不准的读法，宁可写 `[译者按（无外部依据）：…]`。

## 1. 文件与流程

- 每个 chunk 一个文件：`源码/chunks/chNN.tex`，只写正文，**不要**写 `\documentclass`、`\begin{document}`、`\input`。
- 只用已有的宏与定理环境（见 §3）。**不要**改 `main.tex` / `preamble.tex`；确实缺宏就先在文件头用 `% NEEDMACRO: \foo` 注明，正文里照常用 `\foo`。
- 写完必须编译一遍：`cd 源码 && xelatex -interaction=nonstopmode main.tex`。要求 **0 error / 0 Missing character / 0 Overfull**。报错就自己修到干净。

## 2. 语言与标点

- 一句一逻辑重心，长句拆到 **60–70 汉字以内**。避免"的的不休"。
- 全角标点（，。；：！？「」（）），英文术语与汉字之间留**半角空格**（如 `Hitchin 底空间`、`D 模`）。
- 术语按 `glossary.tsv` 与 `01_corpus_zh/数语规范/TERMS.tsv`；首次出现可加英文原文于括号内，之后不再加。
- **gerbe** 保留英文；**torsor** 译「主齐性空间」；**moduli stack** 译「模叠」；**coarse moduli space** 译「粗模空间」。
- 人名用通行中文译名 + 首次附英文（Hitchin、Langlands、Kostant、Faltings、Simpson、Saito 等一般不加括号）。

## 3. 已有的宏（直接用，别重定义）

| 宏 | 输出 | 宏 | 输出 |
|---|---|---|---|
| `\Higgs` | $\mathbf{Higgs}$（模叠） | `\Higs` | $\mathrm{Higgs}$（粗模空间） |
| `\LHiggs` | ${}^L\mathbf{Higgs}$ | `\Higgsreg` `\Higgsss` `\HiggsG` `\HiggsLG` | 加下标的版本 |
| `\Bun` `\LBun` | $\mathrm{Bun}$ 等 | `\Loc` | $\mathrm{Loc}$ |
| `\cT` `\cTbar` `\cTo` | $\mathcal T$ / $\overline{\mathcal T}$ / $\mathcal T^0$ | `\cC` `\cO` `\cL` | 花体 C O L |
| `\Ctil` `\Btil` | $\widetilde C$ / $\widetilde B$ | `\Lg` `\LG` `\LT` `\LB` | ${}^L\mathfrak g$ / ${}^LG$ / ${}^LT$ / ${}^LB$ |
| `\LDelta` | ${}^L\Delta$ | `\Prym` | 广义 Prym 记号 |
| `\Hecke` `\LHecke` | $\mathcal Hecke$ / ${}^L\mathcal Hecke$ | `\Hfam` `\Dop` `\Rees` `\Ec` | H / D / R / E 花体 |

**Langlands 对偶的前缀**：LaTeX 里写 `\LG`、`{}^{L}\Lambda`、`{}^{L}P`。**绝不能写 `\L `（会变成波兰字母 Ł）**。

## 4. 定理环境（编号自动，不要手写数字）

```latex
\begin{lem} … \end{lem}        % 引理
\begin{prop} … \end{prop}      % 命题
\begin{cor} … \end{cor}        % 推论
\begin{claim} … \end{claim}    % 断言
\begin{defn} … \end{defn}      % 定义
\begin{rem} … \end{rem}        % 注
\begin{exmp} … \end{exmp}      % 例
\begin{notn} … \end{notn}      % 记号
\begin{thm} … \end{thm}        % 定理（带节号）
\begin{mainthm}[A] … \end{mainthm}  % 定理 A / B / C / D（字母，不带节号）
\begin{proof} … \end{proof}    % 证明（自动带"证明."与小方块）
```

- **绝对不能**给这些环境加数字可选参（`\begin{lem}[4.5]` 会渲染成「引理 4.5 (4.5)」）。编号由计数器自动给出，顺序与原文一致即可。
- `\begin{mainthm}[X]` 是唯一需要可选参的环境。

## 5. 公式

- 原文**有编号**的公式用 `\begin{equation}…\label{eq:N}\end{equation}`，编号由 LaTeX 自动递增。**每个 chunk 的编号区间已分配**（见任务书），若实际编号与预期不符，先数一遍再回报，不要手动加 `\tag`。
- 原文**无编号**的公式用 `\[ … \]` 或 `align*`。
- 分式、大算子优先 `\begin{gathered}`/`aligned` 断行，避免 Overfull。
- 可交换图：小图用 `array`；结构复杂的用 `tikz`（`\usetikzlibrary` 未加载 arrows，用 `\draw[->]` 即可）。
- **笔误留痕**：在对应行末加
  `% [Tutor Note: 原文 "xxx"，译文照原文保留，已在 reports/chNN.md 登记。]`

## 6. 译注（只写在会误解处，每处 ≤120 字）

```latex
\begin{yizhu}
……[来源：nLab "…"，URL（Last revised …; 2026-11-25 访问）]
\end{yizhu}
```
- 译注头「译注 N：」由环境自动生成，**正文里不要再写**。
- 没有外部依据时写：`[译者按（无外部依据）：…]`（不要编文献）。
- 来源分级：A = 原著/原始论文/经典教材；B = nLab / Stacks Project / ProofWiki（单用要标「待核」）；I = 本库既有译注。**禁用**知乎/百度/CSDN/博客/AI 摘要。

## 7. 与底本对读的方法（重要）

PDF 文本层**会丢掉所有重音记号**：`\overline{\mathcal T}`、`\tilde{C}`、`\bar p` 全部退化成 `T`、`eC`、`p`。所以：

1. 先读 `工程文件/work/原文/pNNN.txt` 摸清结构；
2. 凡遇到 **重音 / 上下标 / 黑体花体区分 / 交换图 / 容易读错的符号**，必须开 `工程文件/work/pages/pNNN.png` 核对；
3. 170 dpi 看不清时用局部高倍裁切：
   ```
   python.exe C:/Users/admin/Downloads/_donagi/crop.py <页> <x0> <y0> <x1> <y1> <dpi> <输出.png>
   python.exe C:/Users/admin/Downloads/_donagi/srch.py <页> "<原文片段>"   # 返回坐标
   ```
   （python 路径见 §8；`crop.py` 坐标单位是 PDF 点，页面 612×792。）

## 8. 环境

- Python：`C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe`
- 编译：`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe`
- Windows 控制台是 GBK：**不要把含中文的字符串 `print` 出来**，写到 UTF-8 文件再用文件工具读。
- 工程根：`C:/Users/admin/Desktop/数译发布/gitee_shuyi/08_source_code/SY02-34_Hitchin系统的Langlands对偶/`

---

## 附：分块作业与本轮外派（2026-11-25）

### 编译（每块自查用，不要改 main.tex）
```
cd 源码 && xelatex -interaction=nonstopmode _t_ch07b.tex
```
每块已备好独立驱动 `_t_ch07b.tex` / `_t_ch08.tex` / `_t_ch09.tex` / `_t_ch10.tex` / `_t_ch11.tex` / `_t_ch12.tex`
（内含 `\setcounter{equation}{起始号}`，只 `\input{chunks/chXX}`）。**只写自己那一份 chunk 文件**，不要动 main.tex、preamble.tex、别人的 chunk。
xelatex 全路径：`C:/Users/admin/AppData/Local/MiKTeX/miktex/bin/x64/xelatex.exe`
验收：`grep -c "Missing character" _t_chXX.log`、`grep -n "Overfull" _t_chXX.log`、`grep -c "^! " _t_chXX.log` 全为 0。

### 原文编号（务必对齐，全文 51 个编号公式连续）
(16)(17)(18) p35 | (19) p36 | (20)(21) p38 | (22)(23) p41 | (24)(25) p44 | (26)(27) p45 | (28)(29) p47
(30)(31)(32) p48 | (33)(34)(35)(36) p49 | (37)(38)(39) p50 | (40) p51 | (41) p52 | (42)(43) p53 | (44)(45)(46)(47) p55
(48)(49) p64 | (50)(51) p65  （§6 的编号在 p64–65，不在章节开头）

### 各块页码（原文 PDF 页）
ch07b = p35–47（§4.7 整体对偶的证明）；ch08 = p47–56（§5.1）；ch09 = p56–60（§5.2–5.4）；
ch10 = p60–67（§6，含唯一编号图 Figure 1，在 p61）；ch11 = p67–72（附录 A）；ch12 = p72–75（参考文献）。

### 回图核对的工具（底本 PDF）
`PY=C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe`
- 抽某页文字：`"$PY" /c/Users/admin/Downloads/_donagi/srch.py <页> "<英文片段>"` 会给出坐标，再用
  `"$PY" /c/Users/admin/Downloads/_donagi/crop.py <页> x0 y0 x1 y1 <dpi 900~1200> out.png` 裁图，然后用 read_image 看。
- 页面整图：`工程文件/work/pages/pNNN.png`（170dpi，看不清重音，只能看版式）。
- 已知：PDF 文本层把 `\bar`、`\tilde` 全部丢掉，把 `\mathcal`/`\mathbb`/斜体压成同一字形。凡遇到 $T$、$I$、$H$、$W$、$\Lambda$ 之类带花体/黑板的符号，**必须 900dpi 以上回图**再落笔。
- 判断"哪个符号是哪个"时，先在该页找一句不含公式的英文作锚点定位纵坐标，再左右裁。

### 必须登记的东西（写进 reports/chXX.md）
1. 页范围、编号条目清单、译注条数；
2. **回图核对过的地方**（逐个列出"pNN 的 XX 符号"）；
3. **原文自身的笔误/不一致**（保持译文照录、只在 `% [Tutor Note: …]` 留痕）；
4. 你**真实卡住过**的 gap、你怎么查的（哪一句、查了什么、结论），以及仍未解决的（标 `待核`）。
   —— 这一项是主人点名要的工程训练数据，只写真实的，不要为了凑数编。
