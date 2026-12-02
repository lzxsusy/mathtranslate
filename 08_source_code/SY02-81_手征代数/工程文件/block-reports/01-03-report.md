# 块 01-03 译稿报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/01-03.txt`（850 行 / 24 125 字节；PDF p.28–36 / 印刷页 p.26–34）
- 输出：`源码/chapters/01-03.tex`（372 行 / 32 973 字节；首行 `% [p.26]` + `\srcnum{1.3.6.}`，末行止于 1.4.3 EXAMPLE 末句「…与作用 $a\mapsto a_{M_{j_0}}\otimes(\bigotimes\id_{M_j})_{j\neq j_0}$ 一致。」）
- 指标：编号段落 18 个（`\srcnum` 实测 18：1.3.6–1.3.20、1.4.1–1.4.3，连续无缺）；页标记 9 个（`% [p.26]` … `% [p.34]`，逐页全覆盖）
- 中文字数：3408（仅计 CJK 汉字；含中文标点 3901）
- 块首写法：直接从 `\srcnum{1.3.6.}` 起，未补 `\section`；唯一的节标题是正文中出现的 1.4 节，写作 `\section{复合几何初步}`（编号自动接续；试编译模拟 chapter=1 / section=3 时输出「1.4 复合几何初步」）
- 编译状态：经 `latex_look`（xelatex，2 遍）实测 8 页，无 Overfull/Underfull，无 `\small invalid in math mode` 等警告

## 一、段落清单（源文 → 译文，逐段对应，无合并无省略）

