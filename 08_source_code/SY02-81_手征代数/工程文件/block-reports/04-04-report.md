# 04-04 块翻译报告

## 一、范围与产出

| 项 | 内容 |
| --- | --- |
| 块号 | 04-04（第 4 章第 4 块） |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\04-04.txt`（491 行，23984 字节，UTF-8） |
| 原书页 | 印刷页 p.293–p.300（PDF p.295–p.302），共 8 页 |
| 块首行 | `4.1.17. Perfect DG algebras. As above, let F be a commutativ` |
| 块尾行 | `n, P) (see (4.2.3.1)), etc.` |
| 译文 | `源码/chapters/04-04.tex`（229 行，26558 字节） |
| 内容 | 4.1「炊具」末两小节（4.1.17 完美 DG 代数、4.1.18 完美 BV 代数）+ 4.2「构造与初步性质」的节首导言与 4.2.1–4.2.4 |

## 二、编号段落数：源文为 6，任务书记为 5

任务书写「编号段落 5 个、`\srcnum` 应为 5」。逐行核对源文，实际编号段落为 **6 个**：

1. `4.1.17. Perfect DG algebras.`
2. `4.1.18. Perfect BV algebras.`
3. `4.2.1 Sheaves on X^S.`
4. `4.2.2. Cohomology with coefficients in a !-sheaf.`
5. `4.2.3. Cohomology of configuration spaces.`
6. `4.2.4. Comparison with sheaves on R(X).`

**差异原因**：源文第 3 条的编号后**没有句点**（`4.2.1 Sheaves on X^S.`，其余五条均作 `4.2.x.`），任务书若以 `^4\.\d+\.\d+\.` 之类正则统计行首编号，就会漏掉这一条。这是原书排版的脱漏（4.2.2–4.2.4 皆有句点）。译文按全书体例统一写作 `\srcnum{4.2.1.}`，并在《问题清单》中登记。最终 `grep -c '\\srcnum'` = **6**，与源文实有编号段落数一致（而非任务书的 5）。

## 三、块首/节首处理

- 块首是编号段落而非节首，故直接以 `\srcnum{4.1.17.}` 开头，未写 `\chapter`（第 4 章章首在 04-01 块）。
- 本块内含 4.2 节首（印刷页 p.297，源文 `4.2. The construction and first properties`），已写 `\section{构造与初步性质}`，紧接导言首段。节标题行本身未写成 `\srcnum`。
- 4.1 节标题「炊具」在 04-02 块已出现，本块不重复。

## 四、体例执行

- 每页起始独立成行 `% [p.293]` … `% [p.300]`，共 **8** 个页标记，与 8 页一一对应。页中折行一律标在源文真正的分页处（例如 p.293/294 断在「次数为 / $-i-1$」之间，p.299/300 断在「层 $r_{I*}P_{X^I}$ 的归纳 / $S^\circ$-极限」之间），不改动句序。
- 每个编号段落 `\srcnum{…}` 与粗体标题同行（`\srcnum{4.1.18.} \textbf{完美 BV 代数.}`）。
- 块内小标题按体例用 `\bdhead{命题.}` / `\bdhead{引理.}` / `\bdhead{证明.}` / `\bdhead{注.}` / `\bdhead{问题.}` / `\bdhead{记号.}`；(i)(ii)(iii)、(a)(b) 用 `\bditem{}`。
- 证明末的 □ 一律 `\qed`；`\begin{itemize}` 用于源文的破折号列表（p.299 三条性质、p.296 两个事实）。
- 公式全部重建，未使用图片或文字替代。
- 未写 `\documentclass`、未用 Markdown 围栏、未新增任何宏定义、未用 `\label/\ref`。
- 反斜杠均为单个；仅 `aligned` 与 `tikzcd` 内部用了 LaTeX 必要的换行 `\\`（共 1 处 `\\`）。

## 五、公式清单

带编号公式 5 个，编号与源文一致：

- `(4.2.1.1)` $\gr_{|I|}P_{X^I}\xrightarrow{\sim}Rj^{(I)}_*P_{U^{(I)}}$
- `(4.2.3.1)` $\gr_nR\Gamma(X^S,P)\xrightarrow{\sim}R\Gamma(\mathcal{R}(X)^\circ_n,P)$
- `(4.2.3.2)` $E^{p,q}_1=H^{p+q}(\mathcal{R}(X)^\circ_{-p},P)$
- `(4.2.4.1)` $D(X^S)_{adm}\rightleftarrows D(\mathcal{R}(X))$（`tikzcd`，上 $Lr_*$ 向右、下 $Rr^!$ 向左，方向按原书）
- `(4.2.4.2)` $R\Gamma(X^S,P)\to R\Gamma(\mathcal{R}(X),Lr_*P)$

另有无编号行间公式 7 处（p.294 的 $H^{-i-1}\Omega_{F/G_i}$ 与 $0\to H^{-1}F\to\cdots$、p.295 的 $\mathcal{L}\to\Theta_R\to\RHom$、p.296 的 $DR(R)=\varprojlim\cdots$、p.297 的 $\bigoplus\Delta^{(I/T)}\gr_aP_{X^T}$、p.298 的 $\gr'_aP_{X^I}$ 两行 `aligned`、p.300 的 $\gr_nR\Gamma(\mathcal{R}(X),P)\cong\cdots$）。

逐条对照原书页图（`bd_src\pages\p295–p302.png`）核过的易错点：$F^0=G_0$、$E^{p,q}_2$（不是 $E_2$ 的笔误）、$F^i:=\Omega^{\ge i}_{R^0}P$、$\gr'_a$ 与 $\gr_a$ 两种滤过的区分、$\Delta^{(I/T)}_{\cdot}Rj^{(T)}_{\cdot}j^{(T)\cdot}R\Delta^{(I/T)!}$ 的上下标位置、$C^L_{BV}(R,\mathcal{L})^\flat$ 的上标 $L$。

## 六、术语

按 `术语表.tsv`（只读）取译；新术语均首现作「中文（English）」：

perfect 完美的、span 跨度、semi-free 半自由、retract 收缩、admissible 可容许的、nice 优良的、handsome 俊朗的、flabby 松弛的、stratification 分层、holonomic 完整的（holonomic）、torsor 主齐性空间、convolution 卷积（卷积乘积）、quotient 商、ind-scheme 归纳概形、configuration space 构型空间、!-sheaf !-层。

固定不译：DG、BV、Poisson、Lie、de Rham、Chevalley、Cousin、Dolbeault、Ran、Zariski、étale、Dolbeault、$D$-模的 $D$、$!$、$Lr_*$、$Rr^!$ 等记号与 `[SGA 4]`、人名（A. A. Milne）。

## 七、记号决策

- 原书花体 $I$ 在两处含义不同：4.1.17 中为 DG 理想，4.2.1 中为索引范畴。译文统一用 `\mathcal{I}`（与原文花体一致），靠上下文区分，未另造符号。
- Ran 空间用 `\mathcal{R}(X)`，与交换代数 $R$、$R^0$ 明确区分。
- 4.1.17(b)(c) 的商 $F/\mathcal{I}=F_n/(F_n\cap\mathcal{I})$、$F_n$ 的生成元模 $(F_n/(F_n^{<0})^2)^{-n}$ 均按原书括号层次重建。
- $DR(R)$（de Rham-Chevalley DG 代数）与 $\mathcal{C}_R(R,\Theta_R)$、$\mathcal{C}_R(\mathcal{L})$ 按原书分别保留，未合并记号。

## 八、源文问题与处理（已登记）

1. p.297 「Chevalley-**Coisin** complex」应为 Chevalley-**Cousin**（原书笔误），译文按正确拼写作「Chevalley-Cousin 复形」。
2. p.295 「Let $C$ be a 1-Poisson DG algebra $C$ having degrees ≤ 0」重出 $C$，译文只写一次。
3. p.297 「4.2.1 Sheaves on $X^S$」编号缺句点，见第二节。
4. 脚注 27「Not filtered ones!」在源文 txt 中整个缺失（p.300 页脚），据页图补入，译作「不是滤过复形的同构！」。
5. p.293 顶端残留前块（4.1.16 证明末与推论）的句子，未纳入本块；本块自 `4.1.17.` 起。

## 九、自检

| 检查 | 结果 |
| --- | --- |
| `grep -c '\\srcnum'` | **6**（= 源文 6 个编号段落，见第二节） |
| `grep -c '% \[p\.'` | **8**（= 页数 8，p.293–p.300 无缺无重） |
| `\begin` / `\end` | 9 / 9，环境栈配对通过（`equation*`×5、`aligned`×1、`itemize`×2、`tikzcd`×1） |
| 花括号 | 436 / 436 配对；`$` 全按段落成对 |
| 反斜杠 | 全文件仅 1 处 `\\`（`aligned` 换行），无 `\\srcnum` 之类双写 |
| 试编译 | `xelatex` 通过：0 error、0 Missing character、0 Overfull box；生成 7 页（临时文件已删） |
| 中文字数 | 4138（不含注释、不含 CJK 标点） |
| 脚注 | 10 个，与源文脚注 18–27 一一对应 |
