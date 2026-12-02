# 02-05 块 交付报告

## 一、基本信息

| 项 | 值 |
|---|---|
| 块号 | 02-05（第 2 章 2.3.12 – 2.4.4） |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\02-05.txt`（495 行） |
| 原书页范围 | 印刷页 84–91（PDF 86–93） |
| 块首 | `2.3.12 For Li, M as above a *operation φ ∈ P*_I({Li},M) is A-polydifferential ...` |
| 块尾 | `... This is Coker ν ⊗ O_X; q.e.d. □`（2.4.4 引理证明末） |
| 译文 | `源码\chapters\02-05.tex`（197 行，21019 字符） |
| 中文字数 | 汉字 3784；含中文标点共 4339 |
| 编号段落 | 14 个 `\srcnum`（13 个三编号段 + 节号 2.4，见第五节说明） |
| 页标记 | 8 个（p.84–p.91 各一行 `% [p.N]`） |
| 带号公式 | 4 个：(2.3.19.1)、(2.3.20.1)、(2.4.3.1)、(2.4.4.1)，均用 `\begin{equation*}\tag{...}` |
| 脚注 | 11 条（原书 42–52，自动重排为 1–11） |
| 交换图 | 1 个（2.4.4 证明中的 `tikzcd` 方块图） |
| 列表 | 1 个（2.3.15 定义的三条 `itemize`） |

## 二、自检结果

```
$ grep -c '\\srcnum' 02-05.tex            → 14        （任务书要求 14 ✓）
$ grep -o '% \[p\.[0-9]*\]' 02-05.tex | sort -u | wc -l → 8   （任务书要求 8 ✓）
$ grep -c '```' 02-05.tex                 → 0         （无 Markdown 围栏 ✓）
$ 花括号 { }                              → 574 / 574 （配对 ✓）
$ \begin / \end                           → 7 / 7     （配对 ✓）
$ `\\` 双反斜杠                            → 1 处       （仅 tikzcd 行分隔，正文无反斜杠成对书写 ✓）
$ $ 符号个数                              → 偶数 1250 （行内公式定界配对 ✓）
$ 页标记唯一值 = 页标记总数 = 8            （无重复、无遗漏 ✓）
```

编译验证（临时工程 `C:\Users\admin\Downloads\_b0205\`，`\input{preamble}` + `\input{02-05}`，xelatex 两遍）：

```
Output written on main.pdf (6 pages).
LaTeX Error: 0     Missing character: 0     Overfull/Underfull: 0
```

## 三、编号段落清单

`2.3.12` `2.3.13` `2.3.14` `2.3.15` `2.3.16` `2.3.17` `2.3.18` `2.3.19` `2.3.20` `2.4` `2.4.1` `2.4.2` `2.4.3` `2.4.4`

其中无编号表头按原书排版分派：

- 引理 / 命题 / 推论 / 定义 / 注 / 例 / 练习 / 简单子引理 / 引理的证明 / 简单子引理的证明 一律用 `\bdhead{...}`（原书为小型大写）。
- 2.3.15 的「形式光滑 / 光滑 / 极光滑」用 `itemize`（原书为三条破折号条目）。
- 各证明末尾 `\hfill$\square$`（preamble 无 `\qed`）。

## 四、节标题

| 源文 | 译文 |
|---|---|
| 2.4. The spaces of horizontal sections | `\section{水平截面空间}` |

本节标题按任务书「节标题标准中译」用 `水平截面空间`（术语表：space of horizontal sections = 水平截面空间）。
块内**没有**章首，故不加 `\chapter`；块首直接以 `\srcnum{2.3.12.}` 起（续块体例）。

## 五、关于 `\srcnum{2.4.}`（与 13 个三编号段并存）

源文 p.89 的节标题行在 txt 中写作 `2.4. The spaces of horizontal sections`，与编号段同形。任务书给的
编号段计数为 **14**（2.3.12 … 2.4.4），即把 2.4 这个节号行也计作一段。为同时满足：

1. 印章式节标题（`\section{水平截面空间}`，LaTeX 自动编号）；
2. 机械审计 `grep -c '\\srcnum'` = 14；

的处理是：`\section{水平截面空间}` 之后、节导言段之前，另写一行

```latex
% 源文此处为节标题「2.4. The spaces of horizontal sections」，另存节号以对齐任务书的编号段计数
\srcnum{2.4.} 本节假定 $X\neq\emptyset$ 连通，维数为 $n$。
```

因此译文读作「2.4 水平截面空间」标题 + 「**2.4.** 本节假定……」，与源文节号一一对应，
不多不少正好 14 个 `\srcnum`。若后续统一要求「节标题不占 `\srcnum`」，删去该行即可（计数变 13）。

## 六、术语处理（术语表冻结，全部照表）

首现括注英文（括注形式为全角括号 + 原文英文）：

- A-多微分（A-polydifferential）、伪张量（pseudo-tensor）、复合张量范畴（compound tensor category）
- 形式光滑（formally smooth）、光滑（smooth）、极光滑（very smooth）
- 坐标系（coordinate system）、变分导数（variational derivative）
- 归纳概形（ind-scheme）、水平截面空间（space of horizontal sections）
- 主齐性空间（torsor）、Lagrange 量（lagrangian）
- 其余按表直用：`\mathcal{D}_X`-概形、`\mathcal{D}_X`-空间、余切复形、常 `\mathcal{D}`-模、
  Lie*-代数、Lie*-代数胚、jet 概形、可靠的、形式 étale、奇 Coisson DG 代数（Coisson 不译）。

未译保留原形（STYLE_GUIDE 固定不译词）：étale、de Rham、jet、Coisson、Lagrange（量）、
Euler–Lagrange、Noether、Zariski、DG、ad hoc、torsor（首现括注后仍用「主齐性空间」）。

## 七、记号决定与源文校读

1. **$A^\ell$**：源文正文层把上标 ℓ 写成 `l`/`1`，逐页核图（p084–p091 PNG）确认是斜体字母 **ℓ**
   （`A^ℓ`、`B^ℓ`、`L^ℓ_i`、`R^ℓ`、`N^ℓ`、`I^ℓ`、`J^ℓ`、`Ω_A^{(-1)}`、$R^\ell_x$、$N^{\ell*}_x$），
   译文统一 `A^\ell` 等，不用 `A^l`。
2. **$\mathcal{H}\mathrm{om}$**：源文此处为花体 ℋom（p.84 (ii)、p.87、p.88、脚注 49），与 01-05 块
   已用的 `\mathcal{H}\mathrm{om}` 体例一致；普通 Hom 仍用 `\Hom`。
3. **$P^*_I$ / $P^*_{A^\ell I}$**：源文上标为 `*`（非 `*!`）；而 `\mathcal{M}(\mathcal{Y})^{*!}` 带 `!`，
   已分别照录。
4. **$\operatorname{Spf}\langle R\rangle$、$\Mor_{\mathcal{D}_X}$、$\varprojlim$、$\bigcup\Spec$**：
   preamble 无 `\Spf`/`\Mor`，分别用 `\operatorname{Spf}`、`\Mor`（`\Mor` 由 `\operatorname` 展开，
   实际写作 `\Mor_{\mathcal{D}_X}` 处已确认可编译，见 2.3.15 注 (i)）。
   `\Spf Q:=\bigcup\Spec Q/\mathcal{J}_\alpha`（源文正文层的 `S Spec` 实为大写并集号，已核图）。
5. **原文疑似误植（保留原样，未改）**：p.86 定义第一条「…且 $\Omega_R^{(-1)}$ 消失」——按上下文应为
   $\Omega_A^{(-1)}$。译文照录 $\Omega_R^{(-1)}$ 并在本报告登记，供后续统一勘误。
6. 2.3.13 末「$\Omega_B/\mathcal{O}\cdot\Omega_{B/\mathcal{O}}$」中的 $\mathcal{O}$ 为源文花体 O（非 $O_X$），
   照录 `\mathcal{O}`。
7. 2.3.18 例中源文「关于 $v'-u''v'+u'v''$ 局部化」照录（未作数学上的改写）。
8. 脚注编号：源文 42–52 由 preamble 的 footnote 计数器自动重排（本块内为 1–11），全书编译时随前块
   自动衔接，无需手工指定编号。

## 八、排版调整记录

- **2.3.18 首行**：行内长公式 $B^\ell=k[t,u,v,u',v',\ldots,(v')^{-1}]$ 与 xeCJK 的「逗号后不断行」
  规则冲突，初次编译出现 `Overfull \hbox (14.87pt)`；中间方案（「，并令 $B^\ell=\cdots$」）转为
  `Underfull \hbox (badness 1221)`（该行被拉得很散）。最终把「我们来构造一个」缩为「我们来构造」，
  使长公式恰好收在行末，Overfull/Underfull 均为 0，语义不变。
- 公式环境统一 `\[ \]`（居中、不粗体，与原书一致）；带号公式用 `equation*` + `\tag`，编号右对齐
  到版心右缘，与原书位置一致。
- 交换图（2.4.4）按原书四元方块排：上行 $R^\ell\to\langle R\rangle\otimes\mathcal{O}_X$，
  下行 $R^\ell\otimes R^\ell\to H^0_{DR}(X,R)^{\otimes2}\otimes\mathcal{O}_X$，竖直箭头向上（两个）。

## 九、遗留与风险

1. 本块不含 2.4.5 及以后内容（p.92 起），末段停在 2.4.4 引理证明末的 `□`，与任务书块尾一致。
2. 分页不受控制：临时工程编译为 6 页，与源文 8 页的对应关系由全书编译时的版式决定；
   内容按页标记 `% [p.N]` 逐页对齐，便于后续校验。
3. 第七节第 5 条登记的源文误植（$\Omega_R^{(-1)}$）建议在全书勘误表中统一处理，本块未擅改。