| 源文位置 | 内容 | 译文 |
|---|---|---|
| p.26 | 1.3.6 自然映射 $\langle\ \rangle^{I}_{S,T}$、(1.3.6.1)、延拓到 $H\twoheadrightarrow S$、$G\twoheadrightarrow T$ 的一族映射 | `\srcnum{1.3.6.}` + 2 个行间公式 |
| p.26 | 1.3.7 DEFINITION「复合伪张量结构」+ (i)(ii) 相容性图 + (iii)(iv) 单位公理 + 「复合伪张量范畴」命名段 | `\srcnum{1.3.7.}` + `\bditem{i}`–`\bditem{iv}` + 2 个 tikzcd |
| p.27 | 1.3.8 REMARKS (i) 对偶性；(ii) 任一通常张量结构给出复合伪张量结构 | `\srcnum{1.3.8.}` + (i) 同段 + `\bditem{ii}` |
| p.27 | 1.3.9 复合伪张量函子 $\tau^{*!}$ + 交图 | `\srcnum{1.3.9.}` + tikzcd |
| p.27 | 1.3.10 增广复合伪张量范畴、$\pi_T^{-1}(t_0)=\{i_0\}$、相容性图与上水平映射 $h_{I^0_{s_0,i_0}}$ | `\srcnum{1.3.10.}` + tikzcd + 1 段 |
| p.27 | 「!-增广函子相容性对偶地写出」+「augmented compound pseudo-tensor category」+ 1.1.7 的 $k$-线性版本 | 2 段 |
| p.27 | 1.3.11 Duality：$h^{!}$ 可表、$M^\circ:=\mathcal{H}om_{\mathcal{M}^*}(M,\mathbf{1})$ | `\srcnum{1.3.11.}` |
| p.28 | LEMMA 函子 $\mathcal{M}^\circ\to\mathcal{M}$ 的典范伪张量延拓 (1.3.11.1) + Proof（$I^1,I^2,J,\tilde I$ 的构造 + 三步合成） | `\bdhead{引理.}` + `(1.3.11.1)` + `\bdhead{证明.}` + `\qed` |
| p.28 | REMARK 与 (1.3.11.3) $h(M^\circ)\to h^{!}(M)$ | `\bdhead{注.}` + `(1.3.11.3)` |
| p.28 | 1.3.12 ! 伪张量结构可表、(1.3.12.1) 复合张量积映射、$\otimes^{I}_{S,T}$ 的定义式、图 (i) | `\srcnum{1.3.12.}` + `(1.3.12.1)` + tikzcd |
| p.29 | 「(the horizontal arrows are composition maps)」+ 图 (ii) + 右竖/下水平箭头的说明 | 1 段 + tikzcd + 1 段 |
| p.29 | 1.3.13 二元复合张量积 $\otimes_{i_1,i_2}$ 全式 | `\srcnum{1.3.13.}` + 2 个行间公式 |
| p.29 | 1.3.14 复合张量范畴、$k$-线性情形下「阿贝尔」的定义、复合张量函子 $\tau^{*!}$ | `\srcnum{1.3.14.}` + 3 段 |
| p.29 | REMARK 超对象/分次超对象/DG 超对象 | `\bdhead{注.}` |
| p.29 | 1.3.15 图 (ii) 右竖箭头是同构 ⇒ $\otimes^{I}_{S,T}$ 由二元情形决定 | `\srcnum{1.3.15.}` 首段 |
| p.30 | 1.3.15 续：函子性、交换性 $\otimes^{I_1,I_2}_{i_1,i_2}=\otimes^{I_2,I_1}_{i_2,i_1}$、结合性（$i^1_2\neq i^3_2$ 与 $i^1_2=i^3_2=i_2$ 两种情形） | 2 个行间公式（各两行，第二行以 $\in P^*_{I_1\vee I_2\vee I_3}(\cdots)$ 起） |
| p.30 | 「容易验证…等价于复合张量结构」+ REMARK（$\mathcal{M}^{!}$ 在 $\mathcal{M}^{*}$ 上的作用） | 1 段 + `\bdhead{注.}` + 行间公式 |
| p.30 | 1.3.16 单位对象、$\End\mathbf{1}\times P^{*}_{I}(\{L_i\},M)\to\cdots$、$F=\End\mathbf{1}$ 的作用、增广复合张量范畴 | `\srcnum{1.3.16.}` + 2 个行间公式 + 2 段 |
| p.30 | 1.3.17 强单位对象 $P^{*}_{\tilde I}(\{L_i,\mathbf{1}\},M)=0$ | `\srcnum{1.3.17.}` |
| p.31 | 1.3.18 复合 operad、严格 $R$-operad $\mathcal{B}^{*!}$、(1.3.18.1)、图 (1.3.18.2) | `\srcnum{1.3.18.}` + `(1.3.18.1)` + tikzcd |
| p.31 | (1.3.18.3) $P^{*}_{I},P^{!}_{I}$ 的 $\Hom_{\mathrm{mod}R}$ 公式、「! 伪张量结构可表」、(1.3.18.4) 及 $\otimes^{I}_{S,T}$ 的合成定义 | `(1.3.18.3)` + `(1.3.18.4)` + 两行显示公式 |
| p.32 | 「交图 (i)(ii) 的交换性留给读者」+「$\otimes^{!}$ 是张量积当且仅当合成映射是同构」 | 2 段 |
| p.32 | 1.3.19 $*$-增广、$\mathcal{B}^{*}_{0}$、$h^{*}(M)=M\otimes_{R}\mathcal{B}^{*}_0$、$h^{!}(M)=\Hom_{\mathrm{mod}R}(M,\mathcal{B}^{!}_0)$ | `\srcnum{1.3.19.}` |
| p.32 | 1.3.20 EXAMPLE 余交换 Hopf 代数；$\Delta^{I}_{S}$、双模作用、$R^{\otimes I}$ 的等同、$\nu$、$\langle\ \rangle^{I}_{S,T}=\nu^{-1}$、增广性 | `\srcnum{1.3.20.}` + 3 个行间公式 + 2 段 |
| p.32 | `\section` 1.4 Rudiments of compound geometry + 首段（清单） | `\section{复合几何初步}` + 1 段 |
| p.33 | 「后续清单」+ [M]、[KS]、[A] 的出处句 + $\mathcal{M}^{*!}$ 的约定（阿贝尔增广复合张量、$\otimes^{!}$ 简记 $\otimes$、$h$ 无正合性假设） | 3 段 |
| p.33 | 1.4.1 $\mathcal{B}^{*}$ 与 $\mathcal{B}^{!}$ 代数：$\Gamma(M)=\Hom(\mathbf{1},M)$、$\mathcal{B}(\mathcal{M}^*)$、Lie$^*$、$\mathcal{B}^{\wedge}$、幺结合$^*$、$E\otimes^{!}R$ | `\srcnum{1.4.1.}` + 4 段 |
| p.33 | 1.4.2 矩阵代数与非退化 $*$-配对：$E=V\otimes V'$ 的乘法与 $E$-作用、DEFINITION 左非退化 (1.4.2.1)、脚注 7、右/非退化、(1.4.2.2) | `\srcnum{1.4.2.}` + `(1.4.2.1)` + 脚注 + `(1.4.2.2)` |
| p.34 | $h(E)\xrightarrow{\sim}\End V$、单位元 $\id_V$、$V'$ 平坦、$V$ 投射 | 1 段 |
| p.34 | EXERCISE（DG 范畴 $C\mathcal{M}$、对偶 $(L^\circ)^n=(L^{-n})^\circ$、$d_{L^\circ}=-{}^t d_L$、非退化配对） | `\bdhead{练习.}` |
| p.34 | 1.4.3 $\otimes$ 的自然性、(1.4.3.1) $\otimes^{I\twoheadrightarrow J}_{J,I}$ | `\srcnum{1.4.3.}` + `(1.4.3.1)` |
| p.34 | EXAMPLE 一族 $k$-operad $\{\mathcal{B}_j\}$、$L_j$-作用、$h(L_{j_0})$ 作用与 $a\mapsto a_{M_{j_0}}\otimes(\bigotimes\id_{M_j})_{j\neq j_0}$ | `\bdhead{例.}` + 2 段（块尾） |

## 二、新术语（已用译名）

