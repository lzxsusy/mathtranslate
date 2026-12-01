# ch02b 块交付报告

## 1. 范围与产物

- 底本范围：原书 pp.38–46（PDF 50–58），第 2 章 §2.4 仿射 Kac–Moody 代数及其顶点代数、
  §2.5 Virasoro 顶点代数、§2.6 文献注记。
- 另按 Lead 指示（m00493）补写 **p.38 顶部、§2.4 之前的 2.3.13 注及其后一段**（书页上属
  §2.3，ch02a 未覆盖）。排在 `chunks/ch02b.tex` 首端、`\section{仿射 Kac--Moody…}` 之前，
  编号照原书 `\para{2.3.13}{注}`，拼接后位置与原书一致。**ch02a 不必再补，否则重复。**
- 产物：`源码/chunks/ch02b.tex`（505 行）。**不含 `\chapter`**（章标题由 ch02a 建），
  文件首行 `\setcounter{section}{3}` 把节计数器拨到 3，使本节从 §2.4 起编号
  （main.tex 中 ch02a 结束处该计数器本已为 3，故此为幂等操作，只影响单块编译）。
- 覆盖核查：逐段对照 `ch_blocks/ch02b.txt`（443 行）与页面图 p-050…p-058，编号段落
  2.3.13、2.4.1–2.4.7、2.5.1–2.5.10、§2.6 全在，无缺段；断言（引理/定理/证明/定义）一条未略。
  §2.5.3 原书确**无**小标题（只有编号与正文），故排为 `\textbf{2.5.3.}` 而不套 `\para` 标题。

## 2. 编译自检

在 `源码/` 下运行 `tools/check_chunk.py ch02b`：

```
error 0 | undefined 0 | missing char 0 | Overfull 0
```

- 实际页数 **8**（`_build/ch02b/check_ch02b.log`：`Output written on ...check_ch02b.pdf
  (8 pages)`）。脚本打印「页数 ?」是因为它的正则要求 `Output written ... (N pages)` 在
  同一行，而本书路径过长使该行被 TeX 折成两行，非编译失败（ch02a 报告同此现象）。
- Overfull 0、Underfull 未报、missing char 0。首轮曾报 missing char 1，系正文里写了
  Unicode 字符 `δ`（lmroman 无此字形），已改为 `$\delta$`。
- 8 页逐页目检（Ghostscript 渲染 PNG；pdftoppm 缺 Adobe-GB1 语言包，中文全丢，不可用于目检）。

## 3. 公式核对（逐条对页面图 p-050…p-058）

编号公式 13 条，全部放大核对（`_build/crop*.py` 裁图 ×3–×6）：

