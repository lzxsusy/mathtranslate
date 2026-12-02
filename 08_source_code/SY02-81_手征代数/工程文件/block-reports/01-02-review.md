# 校订报告 01-02（第 1 章 §1.2–§1.3 开头）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.18–26（PDF p.020–p.028）；源文 `bd_src/chunks_v2/01-02.txt`（449 行）
- 译稿：`源码/chapters/01-02.tex`（221 行；`\section{补充}` 起，至 p.26 “注意 $\mathcal{P}^{*!}_{I,\cdot}=\mathcal{P}^*_I$，$\mathcal{P}^{*!}_{\cdot,J}=\mathcal{P}^!_J$。” 止）
- 对照材料：`bd_src/pages/p020.png`–`p028.png`（含局部放大）；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`

## 结论

**通过（已修 10 处：P1 1 处，P2 9 处）。** 逐段、逐式对照页面图核对：23 个编号段落（1.2.1–1.2.18、1.3.1–1.3.5）与 19 个无编号小节全部对应，编号与源文逐一相符；11 个 `\tag` 编号与源文一致。未发现漏译、编号错、术语错、指代错、量词方向错。唯一的 P1 是 1.3.5 中 $\mathcal{P}^!$ 的下标（∅ 应为单点集 ·）。修改后编译通过：6 页，0 缺字，无 Overfull/Underfull。

## P1 修改清单（1 处）

### P1-1　原书 p.25（PDF p.027）　1.3.5：$\mathcal{P}^!$ 的变元下标写作空集 ∅，应为单点集 ·

- 原文：
```
It will be convenient to write the variables for P^!_I in reverse order, i.e., as
P^!_I(M, {L_i}) so that P^!_{\cdot}(M, L) = Hom_M(M, L).
```
- 原译（行 209）：
```
使得 $\mathcal{P}^!_\emptyset(M,L)=\operatorname{Hom}_{\mathcal{M}}(M,L)$。
```
- 改后（行 209）：
```
使得 $\mathcal{P}^!_{\cdot}(M,L)=\operatorname{Hom}_{\mathcal{M}}(M,L)$。
```
- 依据与验证：原文下标是居中点「·」（单点集），不是 ∅。本块一贯以 · 记单点集（1.2.1 的 $\tilde I:=I\sqcup\cdot$、1.2.16 的 $J_\cdot:=J\cap\pi^{-1}(\cdot)$），且块末 p.26 自身即写作 $\mathcal{P}^{*!}_{I,\cdot}=\mathcal{P}^*_I$、$\mathcal{P}^{*!}_{\cdot,J}=\mathcal{P}^!_J$。写成 $\mathcal{P}^!_\emptyset$ 会把 Hom 误标成 0 元运算。改后渲染为 $\mathcal{P}^!_{\cdot}(M,L)=\operatorname{Hom}_{\mathcal{M}}(M,L)$，与底本一致。

## P2 修改（9 处）

### 排版体例（7 处）：紧跟 `\srcnum` 的引导词改用行内加粗

`preamble.tex:159` 的 `\bdhead` 定义含 `\par\medskip`，紧跟 `\srcnum` 使用时会把编号与引导词拆成两段、编号独占一行（改前渲染实测：p.6 上 “1.3.2.” 单独成行，“命题.” 另起一段）。兄弟块 01-01、01-03、03-04、03-08 对同种情形均改用行内 `\textbf{…}\hspace{0.5em}`，本块照此统一，未动 preamble。

| 行 | 编号 | 改前 | 改后 |
|---|---|---|---|
| 25 | 1.2.3 | `\bdhead{例.}` | `\textbf{例.}\hspace{0.5em}` |
| 110 | 1.2.10 | `\bdhead{例.}` | `\textbf{例.}\hspace{0.5em}` |
| 124 | 1.2.12 | `\bdhead{例.}` | `\textbf{例.}\hspace{0.5em}` |
| 143 | 1.2.15 | `\bdhead{例.}` | `\textbf{例.}\hspace{0.5em}` |
| 162 | 1.2.18 | `\bdhead{例.}` | `\textbf{例.}\hspace{0.5em}` |
| 194 | 1.3.2 | `\bdhead{命题.}` | `\textbf{命题.}\hspace{0.5em}` |
| 200 | 1.3.3 | `\bdhead{推论.}` | `\textbf{推论.}\hspace{0.5em}` |

改后 1.3.2 渲染为 “**1.3.2. 命题.** (i) 设 $V$ 是非零向量空间。…”，与底本 run-in 体例一致。其余独立成段的 `\bdhead`（1.2.2 例、1.2.4 例、1.2.5 注/定义、1.2.6 引理、1.2.8 例/注、1.2.11 注、1.2.13 例、变体、1.2.14 引理、1.3.2 证明）保持不动。

### 造句（2 处）

| # | 页码 | 原文 | 原译 | 改后 |
|---|---|---|---|---|
| 1 | p.19 1.2.3（行 25） | This is a right $R$-module in the obvious way | 这是一个以显然方式成为右 $R$-模的对象 | 它以显然方式成为一个右 $R$-模 |
| 2 | p.22 1.2.11（行 112） | together with an identification of $\mathcal{A}$ with a full pseudo-tensor subcategory of $\mathcal{C}$ and $\mathcal{P}$ with a full subcategory of $\mathcal{C}$ | 连同 $\mathcal{A}$ 与 $\mathcal{C}$ 的一个满伪张量子范畴的等同、以及 $\mathcal{P}$ 与 $\mathcal{C}$ 的一个满子范畴的等同 | 连同把 $\mathcal{A}$ 与 $\mathcal{C}$ 的一个满伪张量子范畴等同、把 $\mathcal{P}$ 与 $\mathcal{C}$ 的一个满子范畴等同 |

## 遗留疑点（3 处，均照录未改）

1. **原书笔误 $R^{\otimes I\setminus\{i\}}$**（p.21，1.2.9）。上下文下标皆为 $i_0$（“$\mathcal{B}$ 是增广 $k$-operad … $h_{I,i_0}:\mathcal{B}_I\otimes_R\mathcal{B}_0\to\mathcal{B}_{I\setminus\{i_0\}}$，$i_0\in I$”），此处应为 $R^{\otimes I\setminus\{i_0\}}$。放大 p023 确认底本确印作 $I\setminus\{i\}$（无下标 0），译文照录，未擅改。
2. **$\mathcal{B}_0$ 与 $\mathcal{B}_\emptyset$**（p.21，1.2.9）。底本作 $\mathcal{B}_0$，译文规范化为 $\mathcal{B}_\emptyset$（与 1.2.6 的 $h=\mathcal{P}_\emptyset$、1.2.4 的 $\otimes_\emptyset=\mathbf{1}$ 写法一致），二者同义；若要求与底本字形严格一致，可全书统一回 0，属体例取舍。
3. **1.2.17 的 $a_I(\varphi)$**（p.23）。底本作 “acts as $h_I(a_I(\varphi))(\ell_i)\in\operatorname{End}M$”，其中 $a_I$ 底本亦未定义（疑为 $a=(\ell_i)$ 或 $\alpha_I$ 之误），无旁证可正，译文照录。

## 覆盖率

- 编号段落：**23/23**（1.2.1–1.2.18、1.3.1–1.3.5；`\srcnum` 计数 23，与源文一致）。
- 无编号小节：**19/19**——例 9（1.2.2、1.2.3、1.2.4、1.2.8、1.2.10、1.2.12、1.2.13、1.2.15、1.2.18）、注 3（1.2.5、1.2.8、1.2.11）、定义 1（1.2.5）、引理 2（1.2.6、1.2.14）、变体 1（1.2.13 后）、命题 1 + 证明 1（1.3.2）、推论 1（1.3.3）。
- 页标记：**9/9**（`% [p.18]`–`% [p.26]`，位置与底本分页一致）。
- 带号公式：**11/11**——(1.2.1.1)、(1.2.2.1)、(1.2.5.1)、(1.2.5.2)、(1.2.7.1)、(1.2.7.2)、(1.2.9.1)、(1.2.16.1)、(1.2.17.1)、(1.2.18.1)、(1.3.5.1)。
- 脚注：本块 1 个（1.2.18 的 6 号注，p.24）；p.18 页脚的 4、5 号注属上一块 1.1 的 Notation 段，01-01 已用 `\footnotemark`/`\footnotetext` 处理，本块未重复。

## 核对记录

- **公式**：对照 p020–p028 逐符号核对——1.2.1.1 的 $\kappa_J(\varepsilon)$ 与 $\mathcal{P}_{J\sqcup I}(\{A_j,L_i\},M)$；1.2.2.1 的复合元素与 $\kappa^{-1}$；1.2.5.1、1.2.5.2 及 (i)(ii) 四条相容式（含 $h_{J,j_0}(\varphi(\psi_i),a)=\varphi(\psi_{i'},h_{J_{i_0},j_0}(\psi_{i_0},a))$、$h_{J,j_0}(\varphi(\psi_i),a)=h_{I,i_0}(\varphi,\psi_{i_0}(a))(\psi_{i'})$）；1.2.7.1、1.2.7.2 与 $h_n$ 迭代式；1.2.9 的 $R^{\otimes I}\otimes_R k=R^{\otimes I\setminus\{i_0\}}\otimes(R\otimes_R k)\xrightarrow{\sim}R^{\otimes I\setminus\{i_0\}}$、$h^*$、$h^!$ 结构态射与 $\mathcal{B}^{R\wedge}=\mathcal{P}^{*\wedge}(R)=\mathcal{P}^{!\wedge}(R)$；1.2.12 (ii) 的 $\Sigma^m_I=\Sigma_{I\sqcup\{*\}}$ 及 $\Sigma^m_{\ell I}/\Sigma^m_{r I}$；1.2.16.1 关系式（含外层括号与居中点）、$J_\cdot:=J\cap\pi^{-1}(\cdot)$、$1=(\emptyset,id_\cdot)$；1.2.17.1；1.2.18 的 $L$-相容式与 $\mathcal{P}_{LI}$、$h^L(M):=h(M)^{h(L)}$；1.3.1 的 $Q(I)_{\le S}=Q(S)$、$Q(I)_{\ge S}=\prod_S Q(I_s)$；1.3.2 命题与证明的四个不等式（$|S|+|T|\le|\sup\{S,T\}|+|\inf\{S,T\}|$、$\le|I|+|\inf\{S,T\}|$ 及两个等号条件）；1.3.3 (a)(b)；1.3.4 的 $(\varphi(f),g)=(f,{}^t\varphi(g))$ 与 $\oplus_{X\in\mathcal{M}}F(X)\otimes_k G(X)$；1.3.5.1 与三重复合映射。均与底本一致。
- **术语**：按 `术语表.tsv`——伪张量范畴/伪张量函子/伪张量结构/增广函子/增广 operad/复合张量范畴/包络代数/余单位/导子/含幺/忘却/可表函子/单位元/幺半群。本块新增 `\term` 登记 2 条：transversal→横截、complementary→互补（1.3 开头，行 192），与表内 “complementary quotients 互补商” 相容。首现 “中文（English）” 仅此 2 处及 1.2.11 的 “$\mathcal{A}$-作用（$\mathcal{A}$-action）”，均只出现一次，未重复。
- **编译**：临时目录 `源码/_rev0102`，`_rev0102.tex` = `\input{preamble}` + `\begin{document}\input{chapters/01-02}\end{document}`，xelatex 两遍 exit 0，**6 页**（改前 7 页，7 处 run-in 修正后减少 1 页），`Missing character` = 0，无 Overfull/Underfull，无 `!` 级错误。
- **渲染复核**：p.1（1.2.3 改后句与 run-in、1.2.4 例）、p.2（1.2.5–1.2.7 的公式与 \bdhead 段）、p.6（1.3.2/1.3.3 run-in、1.3.5 的 $\mathcal{P}^!_{\cdot}$、块末）。编号与引导词同行，公式下标、括号层级正确。
- **未改而核可**：`\mathrm{Maps}` 对底本花体 $\mathcal{M}aps$（1.2.5 定义；字形差异，非错误）；1.2.5 (ii) 底本简写 $a_0,a_1$ 译作 $a_{i_0},a_{i_1}$（消歧，与同段定义一致）；1.2.3 的 $\varepsilon\in\mathcal{P}^{*\mathcal{B}}_{\tilde I}(\{L_i,X\},M)$ 较底本 $P^{*\mathcal{B}}_{\tilde I}$ 多出 $^{\mathcal{B}}$ 上标（与 1.2.9 记法统一，无害）；1.2.1 的 “inner P object” 译 “内蕴 $\mathcal{P}$-对象”、1.2.3 的 “inner Hom” 译 “内蕴 Hom”（表内无此二条，译法自洽）。

01-02 校订完成，P1 修 1 处，遗留 3 处
