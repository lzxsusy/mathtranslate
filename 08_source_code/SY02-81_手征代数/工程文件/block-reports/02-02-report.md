# 02-02 块译校报告

## 一、基本信息

| 项 | 值 |
| --- | --- |
| 作品 | SY02-81《手征代数》(Beilinson–Drinfeld, *Chiral Algebras*) |
| 块号 | 02-02 |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\02-02.txt` |
| 源文件规模 | 497 行 / 22203 字节（UTF-8） |
| 原书印刷页 | p.61 – p.68（共 8 页） |
| 对应 PDF 页 | p.63 – p.70（PDF = 印刷页 + 2） |
| 页面图 | `C:\Users\admin\Downloads\bd_src\pages\p063.png` … `p070.png`（全部逐页比对） |
| 产物 | `C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters\02-02.tex` |
| 块首形态 | 续块，直接从 `\srcnum{2.1.11.}` 起（源文首行 `2.1.11. Quasi-induced D-modules…`） |
| 块内节首 | p.67 出现 `2.2. The compound tensor structure`，于该处写 `\section{复合张量结构}` |
| 块尾 | 源文被截断在 `…so (2.2.2.1) comes from the identiﬁcation ωX = H(|I|−1) di`；译文按完整公式补全至该识别式（该公式在 p.68 完整可见） |

## 二、编号段落清单（9 段，与任务书一致）

| # | 编号 | 位置 | 标题 / 内容 |
| --- | --- | --- | --- |
| 1 | 2.1.11. | p.61 | 拟诱导 D-模与 D-复形（含引理及其证明） |
| 2 | 2.1.12. | p.62 | 极大常值商与 de Rham 上同调 |
| 3 | 2.1.13. | p.63 | 一点处的修正（Modifications at a point） |
| 4 | 2.1.14. | p.64 | 引理（Ξ_x-拓扑的完备分离性） |
| 5 | 2.1.15. | p.64 | 注（比 ĥ_x 更精细的对象 h̃_x） |
| 6 | 2.1.16. | p.65 | 移动基点（Moving the point） |
| 7 | 2.1.17. | p.65–67 | I-拓扑 |
| 8 | 2.2.1. | p.67 | ! 张量结构 |
| 9 | 2.2.2. | p.67–68 | 导出张量积与公式 (2.2.2.1) |

`grep -c '\srcnum'` = **9**，编号顺序与源文逐字一致。

## 三、页标记（8 个）

`% [p.61]` … `% [p.68]`，每页起始一行，位置与源文页边界一一对应（p.67 处页标记落在 2.1.17 证明的中途，与源文截断处吻合）。`grep -c '% \[p\.'` = **8**。

## 四、编号公式（3 个，全部用 `\begin{equation*}\tag{…}`）

| 标签 | 内容 | 核对方式 |
| --- | --- | --- |
| (2.1.13.1) | $\mathrm{Hom}_{cont}(\hat h_x(M),F)=\mathrm{Hom}(M,i_{x*}F)$ | 页面图 p.63 |
| (2.1.14.1) | $h(M_{O_x})\xrightarrow{\sim}\hat h_x(M)$ | 页面图 p.64 |
| (2.2.2.1) | $\otimes^{!}_{I}M_i=H^{(|I|-1)\dim X}\Delta^{(I)!}(\boxtimes M_i)\otimes\lambda^{\otimes\dim X}_{I}$ | 页面图 p.68 + 局部放大 `c_p070_2221.png` |

其余展示公式均为无编号行间公式（`\[ … \]`），包括：

- $\otimes^{L!}_{I}M_i=\Delta^{(I)!}(\boxtimes(M_i[\dim X]))[-\dim X]=\Delta^{(I)!}(\boxtimes M_i)\otimes\lambda^{\otimes\dim X}_{I}[(|I|-1)\dim X]$
- $\lambda_I:=\det(k^{I})[|I|]=(k[1])^{\otimes I}[-|I|]$，及 $k[\dim X]^{\otimes I}=\lambda^{\otimes\dim X}_{I}[|I|\dim X]$
- 标准正合三角 $\bigoplus_S i_{s*}Ri^{!}_{s}M\to M\to Rj_{S*}j^{*}_{S}M\to\bigoplus_S i_{s*}Ri^{!}_{s}M[1]$
- 复合映射 $\otimes_I K_j\xrightarrow{\otimes\psi_i}\otimes_I\Delta^{(J_i)}_{*}L_i=\Delta^{(\pi)}_{*}(\otimes_I L_i)\xrightarrow{\Delta^{(\pi)}(\varphi)}\Delta^{(\pi)}_{*}\Delta^{(I)}_{*}M=\Delta^{(J)}_{*}M$

## 五、脚注（13 条，编号 14–26）

p.61: 14；p.62: 15, 16；p.63: 17, 18, 19, 20；p.64: 21, 22, 23；p.65: 24, 25；p.68: 26。全部译出，编号顺序不变。

## 六、术语处理

按已冻结术语表（`工程文件\术语表.tsv`）执行，未改动任何既有条目。本块新出现、表中无对应项者，暂定如下（**待术语表补录**）：

| 英文 | 暂定中译 |
| --- | --- |
| quasi-induced | 拟诱导（句中首见作「拟诱导（quasi-induced）」） |
| strongly non-negative | 强非负 |
| constant D-module | 常值 D-模 |
| profinite-dimensional | 投射有限维 |
| topological vector space (linear topology) | 拓扑向量空间（线性拓扑） |
| residue map | 留数映射 |
| lisse | lisse（保留原文，见 STYLE_GUIDE 固定不译原则，未括注） |
| formal completion | 形式完备化 |
| I-adic topology / I-topology | I-进拓扑 / I-拓扑 |
| Tate vector space | Tate 向量空间 |
| Krull dimension | Krull 维数 |

沿用表中既有条目：holonomic → 完整的（holonomic）（p.62 首见括注，其后径用「完整」）；D-module → D-模；coherent → 凝聚；quasi-coherent → 拟凝聚；pro-object → pro-对象；Kashiwara 引理（人名保留）。

## 七、存疑与处理说明

1. **上标点号 $i^{\cdot}_x$、$p^{\cdot}_Y\mathcal{O}_Y$（p.65）**：原书在 2.1.16 中用带点上标表示拉回（使 $i^{\cdot}_x h(M)$ 为 $\mathcal{O}_Y$-模），与同段的 $i^{!}_x$（导出拉回）不同。已照录为 `i^{\cdot}_x`、`p^{\cdot}_Y`，未擅自改为 $i^{-1}_x$ 或 $i^{*}_x$。若后续统稿要求统一记号，需回原文确认。
2. **$H^{DR}_{0}(X,M[n])$（p.62）**：源文文本层与页面图均作 $M[n]$（非 $M^\ell[n]$），已照录。该处与 $\pi_S:\bigoplus_S M^\ell_s\to H^{DR}_0(X,M[n])$ 的严格性有疑，但属原文写法，不改。
3. **$F^{\bullet}$ 相关**：p.65 "(ii) If $Y$ is a smooth variety and $M$ is a right $\mathcal{D}_{X\times Y}$-module" — 原文如此，已照译。
4. **$B_M$、$U_j\subset M_j$（p.66/p.68）**：p.68 引理 (iii) 证明中「选取开子模 $U_j\subset M_j$」按原文排作 $M_j$（未带 hat），尽管上下文 $x_j\in\hat M_j$；照录，不改。
5. **「the vanishing holds unless $a\in[n,2n]$」（p.62）**：原文表述略含歧义，译为「若 $X$ 是仿射的，则除非 $a\in[n,2n]$，同样的消失性成立」。
6. **$M\otimes_{\mathcal{D}_X}\mathcal{O}_x=\mathcal{O}_x/R\neq0$ 且 $\hat h_x(M)=0$ 的完备化（p.64）**：原文两句衔接本身有跳跃（「……且 $\hat h_x(M)=0$ 是 $\mathcal{O}_x/R$ 关于商拓扑的完备化；即 $\hat h_x(M)=0$」），照译保留原状，未作「修正」。
7. **图表**：本块**无图、无表**，仅有 7 处展示公式与 3 处编号公式，均已按源文重建。
8. **公式重建方式**：以文本层为主，凡歧义（下标位置、上标、$[,]$ 平移次数、$\boxtimes$ 与 $\otimes$ 混用）均用 `read_image` 查看页面图，必要时 PIL 局部放大核对；已核对页：p.61–p.68 全部。

## 八、自检结果

```
srcnum: 9        ['2.1.11.', '2.1.12.', '2.1.13.', '2.1.14.', '2.1.15.', '2.1.16.', '2.1.17.', '2.2.1.', '2.2.2.']
页标记: 8        ['61','62','63','64','65','66','67','68']
Markdown 围栏: 0
\begin/\end: 3 / 3（均为 equation*）
$ 计数: 1242（偶数）
花括号净深度: 0（无负深度点）
环境失配: 无
中文字符数: 3517
```

- 无 `\documentclass`、无 `\newcommand`、无 `\label/\ref/\cite`、无反斜杠双写。
- 每页起始均有 `% [p.印刷页]`。
- 术语首现括注均已在正文落实。
- 统稿性规范：全文 `Tor^{D_X}`、`\otimes_{D_X}` 等裸下标统一为 `\mathcal{D}_X`；所有 `\bdhead{…}` 之后补空格，与体例一致。

## 九、遗留

- 第五节所列 11 条新术语建议补入 `工程文件\术语表.tsv`（本次未改该只读文件）。
- 第七节第 1、2、4 条建议统稿时回原文复核；本次均按原书照录。