| 原文 | 译名 |
|---|---|
| compound tensor product (map) | 复合张量积（映射） |
| binary compound tensor product | 二元复合张量积 |
| compound tensor category / functor | 复合张量范畴 / 复合张量函子 |
| compound operad | 复合 operad |
| strict $R$-operad | 严格 $R$-operad |
| augmented compound (pseudo-)tensor category | 增广复合（伪）张量范畴 |
| unit object / strong unit object | 单位对象 / 强单位对象 |
| matrix algebra | 矩阵代数 |
| $*$-pairing / transposed pairing | $*$-配对 / 转置配对 |
| left / right non-degenerate | 左 / 右非退化 |
| copies of $I$ | $I$ 的副本 |
| $I$-family of objects | $I$-族对象 |
| $(R^{\otimes S}-R^{\otimes T})$-bimodule | $(R^{\otimes S}-R^{\otimes T})$-双模 |
| compound pseudo-tensor structure | 复合伪张量结构 |

术语表未覆盖的既有译名沿用前块：pseudo-tensor 伪张量、augmentation functor 增广函子、operad 运算元/operad（本块起简称 operad）、abelian 阿贝尔、projective 投射、flat 平坦。

## 三、存疑公式与处理（页码 + 公式号）

1. **1.3.19（p.32）**：源文作 $\mathcal{B}^{*}_{I}\otimes_{R}\mathcal{B}^{*}_{0}\to\mathcal{B}_{I\setminus\{i_0\}}$，第三项上标 $*$ 在底本上确实缺失（p034 高倍放大核对）。按「照录」原则保留缺上标之形，未擅自补齐；若全书统一，建议补为 $\mathcal{B}^{*}_{I\setminus\{i_0\}}$。
2. **1.3.10 图（p.27）**：源文右列两式为 $P^{*}_{I^0/S}(\{L_i\},M_s)$ 与 $P^{!}_{I^0/T^0}(N_t,\{L_i\})$，花括号不全（底本如此），照录。
3. **1.3.7(i) 图下注（p.26）**：源文「the product of composition maps for $I_s\twoheadrightarrow H_s$」，其中 $I_s$（而非 $I_v$）依底本照录。
4. **1.3.18.2 图（p.31）**：底本为三行两列，左列三行两条竖箭头、右列一条跨两行的长箭头，**五条箭头均无文字标签**；本译同样不标（未臆造标签）。其语义可由 1.3.7(i) 的公理补出：左列上箭头为 $\mathrm{id}\otimes\prod_V\langle\ \rangle^{I_v}_{H_v,T_v}$，左列下箭头为 $\langle\ \rangle^{H}_{S,V}\otimes\mathrm{id}$。
5. **1.3.16（p.30）**：$\End\mathbf{1}\times P^{*}_{I}(\{L_i\},M)\to P^{*}_{I}(\{L_i,\mathbf{1}\otimes^{!}L_{i_0}\}_{i\neq i_0},\mathbf{1}\otimes^{!}M)$ 的下标 $i\neq i_0$ 挂在右花括号外，依底本照录。
6. **1.4.2（p.33）**：$\cdot\in P^{*}_{2}(\{E,E\},E)$ 为 $\id_V\otimes\langle\ \rangle\otimes\id_{V'}$ 在 $\otimes^{I}_{S,T}$（$I=\{1,2,3,4\}$，$S=\{2=3\}$，$T=\{1=2,3=4\}$）下的像；$E$-作用用 $\otimes^{\{1\},\{2,3,4\}}_{1,2}$。两处下标已按 p035 页面图逐字核对。

## 四、图表处理

- 全部 7 个交换图（1.3.7 (i)(ii)、1.3.9、1.3.10、1.3.12 (i)(ii)、1.3.18.2）用 `tikzcd` 还原，**无 `% DIAGRAM-MISSING`**。
- 宽图用 `{\small \[ ... \]}` 包裹，三行图 1.3.18.2 另用 `cells={nodes={font=\small}}`（避免 `\small` 进入数学模式引发警告）。
- 11 个带号公式一律 `\begin{equation*}\tag{...}`；未使用 `\label`/`\ref`。

## 五、与体例/前块的不一致（提请统一）

1. **符号 $P$**：本块用斜体 `$P^{*}_{I}$`；`01-02.tex` 全篇用 `\mathcal{P}`（101 处），而 `01-01`（5 处）、`01-04`（63 处）、`01-05`（20 处）与本块一致用斜体 `P`。建议全书统一（底本字形偏重，两种写法都能自圆其说）。**注意 01-02 末行与本块首段同在 p.26，接排处会直接对照出差异。**
2. **紧跟 `\srcnum` 的标题**：`preamble.tex` 的 `\bdhead` 自带 `\par\medskip`，若直接接在 `\srcnum` 后会另起一行、使编号独占一行。本块对「1.3.7 定义」「1.3.8 注」「1.3.11 对偶」「1.3.20 例」「1.4.1」「1.4.2」六处改用 `\textbf{...}\hspace{0.5em}` 行内标题（未改 preamble），其余独立成段的 引理/证明/注/例/练习 仍用 `\bdhead`。
3. **节标题编号**：1.4 用 `\section{复合几何初步}`，编号依赖前块已输出 1.1–1.3 三个 `\section`；单独试编译（chapter=1、section=3）验证输出为「1.4 复合几何初步」。
