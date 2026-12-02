# 02-08 块翻译报告

## 一、基本信息

| 项 | 内容 |
|---|---|
| 块号 | 02-08 |
| 源文件 | `bd_src/chunks_v2/02-08.txt`（544 行） |
| 原书页范围 | p.106 – p.113（PDF p.108 – p.115） |
| 交付文件 | `源码/chapters/02-08.tex` |
| 块首处理 | 续块，无 `\chapter`；直接 `% [p.106]` + `\srcnum{2.5.11.}` |
| 块尾处理 | 止于 2.6 节导言末句（[FBZ] 15.6、15.7），不含 2.6.1 |
| 节 | 2.6 `\section{Coisson 代数}`（本块写出节标题与导言两段） |

## 二、自检结果

| 检查项 | 要求 | 实测 |
|---|---|---|
| `grep -c '\srcnum'` | 13 | **13** |
| `grep -c '% \[p\.'` | 8 | **8**（p.106–p.113 连续无缺） |
| 花括号配对 | 相等 | 765 / 765 |
| `\begin`/`\end` 配对 | 相等 | 0 / 0（本块无环境） |
| `$` 配对 | 偶数 | 1390（偶数，逐行亦无奇数行） |
| Markdown 围栏 | 0 | 0 |
| 双反斜杠 | 无 | 无（全文件 1130 个单反斜杠） |
| 无中文的行 | 仅注释与两处行间公式 | 符合 |
| 中文字数（汉字） | — | 3877 |

## 三、编号段落清单

| 编号 | 原书页 | 内容 |
|---|---|---|
| 2.5.11 | p.106 | 引理（括号的 $\Xi_x$-连续性）+ 证明 + 注 + 例 |
| 2.5.12 | p.106 | $\Xi^{Lie}_x$-拓扑；$\hat h^{Lie}_x(L)$ 是拓扑李代数 |
| 2.5.13 | p.107 | 引理（两类拓扑的关系）+ 注 + 证明 |
| 2.5.14 | p.107 | 例 $L=\mathfrak{gl}(\mathcal{D}_X)$；$D^{a,b}$ 引理（证明跨到 p.108） |
| 2.5.15 | p.108 | 离散模、$\hat h_x(L)\text{-}\mathrm{mod}$、范畴等价引理 |
| 2.5.16 | p.108 | Lie$^*$ 代数胚、de Rham-Chevalley 复形、$\mathcal{E}(V)$ |
| 2.5.17 | p.109 | 等变 Lie$^*$ 代数胚（弱/强 $G$-作用、$\pi^\dagger$ 拉回） |
| 2.5.18 | p.109–p.110 | 局部版本：拓扑李 $Q$-代数胚、引理 + 证明 |
| 2.5.19 | p.110 | $\Xi^{asL}_x(R)$、$\Xi^{LieR}_x(\mathcal{L})$、引理 + 证明 |
| 2.5.20 | p.110–p.111 | $\mathcal{L}^\circ$、形式群胚 $\mathcal{G}$、练习 |
| 2.5.21 | p.111 | $\Theta_Q$ 的自然拓扑、命题 $\hat h^R_x(\Theta_R)\cong\Theta_{R^{as}_x}$ + 证明 |
| 2.5.22 | p.112 | 椭圆代数胚（elliptic algebroid） |
| 2.5.23 | p.112–p.113 | 由 $G$-主齐性空间构造的椭圆代数胚、非退化判据、例 |

小标题结构（与底本一致）：24 个 `\bdhead`（引理/证明/注/例/命题/练习），14 个 `\bditem`（各引理、证明中的 (i)(ii) 小项），与底本逐项对应。

## 四、新术语（已按术语表核对）

底本术语表中已收的照表使用；本块首现、加注英文的词：

- Lie$^*$ 代数胚（Lie$^*$ algebroid）
- 等变 Lie$^*$ 代数胚（weakly / strongly $G$-equivariant Lie$^*$ algebroid）
- 拓扑李 $Q$-代数胚（topological Lie $Q$-algebroid）
- 拓扑 Lie $Q$-代数胚；离散模（discrete module）
- de Rham-Chevalley 复形；Lie$^*$ 余代数胚；Lie$^!$ 余代数胚
- 椭圆代数胚（elliptic algebroid）；锚态射（anchor morphism）
- 非退化的（non-degenerate）；主齐性空间（torsor）
- Coisson 代数（coisson algebra）；顶点 Poisson 代数（vertex Poisson algebra，引自 [DLM] 的用词）

固定不译：oper、operad、Coisson、Tate、de Rham、Chevalley、Kac-Moody、Poisson、Hamilton、étale、DG 等，均按 STYLE_GUIDE 原样保留（`Coisson`、`oper` 在两个名字里作为专名出现）。

