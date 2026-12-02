# 块 00-02 译稿报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/00-02.txt`（162 行；PDF p.10–12 / 印刷页 p.8–10）
- 输出：`源码/chapters/00-02.tex`（44 行，11893 字节；首行 `% [p.8]` + `\bdhead{0.14.}`，末行到 p.10 脚注 10 的 "creation of all living creatures" by George Pisida."）
- 指标：编号段落 0 个（`\srcnum` 应为 0，实测 0）；页标记 3 个（p.8、p.9、p.10 全覆盖）
- 中文字数：2270（仅计 CJK 汉字）

## 一、段落清单（源文 → 译文，逐段对应，无合并无省略）

| 源文位置 | 内容 | 译文 |
|---|---|---|
| p.8 | 0.14 第 1 段（非交换手征代数的几何例子：𝒢r_x、参数 t_x、G(C((t)))/G(C[[t]])、仿射 Grassmann 流形、D_X-归纳概形） | `\bdhead{0.14.}` 段 1 |
| p.8 | 0.14 第 2 段（平凡化 G-丛给出截面 e、A^ℓ_x = 局部环形式完备化的对偶、左 D_X-模 A^ℓ_X） | 段 2 |
| p.8 | 0.14 第 3 段（A 是手征代数：因子化代数 A^ℓ_{R(X)}、𝒢r_{R(X)} 与 𝒢r_{[S]}、水平截面 e、因子化性质 𝒢r_{[S∪T]}=𝒢r_{[S]}×𝒢r_{[T]}） | 段 3 |
| p.8 | 0.14 第 4 段（非零级时须用典范线丛扭 A^ℓ） | 段 4 |
| p.8 | 0.15 标题句 + 顶点代数等价（[B1]、[K]；T-等变；V_A；脚注 5；ope；A^ℓ_x；V_A-模与弱 T-等变 A-模；脚注 6） | `\bdhead{0.15.}` 段 1 |
| p.8 | 0.15 第 2 段（T 换为 Aff：顶点代数、Z-分次顶点代数、分次顶点代数；脚注 7；Virasoro 向量/应力-能量张量；共形顶点代数、顶点算子代数） | 段 2 |
| p.8 | 0.15 第 3 段（Spec C[[t]] 与 Aut C[[t]]；拟共形顶点代数；非坐标形式圆盘；粘接 → 曲线） | 段 3（跨 p.8/p.9） |
| p.9 | 0.15 第 4 段（局部问题下与顶点代数等价；扭、A^{as}_x 在纯顶点代数框架中很麻烦） | 段 4 |
| p.9 | 0.15 第 5 段（c-栈上的手征代数；基变换；本书停留在 D-模框架） | 段 5 |
| p.9 | 0.16 第 1 段（初衷；形式幂级数运算；VOA 内行；задопасовый волъ；脚注 8） | `\bdhead{0.16.}` 段 1 |
| p.9 | 0.16 第 2 段（高维 X；dim X>1；同伦框架；Coisson 代数任意维数；准经典对象） | 段 2 |
| p.9 | 0.16 第 3 段（复合张量范畴公理化涵盖经典框架，但真正的手征代数不受此处理） | 段 3 |
| p.9 | 0.16 第 4 段（通常曲线 vs 超曲线） | 段 4 |
| p.9 | 0.17 第 1 段（四章内容；抽象废话；Coisson；教科书 [K]、[FBZ] 更生动；脚注 9；两部分；手征同调的形式体系） | `\bdhead{0.17.}` 段 1（跨 p.9/p.10） |
| p.10 | 0.17 第 2 段（蒸馏出的公理难以下咽；对照阅读第二、三章） | 段 2 |
| p.10 | 0.18 第 1 段（几何自守形式；临界级 oper；扭手征 Hecke 代数；G∨-局部系统；谱分解；[Be]；环面时归结为格 Heisenberg 代数） | `\bdhead{0.18.}` 段 1 |
| p.10 | 0.18 第 2 段（退化曲线族的因子化性质；H^{ch}_0 与 Verlinde 规则；紧空间上的积分；（扭）手征 Hecke 代数） | 段 2 |
| p.10 | 0.19（致谢两段合一段：Belavin、Deligne；数学家名单；妻子与孩子（脚注 10）；Phares、Lloyd、Gelfand、O'Sean；NSF DMS-0100108） | `\bdhead{0.19.}` 段 1 |
| p.10 | 0.20（记号约定：x∈Y 的三种含义；ℳ°；Sets；Θ_X、D_X） | `\bdhead{0.20.}` 段 1 |