| 编号 | 原书页 | 核对要点 |
|---|---|---|
| (2.4.1) | 39 | 0 → ℂK → ĝ → L𝔤 → 0，两端都是 0 |
| (2.4.2) | 39 | 第二项 −(Res_{t=0} f dg)(A,B)K，**负号、f dg（不是 g df）、(A,B) 的先后** |
| (2.4.3) | 39 | Ind 的上标 ĝ、下标 $\fg[[t]]\oplus\C K$；右端 $U(\widehat{\fg})\otimes_{U(\fg[[t]]\oplus\C K)}\C_k$ |
| (2.4.4) | 40 | ${[J^a_n,J^b_m]=[J^a,J^b]_{n+m}+n(J^a,J^b)\delta_{n,-m}K}$，**系数 n 在第二项** |
| (2.4.5) | 41 | 分母 $(-n_1-1)!\cdots(-n_m-1)!$、微分幂 $-n_i-1$（放大确认，文字层不可辨） |
| (2.4.6) | 41 | 编号在四行推导的**最后一行**；末项 $(J^a,J^b)k\partial_w\delta(z-w)$ |
| (2.5.1) | 42 | $(fg'-f'g)\partial_t-\frac{1}{12}(\Res_{t=0}fg'''dt)C$，**f g'''（三个撇）** |
| (2.5.2) | 42 | $(n-m)L_{n+m}+\frac{n^3-n}{12}\delta_{n,-m}C$ |
| (2.5.3) | 43 | $L_{j_1}\cdots L_{j_m}v_c$，$j_1\le\cdots\le j_m\le-2$ |
| (2.5.4) | 44 | $Y(\omega,z)=\sum_n L^V_nz^{-n-2}$ |
| (2.5.5) | 46 | $S=\frac12\sum_{a=1}^d J_{a,-1}J^a_{-1}v_k$：**下标 $J_{a}$ 与上标 $J^a$ 缩并**（放大 ×4 确认，最易错处） |
| (2.5.6) | 46 | 两侧同除以 $k+h^\vee$：$\frac{1}{k+h^\vee}Y(S,z)=\frac{1}{2(k+h^\vee)}\sum_{a=1}^d :J_a(z)J^a(z):$ |
| (2.5.7) | 46 | $[L_n,J^a_m]=-mJ^a_{n+m}$，**负号与 $-m$（不是 $-n$）** |

无编号但同样逐字核对的显示式：$(\cdot,\cdot)=\frac{1}{2h^\vee}(\cdot,\cdot)_K$（p.39）、
$\widehat{\fg}=(\fg\otimes t^{-1}\C[t^{-1}])\oplus(\fg[[t]]\oplus\C K)$ 与两条 PBW 同构（p.39）、
$A_n\overset{def}{=}A\otimes t^n$、PBW 单项式与 $\deg=-\sum n_i$（p.40）、
$Y(v_k,z)=\mathrm{Id}$、$Y(J^a_{-1}v_k,z)=J^a(z)=\sum J^a_nz^{-n-1}$（p.41）、
$(z-w)^2[J^a(z),J^b(w)]=0$（p.41）、$0\to\CC C\to Vir\to\Der\KK\to0$、$L_n=-t^{n+1}\partial_t$、
$\Res_{t=0}t^{n+1}(m+1)m(m-1)t^{m-2}dt$、$T(z)=\sum L_nz^{-n-2}$（p.42）、
证明 2.5.5 的四行推导（p.43）、$Vir_c=\Ind^{\Vir}_{\Der\OO\oplus\CC C}\C_c$（p.43）、
$Y(L_{-2}v_c,z)\overset{def}{=}T(z)$（p.43）、$Y(L_{j_1}\cdots L_{j_m}v_c,z)=\prod\frac{1}{(-j_i-2)!}:\partial_z^{-j_i-2}T(z):$、
$(z-w)^4[T(z),T(w)]=0$（p.44）、$\omega_\lambda=\frac12b^2_{-1}+\lambda b_{-2}$、$c_\lambda=1-12\lambda^2$、
$\omega_{\lambda,-1}$/$\omega_{\lambda,0}$ 两个积分式（p.45）、
$V_k(\fg)\simeq U(\fg\otimes t^{-1}\C[t^{-1}])v_k$、$J^a(z)$、$J_a(z)$、
$c(k)=\frac{k\cdot\dim\fg}{k+h^\vee}$（p.46，**居中无编号**，按原书排版）。

**Sugawara 构造专项**（Lead 特别要求）：$S$、$c(k)$、(2.5.6)、(2.5.7) 四处均裁图放大到
原文笔画可辨后录入；其中 $c(k)$ 的分母是 $k+h^\vee$ 而非 $k+h$（$h^\vee$ 带上标 $\vee$），
$S$ 的系数 $\frac12$ 与求和上限 $d=\dim\fg$ 一并核对。$h^\vee$ 的定义式
$(\cdot,\cdot)=\frac{1}{2h^\vee}(\cdot,\cdot)_K$ 在 p.39、$c(k)$ 在 p.46，两处归一化因子
互相印证（译注 1 记录此验算）。

## 4. 图

原书两幅无编号示意图用 TikZ 重画（三角形「塔」，每层一个或数个圆点，层内标 PBW 单项式）：

- 原书 p.40：$V_k(\fg)$ 的前三层（顶点 $v_k$；$\{J^a_{-1}v_k\}$；$\{J^a_{-2}v_k\}$、
  $\{J^a_{-1}J^b_{-1}v_k\}$；$\{J^a_{-3}v_k\}$ 加两个 $\cdots$）；
- 原书 p.44：$\Vir_c$ 的前几层（顶点 $v_c$；次数 1 的层为空；$L_{-2}v_c$；$L_{-3}v_c$；
  $L^2_{-2}v_c$ 与 $L_{-4}v_c$）。

**与契约的偏差及理由**：契约写的是 `\begin{figure}[htbp]...\end{figure}`，本块改用
`\begin{center}…tikzpicture…\captionof{figure}{…\srcpage{…}}\end{center}`（`caption` 宏包
已由 preamble 加载，`\captionof` 无需改 preamble）。原因是：$V_k(\fg)$ 图紧接在
`itemize` 之前，用浮动体时 LaTeX 把它推到第 3 页顶部，**把 itemize 从中间劈开**
（首条「真空向量」孤零零留在第 2 页页脚，其余三条在第 3 页），目检确认后改为非浮动。
图号、图注、`\label{fig:2.4}`/`\label{fig:2.5}` 一概保留，只是不再浮动。
另：ch02a 的两幅图**不设** `\caption`（其报告说明「原书无图号，加 caption 会凭空造出图 2.1」），
本块设了 `\caption`。两块的图风格不一致，**待 Lead 统稿定夺**（见交接单 §5）。

## 5. 译注（4 条，均 ≤4 行，带来源）

1. p.39 归一化：$(\cdot,\cdot)_K=2n\Tr_{\C^n}(xy)$ 与 $h^\vee=n$ 代入得
   $(\cdot,\cdot)=\Tr_{\C^n}(xy)$，正是上一段所要求的「定义表示」型。`[译者按（无外部依据）]`
2. p.39 【原文如此】「$\fg$ 的任一其他中心扩张 $\widetilde{\fg}$」应为「$L\fg$ 的中心扩张」。
3. p.43 【原文如此】引理 2.5.4 第二项 $\partial_w\delta_w(z-w)$ 的 $\delta$ 多带下标 $w$，
   同式第三项作 $\delta(z-w)$，故应为 $\partial_w\delta(z-w)$。
4. p.46 分母 $k+h^\vee$ 在 $k=-h^\vee$（临界水平）处为零，故 (2.5.6) 只对 $k\ne-h^\vee$
   有意义；$S$ 本身在该处仍可定义。`[译者按（无外部依据）]`

（只写易错点与直觉，不转述原书正文；每条不超过 4 行。）

## 6. 原文笔误

三条，全部登记于 `ch02b-formula-fixes.tsv`：

| 页 | 位置 | 内容 | 正文处理 |
|---|---|---|---|
| p.38 | §2.4.1 第 3 句 | "Let 𝔤 be a finite-dimensional simple Lie algebra **𝔤** over ℂ" —— 𝔤 重出 | 中文重复自然消失，译文只留一个 𝔤；不加脚注，仅 TSV 备查 |
| p.39 | 泛中心扩张句 | "any other central extension $\widetilde{\fg}$ of **𝔤**" —— 应为 of $L\fg$ | 照排 + `\zhnote{【原文如此】…}` |
| p.43 | 引理 2.5.4 | 第二项 $\partial_w\delta_w(z-w)$ —— 多一个下标 $w$ | 照排 + `\zhnote{【原文如此】…}` |

未擅自「改正」任何公式：三处均按页面图原样录入。

## 7. 术语

本块涉及新术语 **18** 条（*按 Lead 指令未写入 `工程文件/work/glossary.tsv`，只在此列出，
待统稿统一追加*）：

vacuum representation 真空表示｜universal central extension 泛中心扩张｜
canonically normalized 规范归一化｜invariant bilinear form 不变双线性型｜
Killing form Killing 型｜adjoint representation 伴随表示｜
defining representation 定义表示｜dual basis 对偶基｜maximal root 最大根｜
cocycle 上闭链｜two-cocycle 2-上闭链｜PBW basis PBW 基｜
lexicographically ordered 字典序排列｜homogeneous component 齐次分量｜
Euler vector field 欧拉向量场｜semi-direct product 半直积｜
induced representation 诱导表示｜exterior infinitesimal automorphism 外无穷小自同构。

正文中加了 `\term`（全书首现标记）的 3 条：`vacuum representation`（p.39）、
`defining representation`（p.38）、`Segal--Sugawara vector`（p.46）。

**glossary 待修正**：`conformal vertex algebra 共形顶点代数` 原表「首现」记为 ch06a，
实际首现是本块 §2.5.8（原书 p.44 定义 2.5.8）。本块未加 `\term`（遵 Lead「勿改 glossary」
且避免与既定首现块冲突），请统稿时把首现改到 ch02b。

## 8. 与模板的其他偏差及理由

- **跨章/跨块引用写纯文本编号**（§1.4、§2.3.9、§2.3.11、§3.4.5、§3.4.8、§6.4.9、
  §19.6.3、§A.4、命题 4.2.2、推论 16.4.7、定理 2.3.11、引理 2.3.4、引理 3.4.5 等）：
  `\ref` 到未纳入本次编译的块会触发 undefined，违反交稿门槛。本块**无一处** `\ref` 指向块外，
  故 undefined 0。节内引用用 `\eqref`（如 `\eqref{eq:2.5.2}`）。合书时可统一替换。
- **§2.5.3 无标题**：原书此处只有编号 "2.5.3." 与正文，故用 `\textbf{2.5.3.}`，
  不套 `\para`（`\para` 会强行造出小标题）。
- **$D$ 与 $\DD$**：原书 p.42 的圆盘写作斜体 $D=\Spec\C[[t]]$，而 D-模用花体 $\DD$；
  本块严格区分（`$D$` vs `$\DD$`），勿混。

## 9. 遗留

- 无未译内容；无 TODO。
- 建议统稿时：① 把跨章纯文本编号换成 `\ref`/`\eqref`；② 统一 ch02a/ch02b 的图风格；
  ③ 追加上述 18 条术语并修正 conformal vertex algebra 的首现块号；
  ④ ~~补写 p.38 顶部 2.3.13~~ —— **已完成**（见 §1 与交接单 §2），ch02a 勿重复补写。