## 五、存疑与处理

1. **脚注 69、70 的归属（重要）**
   底本 p.106 页末有两条脚注：
   - 69：「Here $x,y$ are coordinates on $X\times X$ corresponding to $t$.」
   - 70：「Here we identify $\mathfrak{P}$ with $3\mathfrak{P},4\mathfrak{P}$ by means of multiplications by 3 and 4.」
   但二者的锚点（“$\dots$ to $X^{(2)}$”、“$\dots$ identify projective connections”）都位于 **2.5.10 的正文**，即上一块（02-07）的内容；只因按页切块而落在本块 txt 中。
   处理：为不丢失内容，照录在 2.5.12 段末，并加 `%` 注释说明其真实位置。
   **请统稿人核对 02-07 是否也收有这两条脚注**：若 02-07 已收，请删去本块的两条 `\footnote`（在 02-08.tex 中 2.5.12 段末，注释行紧随其后）。

2. **p.112 的 $\operatorname{Coker}\tau$ 疑为 $\operatorname{Coker}\phi$ 之误**
   2.5.22 开头定义 $\phi:M\to N$ 之后立即写「Coker $\tau$ is a locally projective $\mathcal{O}_\mathcal{Y}$-module of finite rank」，下一句才引入 $\tau$（$\mathcal{L}$ 的锚态射）。按上下文应为 $\operatorname{Coker}\phi$。**按源文照录**，未擅自改动；若统稿决定校正，改 `02-08.tex` 中该段第一个 `\operatorname{Coker}\tau` 即可。

3. **$\mathfrak{g}^{\kappa}_{\mathcal{D}}$ 的上下标**
   看图（p.108）确认底本排作 $\mathfrak{g}^{\kappa}_{\mathcal{D}}$：κ 为上标、$\mathcal{D}$ 为下标；同段 $\mathfrak{g}(K_x)=\hat h(j_{x*}j_x^*\mathfrak{g}_{\mathcal{D}})$ 中 $\mathcal{D}$ 为下标。本块一律按图排。注意 02-06 中 $\mathfrak{g}_{\mathcal{D}}$ 亦为下标，二者相容；但 2.5.9 若在 02-07 中排成别的形式，请统一。

4. **$\Xi^{RL}_x$ 与 $\Xi^{R\mathcal{L}}_x$**
   2.5.19 证明末句底本印作 $\Xi^{RL}_x$（无花体），而段首定义处为 $\Xi^{R\mathcal{L}}_x$。已分别照录（前者保持 `\Xi^{RL}_x`）。

5. **$h(L\mathcal{O}_x)$**
   p.107 注 (i) 中底本作 $h(LO_x)$，上下文当为 $h(L\mathcal{O}_x)$（$L$ 与 $\mathcal{O}_x$ 的张量）。已排作 $h(L\mathcal{O}_x)$。

6. **$\mathcal{G}$ 的字体**
   2.5.20–2.5.22 中的形式群胚底本用花体 $\mathcal{G}$（与 Lie 代数胚 $\mathcal{L}$ 同族）。已统一用 `\mathcal{G}`。

7. **2.5.22 的 $\operatorname{Coker}\tau^\circ$**
   底本作 $(\operatorname{Coker}\tau^\circ)^\ell$，与前文 $(\operatorname{Coker}\phi^\circ)^\ell$ 平行，属同一处 $\tau$/$\phi$ 混用之列，照录。

## 六、公式与图形

- 本块**无插图、无交换图、无编号公式**；两处行间公式（2.5.21 证明中的 $\operatorname{Der}_{cont}$ 等同、以及随后的投影链）用 `\[ \]` 排，未加 `\tag`（底本无编号）。
- 公式逐条按页面图（p.108–p.115）核对；重点核对过的：$D^{a,b}=\bigoplus_{i\ge0}A^i_b(t^a\mathcal{O}_x)$、$\Theta_{Q;I,S}$ 的定义、$\pi^*\mathcal{L}=\mathcal{O}_\mathcal{Z}\otimes_{\pi^{-1}\mathcal{O}_\mathcal{Y}}\pi^{-1}\mathcal{L}$、$\hat h^R_x(\Theta_R)\xrightarrow{\sim}\Theta_{R^{as}_x}$。

## 七、与相邻块的衔接

- 块首承接 02-07 的 2.5.10；本块不重复任何 2.5.10 内容（脚注除外，见第五节第 1 条）。
- 块尾止于 2.6 节导言第二段末；**2.6.1、2.6.2 及其后的引理、证明、脚注 73、74 留给 02-09**，本块未取。
- 2.6 节标题按任务书写 `\section{Coisson 代数}`；若全书章节命令需带 `\texorpdfstring` 或其他包装，请统稿统一。