合计 20 段；脚注 5、6、7（中文）、8、9、10（西里尔原文 + 中文译文）共 6 条，编号与原书 8、9、10 由 00-01 的 1–7 自动接续，一致。

## 二、公式与记号

本块源文**没有编号公式、也没有独立显示式**，全部为行内公式，故未用 `equation*` + `\tag`，`\srcnum` 自然为 0。行内记号逐条照录并对 page 图核对：

| 记号 | 写法 | 说明 |
|---|---|---|
| 仿射 Grassmann 流形 | `$\mathcal{G}r$`、`$\mathcal{G}r_x$`、`$\mathcal{G}r_X$`、`$\mathcal{G}r_{R(X)}$`、`$\mathcal{G}r_{[S]}$`、`$\mathcal{G}r_{[S\cup T]}$`、`$\mathcal{G}r_{X^n}$` | 书中为花体 𝒢 + 斜体 r；`\mathcal{Gr}` 在 cmsy 中会把小写 r 渲染成 ∇（实测「𝒢∇」），故写作 `\mathcal{G}r` |
| 手征包络 | `$A^\ell$`、`$A^\ell_x$`、`$A^\ell_X$`、`$A^\ell_{R(X)}$`、`$A^\ell_{[S]}$` | 斜体 A，ℓ 是**上标**（page 图放大确认），不是 𝒜 |
| 其他 | `$A^{as}_x$`、`$H^{ch}_0$`、`$G^\vee$`、`$\mathcal{M}^{\circ}$`、`$\mathit{Sets}$`、`$\Theta_X$`、`$D_X$`、`$\mathrm{Aff}$`、`$\mathrm{Aut}\,\mathbb{C}[[t]]$`、`$\operatorname{Spec}\mathbb{C}[[t]]$`、`$G(\mathbb{C}((t)))/G(\mathbb{C}[[t]])$` | 均按 page 图核对；`Lie$^*$` 的星号保留 |

## 三、术语处理

冻结术语按 `术语表.tsv` 照用（chiral algebra 手征代数、chiral enveloping algebra 手征包络代数、factorization algebra 因子化代数、affine Grassmannian 仿射 Grassmann 流形、ind-scheme 归纳概形、vertex algebra 顶点代数、operator product expansion 算子乘积展开、formal disc 形式圆盘、punctured formal disc 去心形式圆盘、c-stack c-栈、compound tensor category 复合张量范畴、chiral homology 手征同调、central charge 中心荷、tangent sheaf 切层、dual category 对偶范畴、Coisson、oper、Heisenberg、Kac-Moody、Virasoro、BV、étale 按固定不译处理）。

本块新出现、术语表未收的处理（建议入表）：

| 英文 | 译法 | 备注 |
|---|---|---|
| chiral enveloping algebra | 手征包络代数 | 首现附英文；0.14 末 "chiral envelope" 相应译「手征包络」 |
| trivialization | 平凡化 | |
| parameter t_x | 参数 t_x | |
| horizontal section | 水平截面 | |
| space of distributions | 分布空间 | |
| formal completion | 形式完备化 | |
| translation group | 平移群 | |
| equivariant | 等变 | 首现附英文 |
| stress-energy tensor | 应力-能量张量 | 原文 a.k.a. |
| conformal vertex algebra | 共形顶点代数 | |
| vertex operator algebra | 顶点算子代数 | |
| quasi-conformal vertex algebra | 拟共形顶点代数 | |
| coordinate disc | 坐标圆盘 | |
| abstract nonsense | 抽象废话 | 保留引号内的戏称 |
| alembic | 蒸馏器 | |
| super curve | 超曲线 | |
| quasi-classical object | 准经典对象 | |
| spectral decomposition | 谱分解 | |
| local system | 局部系统 | |
| punctured formal disc | 去心形式圆盘 | |
| lattice Heisenberg algebra | 格 Heisenberg 代数 | |
| critical level | 临界级 | |
| geometric automorphic forms | 几何自守形式 | |
| étale localization | étale 局部化 | |
| geometric class field theory | — | 本块未出现 |

