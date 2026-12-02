# 校订报告 02-01（第 2 章 §2.1 前半，原书 p.53–61）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.53–p.61（PDF p.055–p.063 上半页）；源文 `bd_src/chunks_v2/02-01.txt`（462 行）
- 译稿：`源码/chapters/02-01.tex`（228 行；`\chapter{D-概形的几何}` 起，至 p.61 “特殊情形见 2.1.7 与 2.1.8 中的例 (iii)。” 止）
- 对照材料：`bd_src/pages/p055.png`–`p063.png`（含 3 倍局部放大，用于 2.1.2.3/2.1.2.4/2.1.3.1 的上下标）；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`
- 块边界说明：源块止于 2.1.10 末（p.61 页首两式），2.1.11“拟诱导 D-模”起属 `02-02.tex`，其首行亦标 `% [p.61]`，衔接正确，**不是漏译**。

## 结论

**已修 7 处：P1 1 处，P2 6 处。** 逐段、逐式对照页面图核对：10 个编号段落（2.1.1–2.1.10）、14 个无编号小节、14 条带号公式、9 个页标记、14 条脚注全部与源文对应，编号无一处错位；未发现漏段、术语张冠李戴、左右 D-模方向错、量词/正负号错、指代错。唯一的 P1 是公式 (2.1.2.3) 漏掉导出张量积的上标 $L$——它与 (2.1.2.4) 的差别正是“$L_i\in D\mathcal{M}^\ell$（复形，需导出张量）”与“$L_i\in\mathcal{M}^\ell$（模，普通张量）”之别。改后用临时包装（`\input{preamble}` + `\input{chapters/02-01}`）xelatex 编译通过：**7 页，`Missing character` = 0，无 Overfull/Underfull，无 `!` 级错误**。

## P1 修改清单（1 处）

### P1-1　原书 p.55（PDF p.057）　(2.1.2.3)：导出张量积的上标 $L$ 被漏掉

- 原文（源文 02-01.txt 第 134–137 行；页面图 p057 放大 3 倍确认）：
```
For Li ∈DMℓ(X) one has a canonical isomorphism
(2.1.2.3)        ⊗^L Li = ∆(I)!(⊠Li).
In particular, for Li ∈Mℓ(X) one has
(2.1.2.4)        ⊗Li = ∆(I)∗(⊠Li).
```
- 原译（行 70）：
```
\bigotimes L_i = \Delta^{(I)!}(\boxtimes L_i).
```
- 改后（行 70）：
```
\overset{L}{\otimes}L_i = \Delta^{(I)!}(\boxtimes L_i).
```
- 依据与验证：底本 (2.1.2.3) 的 $\otimes$ 上方印有 $L$（导出张量积），(2.1.2.4) 上方没有。这不是排版噪声：正文前提不同——(2.1.2.3) 的 $L_i$ 属于 $D\mathcal{M}^\ell(X)$（导出范畴中的对象，须取导出张量），(2.1.2.4) 的 $L_i$ 属于 $\mathcal{M}^\ell(X)$（模，普通张量足够）。原译两式都作 `\bigotimes`，把这个区别抹掉了。改用 `\overset{L}{\otimes}` 与全书既有写法一致（`01-05.tex:35`、本块 `02-01.tex:149` 的 $M\overset{L}{\otimes}_{D_X}\mathcal{O}_X$、`04-07.tex:73`）。改后渲染为 $\overset{L}{\otimes}L_i=\Delta^{(I)!}(\boxtimes L_i)$，与底本一致。

## P2 修改（6 处）

| # | 位置 | 原文 | 原译 | 改后 | 理由 |
|---|---|---|---|---|---|
| 1 | 行 74（p.55，(2.1.2.4)） | $\otimes L_i$（**普通**张量） | `\bigotimes L_i` | `\otimes L_i` | 与 (2.1.2.3) 的导出张量积相区分，字形随底本（两式并排时差别必须可见） |
| 2 | 行 149（p.58，2.1.7） | $X_{\mathrm{Zar}}$ 或 $X_{\text{ét}}$ | `X_{\mathrm{\text{\text{é}t}}}` | `X_{\acute{e}t}` | `\text` 套在 `\mathrm` 里是脚本残留；与全书 étale 记号（`03-*.tex`、`04-*.tex` 均用 `X_{\acute{e}t}`）统一 |
| 3 | 行 15（p.53） | we **will not use** the theory of holonomic D-modules | 并不需要 | 不会用到 | 语义：原文是“不会用到”，不是“不需要” |
| 4 | 行 23（p.53，2.1.1） | sheaves of $\mathcal D_X$-modules quasi-coherent as $\mathcal O_X$-modules | 其作为 $\mathcal O_X$-模**拟凝聚** | 其作为 $\OO_X$-模**为拟凝聚** | “模拟凝聚”断词歧义，读起来像“模拟/凝聚” |
| 5 | 行 192（p.60，例 (i)） | $E$ supported **(set-theoretically)** on $X$ | （作为集合） | （在集合论意义下） | 术语 set-theoretically 的通行译法，且“作为集合”易被读成“作为集合对象” |
| 6 | 行 177（p.61，2.1.8） | where $\mathrm{Diff}$ is the vector space of all differential operators, is an isomorphism | 其中 $\mathcal D\mathrm{iff}$ 是所有微分算子构成的向量空间，**是同构** | …，**这个映射是同构** | 原译“，是同构”主语悬空，读者需回头找“映射”；补出主语 |

## 遗留疑点（3 处，均照录未改）

1. **完备化记号**（原书 p.57，2.1.5 例，译文行 126）。底本作 “the formal completion $\mathfrak O_x$ of the local ring $\mathcal O_x$”，两处字形不同；译文写作 $\hat{\OO}_x$ 与 $\OO_x$。后者数学上更清楚（也点明了“完备化”），但与底本字形不同；若要求逐字形对齐，可改回花体。
2. **$\mathrm{Diff}$ 与 $\mathcal D\mathrm{iff}$ 不分**（原书 p.61，2.1.8，译文行 175、177）。底本 (2.1.8.2) 的右侧用 **roman** $\mathrm{Diff}(B,C)$（“所有微分算子构成的向量空间”），而范畴用 **script** $\mathcal D\mathrm{iff}(X)$；译文一律作 $\mathcal D\mathrm{iff}$，同一符号兼指向量空间与范畴。同段内读者可从上下文区分，故未擅改；若要严格区分须全块乃至全书统一，交 Lead 决定。
3. **引理 (i)(ii) 的排版**（原书 p.60，译文行 138–139）。底本 (ii) 另起一行、**不缩进**（段内换行）；译文 run-in 成一段。属排版取舍，与内容无关。

> 另注（不属本块、不影响编译）：`% [p.61]` 在本块末（行 218）与 `02-02.tex` 首行各出现一次——块切分所致，注释重复，合排无副作用；是否在 02-01 末尾去掉，交 Lead 统一处理。

## 覆盖率

- 编号段落：**10/10**（2.1.1–2.1.10；`\srcnum` 计数 10，与源文逐一相符）。
- 无编号小节：**14/14** ——
  注 5（行 95 的 2.1.3 后注、行 103 的 2.1.4 后注、行 118 的 Cohen–Macaulay 反例注、行 190 的 $B_{\mathcal D}$ 双模注、行 213 的朴素拟同构注）、
  命题 1（行 109）、
  证明 4（行 114 第一个证明、行 116 第二个证明、行 141 引理的证明、行 164 引理的证明）、
  例 2（行 126 的仿射曲线例、行 192 的 EXAMPLES (i)(ii)(iii)）、
  引理 2（行 138、行 162）。
  合计 5+1+4+2+2 = **14**，与源文 14 个 “Remark. / Proposition. / First proof. / Second proof. / Example. / Examples. / Lemma. / Proof.” 段落一一对应。
- 带号公式：**14/14** —— (2.1.1.1)、(2.1.2.1)、(2.1.2.2)、(2.1.2.3)、(2.1.2.4)、(2.1.3.1)、(2.1.3.2)、(2.1.8.1)、(2.1.8.2)、(2.1.8.3)、(2.1.9.1)、(2.1.10.1)、(2.1.10.2)、(2.1.10.3)。
- 页标记：**9/9**（`% [p.53]`–`% [p.61]`，行 14/24/51/90/113/131/159/189/218，位置与底本分页一致，含 p.58 断在 “$h(M)$ 中的类。” 之后、p.61 断在 “对态射” 之后两处句中分页）。
- 脚注：**14/14** —— 题词 † 用 `\footnotemark`/`\footnotetext`（行 8/10），编号 1–13 用 `\footnote`（13 处），与底本 p.55–p.62 的 13 条编号脚注逐条对应。

## 核对记录

- **公式**（逐条对照 p055–p063，必要时 3 倍放大）：
  (2.1.1.1) $D\mathcal M^\ell(X)\xrightarrow{\sim}D\mathcal M^r(X)$、$L\mapsto L\omega_X[\dim X]$；
  右 D-模张量 $\mathcal O_X$ 的作用 $(m\otimes\ell)\tau=m\tau\otimes\ell-m\otimes\tau\ell$；$\nu\tau=-\mathrm{Lie}_\tau(\nu)$，$\nu\in\omega_X$；逆等价 $M\mapsto M^\ell:=M\otimes\omega_X^{-1}$；
  (2.1.2.1) 双向箭头 $f_*$ / $f^!$ 的方向（$f_*\dashv f^!$，与 2.1.3 的“$i_*$ 与 $i^!$ 互逆等价”自洽）；
  (2.1.2.2) 三层图：上排 $Rf^!$、中排 $f^!$、下排 $Lf^*$ 均自右向左；竖箭头 $\uparrow o^r$（两列）与 $\downarrow o^\ell$（两列）；交换性条件 $(Lf^*F)\otimes\omega_X[\dim X]=Rf^!(F\otimes\omega_Y[\dim Y])$；
  外张量积 $(\prod f_i)_*(\boxtimes M_i)=\boxtimes(f_{i*}M_i)$、$(\prod f_i)^!(\boxtimes N_i)=\boxtimes(f_i^!N_i)$；脚注 2 的超线同构 $\omega_{\Pi X_i}[\dim\Pi X_i]\xrightarrow{\sim}\boxtimes(\omega_{X_i}[\dim X_i])$；
  (2.1.2.3)/(2.1.2.4)（见 P1/P2-1）；
  (2.1.3.1) $i_*M=i_\cdot(M\otimes_{D_X}i^*D_Y)$（放大确认是 $i^*D_Y$ 而非 $i^!D_Y$）；(2.1.3.2) $i_*(M\otimes i^*L)\xrightarrow{\sim}(i_*M)\otimes L$，及“相应的同构 $M\otimes i^*L\xrightarrow{\sim}i^!((i_*M)\otimes L)$ 把 $m\otimes\ell$ 送到 $(m\otimes 1)\otimes\ell$”；
  2.1.4 $f^\dagger:=f^![-\dim X/Y]$、$f^\dagger:=f^![-d]$ 与命题 $f^\dagger(\mathcal M(Y))\subset\mathcal M(X)$；
  第一个证明 $H^if^!M=0\ (i<-d)$ / $H^if^!M=0\ (i>-d)$ 两侧方向没有颠倒，$i_*f^!M=i_*i^!\pi^*M[n]$；第二个证明 $H^pf_k^!M_{\mathcal O}$、$p\neq-d$ 消没；
  引理 2.1.6 证明中 $M_Y:=i^!(j_*j^*M/M)=(i^*M^\ell)^r$、$j_\cdot j^{\cdot}h(M)=h(j_*j^*M)$、$h(i_*M_Y)=i_\cdot h(M_Y)$（放大确认底本确是 $j^{\cdot}$，非笔误也未误录）；
  2.1.7 $DR(M)^i:=M\otimes_{\OO_X}\Lambda^{-i}\Theta_X$、$h(M)=H^0DR(M)$、$DR(M)=M\overset{L}{\otimes}_{D_X}\OO_X$、$Rf_\cdot DR(M)\xrightarrow{\sim}DR(f_*M)$、$H^\cdot_{DR}=H^\cdot\pi_*M$、$i_\cdot DR(M)\hookrightarrow DR\,i_*(M)$；
  2.1.8 (2.1.8.1)(2.1.8.2)(2.1.8.3)，$b\otimes\partial\mapsto b\partial(1)$、$\psi_b(f)=\psi(bf)$、$(b\otimes n)\otimes\partial\mapsto(b\otimes n)\partial$；2.1.9 (2.1.9.1)；2.1.10 (2.1.10.1)(2.1.10.2)(2.1.10.3) 与 $\mu,\nu$ 的同伦相容性。
- **数学**：左右 D-模的所有左右归属（$\mathcal M^r$ 对应右模、$\mathcal M^\ell$ 对应左模）逐一核对无误；“$f^!$ 关于 $\mathcal M^\ell$ $t$-结构右正合”“$f$ 拟有限则 $f_*$ 左正合、$f$ 仿射则 $f_*$ 关于 $\mathcal M^r$ $t$-结构右正合”的左右搭配与底本一致；$\mathrm{Tor}$、$H^{<0}$、$\mathrm{codim}$ 等量词方向无误。
- **术语**（按 `术语表.tsv`）：D-模、左/右 D-模、D-复形、$\mathcal O$-模、拟凝聚、$t$-结构、张量范畴、单位对象、向量 $D_X$-丛、诱导 D-模、拟诱导、完整的（holonomic）、拟同构、朴素拟同构、同伦 $\OO_X$-平坦、$\mathrm{Tor}$-维数、局部完全交、形式邻域。首现“中文（English）”括注：行 15 完整的（holonomic）（全书首见，符合表的“首现括注”）、行 120 向量 $D_X$-丛（vector $D_X$-bundle）。未见表外硬译。
- **指代**：2.1.1.1、2.1.3、2.1.6、2.1.7、2.1.8（例 (iii)）、2.1.11、2.1.13、2.2.16、2.3.6 等交叉引用编号逐一与原文核对，无因重排错位。
- **编译与渲染**：临时包装 `源码/_chk0201.tex` = `\input{preamble}` + `\begin{document}\input{chapters/02-01}\end{document}`（用后已删，可随时重建），xelatex 单遍 exit 0，**7 页**，日志中 `!`/`Undefined control`/`Missing character`/`Overfull`/`Underfull` 均为 0。渲染复核 p.1（题词、2.1 导言、2.1.1）、p.2（(2.1.1.1)、(2.1.2.1)、(2.1.2.2) 图、(2.1.2.3)、(2.1.2.4)）、p.3（2.1.3 及 (2.1.3.1)(2.1.3.2)、2.1.3 后注、2.1.4）、p.4（命题与两个证明、2.1.5、2.1.6 引理）：改后的 $\overset{L}{\otimes}L_i$、$\otimes L_i$、$X_{\acute{e}t}$、run-in 编号与公式上下标全部正确。
- **未改而核可**：题词按原书英译脚注转译并注明“【原书脚注】”（底本俄文原文为拉丁转写，无法直接对应，处理得当）；`\mathrm{Lie}` 对底本花体 $\mathcal Lie$、`\OO` 对底本 $\mathcal O$（字形差异，非错误）；2.1.5 例中 “rank ≤ 1 的 2×3 矩阵的概形” 与底本 “the scheme of 2×3 matrices of rank ≤ 1” 一致；2.1.10 的注被拆成两段（底本为一段）——仅分段，无内容增删。

02-01 校订完成，P1 修 1 处，遗留 3 处