## 四、与源文的不一致 / 存疑点

1. **块首不加 `\section`**：任务书模板说「块首是节标题时用 `\section*{}`」，但 00-01 已用 `\frontchapter{导言}{intro}` 开篇，且 STYLE_GUIDE §3.4 明确 00-01/00-02 之间不设节标题、块首直接接源文。本块属导言续块（`chunks_plan.json` 中 `first:false, sec_first:true`），故直接从 `% [p.8]` + `\bdhead{0.14.}` 起，未写 `\section`。
2. **𝒢r 的写法**：`\mathcal{Gr}` 实测渲染为「𝒢∇」，故全块统一 `\mathcal{G}r`（渲染为 𝒢r，与书中花体一致）。
3. **西里尔字母**：工程主字体（fandol/Latin Modern）不含西里尔字形，实测产生 19 条 `Missing character`。脚注 8、9、10 的俄文原文与正文 0.16 的 задопасовый волъ 一律包在 `{\fontspec{Times New Roman}\itshape …}` 中，编译后 `Missing character` 计数为 0。俄文均照 page 图逐字抄录（文本层转写乱码，未采用）。
4. 源文 0.16 "the mode of the output might resemble though zadopasovyj vol's features" 中的 though 疑为 through 之误；译文按「其输出的路数也许让人觉得与……的特征颇为相似」处理，未擅改原文语义，保留 `\bdhead` 段落位置。
5. 源文 p.9 末 "in a way compatible with the étale localization" 句末无标点（原文如此），译文补句号。
6. 人名拼写照原文：J. Wiennfield（疑为 Wittenfeld）、J. Lepowski、Arlene O'Sean、Dottie Phares、Richard Lloyd、Sasha Belavin 均保留。
7. "Kac-Moody Lie algebra" 译「Kac-Moody 李代数」，后文 "Kac-Moody algebra" 译「Kac-Moody 代数」，忠实保留原文用词差异。
8. "（各种版本的）"、"（扭）"、"（弱）"、"（高阶）"、"（拓扑）"等括注均照原文保留。
9. "Heisenberg 代数" 保留 Heisenberg（术语表固定不译清单），未译作「海森堡」。
10. 0.15 中 "Z-graded vertex algebra" 的 Z 用 `$\mathbb{Z}$`，源文为空心 Z。

## 五、图表

本块无插图、无交换图，未使用 tikzcd，也无 `% DIAGRAM-MISSING`。

## 六、自检

- `\srcnum` 计数：0（= 任务书指标 0）；`\bdhead` 7 处（0.14–0.20）
- 页标记：`% [p.8]` `% [p.9]` `% [p.10]`，共 3 个，覆盖任务书 p.8–p.10
- 反斜杠：全部单写（无 `\\` + 字母的情形）；文件内无 Markdown 围栏（``` 计数 0）
- 配平：花括号差 0；`$` 计数 244（偶数，配平）；无 `\begin`/`\end`（本块无环境）
- 禁用命令扫描：`\newcommand`、`\def`、`\renewcommand`、`\usepackage`、`\documentclass`、`\label{`、`\ref{`、`\cite{`、`\section`、`\chapter` 均为 0
- 脚注：6 条（5、6、7 中文；8、9、10 俄文原文 + 中文）
- 编译：`源码/_check0002/check.tex`（`\input{../preamble}` + `\input{../chapters/00-01}` + `\input{../chapters/00-02}`）用 xelatex 两遍，exit 0，8 页，0 错误，0 `Missing character`，0 Overfull box
- 目视：`latex_look` 渲染核对 PDF 第 6–8 页（对应印刷页 8–10）——花体 𝒢r、$A^\ell$ 上下标、$G(\mathbb{C}((t)))/G(\mathbb{C}[[t]])$、脚注 8/9/10 的西里尔文字、页眉「导言／手征代数」均正常；p.10 末为章末自然结束（其后约 1/2 空白），无排版异常
- **另注（与本块无关）**：全库 `main.tex` 当前无法完整编译——`chapters/01-04.tex` 第 122 行有数学模式错误（`! Missing $ inserted`，`\bigotimes_{AI}\bigotimes_I M_i$` 处多写或多漏 `$`），导致 pdf 在 22 页处停下。该文件属 01-04 块，本块未改动；本块的验证是绕开它用独立 `check.tex` 完成的。
