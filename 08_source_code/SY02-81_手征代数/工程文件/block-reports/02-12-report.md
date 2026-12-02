# 02-12 块报告

## 一、块信息

| 项目 | 内容 |
| --- | --- |
| 块号 | 02-12 |
| 章 / 节 | 第 2 章《D-概形的几何》/ §2.8「Tate 结构与特征类」 |
| 原书印刷页 | p.134 – p.140（共 7 页） |
| 对应 PDF 页 | p136 – p142 |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\02-12.txt`（597 行，7 个页段） |
| 页面图 | `C:\Users\admin\Downloads\bd_src\pages\p136.png` – `p142.png` |
| 块首 | `2.8.11. Let us compare the cohomology with coefficients in h(DR_{Y/X}) with the absolute de Rham cohomology of Y.` |
| 块尾 | `… where the second arrow is the Baer sum projection. □` |
| 块性质 | 续块（§2.8 中段），故块首不写 `\chapter`/`\section`，直接以 `\srcnum{2.8.11.}` 起 |

## 二、交付文件

- 译文：`源码\chapters\02-12.tex`（172 行，30 350 字节）
- 本报告：`工程文件\block-reports\02-12-report.md`

## 三、编号段落清单（6 段）

| 编号 | 内容摘要 |
| --- | --- |
| 2.8.11. | 把系数在 $h(DR_{\mathcal Y/X})$ 中的上同调与 $\mathcal Y$ 的绝对 de Rham 上同调作比较：$DR_X(DR_{\mathcal Y/X})=DR_{\mathcal Y}$，竖直/水平微分，$H^m(\mathcal Y,DR_X(DR^{\ge a}_{\mathcal Y/X}))\cong H^{m-1}(\mathcal Y,h(DR^{\ge a}_{\mathcal Y/X}))$（除 $a=m=0$） |
| 2.8.12. | 设 $V=F_D$ 为诱导模；经典 Weil–Chern–Simons 构造给出 Chern 类 $ch_a(F)\in H^{2a}(\mathcal Y,DR^{\ge a}_{\mathcal Y})$；形式之积使 $\oplus H^{2a}(\mathcal Y,DR^{\ge a}_{\mathcal Y})$ 成为分次交换环 |
| 2.8.13. | **定理**：$ch^D_a(V)$ 等于 $ch_{a+1}(F\omega_X^{-1/2})=ch_{a+1}(F)-\frac12ch_a(F)ch_1(\omega_X)$ 在 (2.8.12.1) 下的像；**证明**分 (a) 有整体联络、(b) 一般情形（超覆盖 + Čech 余循环）两步 |
| 2.8.14. | 刚性化与弱等变的 Tate 结构：(a) 可积联络 $\nabla$ 给出 $\mathcal E(V)^\flat_\nabla$、$L^c$-刚性化 Tate 结构、Lie* 代数嵌入 $\tau^c,\tau^c_\Theta$；(b) 弱 $G$-等变 Tate 结构构成 $\mathcal P^{cl}(\Theta)^G$ 上的主齐性空间 $\mathcal Tate(V)^G$；(2.8.14.1) |
| 2.8.15. | $(G,G')$-双主齐性空间（bitorsor）情形：$\mathcal Tate(\mathcal Y)^G,\mathcal Tate(\mathcal Y)^{G'},\mathcal Tate(\mathcal Y)^{G\times G'}$；(2.8.15.1–3) 及「上述函子是群胚的等价」引理；$L^\flat$ 与 $ad^\flat$；(2.8.15.4) 命题；强 $G$-等变；两个自然等价 $L^c\mapsto L'^{c'}$、$L^c\mapsto(L^c)'$；(2.8.15.5) 引理；$a+a'=1$ 的例子 $\mathcal E(\Theta)^\flat_{a,a'}$ |
| 2.8.16. | Tate 结构的下降（descent）：自由 $G$-作用 $\pi:\mathcal Y\to\mathcal Z$，$(\mathcal E(\Theta_{\mathcal Y})^\flat,\alpha)$ 给出 $\mathcal E(\Theta_{\mathcal Z})^\flat_\alpha\in\mathcal Tate(\mathcal Z)$；滤过 $B\subset A^\flat\subset\mathcal E(\Theta_{\mathcal Y})^\flat$；$\phi(L)$ 与 (2.8.16.1)；(2.8.16.2) 引理及其证明 |

## 四、公式编号（共 9 个，与源文一致）

(2.8.12.1)、(2.8.14.1)、(2.8.15.1)、(2.8.15.2)、(2.8.15.3)、(2.8.15.4)、(2.8.15.5)、(2.8.16.1)、(2.8.16.2)，外加 2.8.13 证明末的未编号长公式链与 p.139 练习 (i) 的未编号五重复合。

## 五、新术语（本块首现者）

| 原文 | 本块译法 | 依据 |
| --- | --- | --- |
| bitorsor | 双主齐性空间（bitorsor） | 首现括注原词；torsor 已定译「主齐性空间」 |
| groupoid | 群胚 | 范畴论标准译名（Picard groupoid＝Picard 群胚） |
| to descend / descent | 下降 | 代数几何标准译名（Galois 下降） |
| anchor map | 锚映射 | Lie 代数胚标准译名 |
| Baer sum / Baer product | Baer 和 / Baer 积 | 术语表：Baer 固定不译 |
| strongly / weakly $G$-equivariant | 强 / 弱 $G$-等变的 | 与 2.8.14 的「弱等变」一致 |
| rigidified | 刚性化的 | $L$-rigidified＝$L$-刚性化的 |
| hypercovering | 超覆盖 | 与既有块 2.8.8 的译法一致 |
| Čech cocycle | Čech 余循环 | 术语表：余循环 |
| integration map | 积分映射 | — |
| filtration | 滤过 | 术语表 |
| transport of structure | 结构的传输作用 | 标准译法 |
| subquotient | 子商 | 标准译法 |
| constant along the fibers | 沿纤维为常数 | — |
| splitting | 分裂 | 术语表 |
| Weil–Chern–Simons construction | Weil–Chern–Simons 构造 | 人名不译 |
| Lie$^*$ algebroid | Lie*-代数胚 | 术语表：Lie*-代数、Lie 代数胚 |

## 六、存疑公式（照录原文，待核）

1. **p.137，2.8.13 证明末**：原书印作
   $\frac{1}{a!}\operatorname{tr}(c(\nabla^v)c(\nabla)_{1,1})=ch_{a+1}(\nabla)$，
   其中 $c(\nabla^v)$ **缺少幂次 $a$**；按上下文（同页上文为 $\frac{1}{a!}\operatorname{tr}(c(\nabla^v)^ac(\nabla)_{1,1})$，且次数须为 $2a+2$）应为 $c(\nabla^v)^a$。已按原书照录，未擅改。
2. **p.139，(2.8.15.3)**：原书印作 $\mathcal{P}(\Theta_{\mathcal Y})^{G\times G'}$（无 $cl$ 上标），而同式其余各项及上下文均为 $\mathcal{P}^{cl}$。已照录。
3. **p.141，2.8.16 证明**：原书印作「$A^\flat$ 是 $\mathcal E(\Theta_G)^\flat$ 的 Lie*-子代数胚」，$\Theta_G$ 疑为 $\Theta_{\mathcal Y}$ 之误（本段其余各处均为 $\mathcal E(\Theta_{\mathcal Y})^\flat$）。已照录。
4. **p.138，脚注 118**：原书印作 $[\tau(\xi_i),\tau(\eta_j])$，右括号与左方括号不配对（应为 $\tau(\eta_j)$）。已照录。

以上 4 处均只作登记，未改动原文；若后续统一勘误，可一次性处理。

## 七、脚注

原文脚注 112–119 共 8 条，本块全部译出，用 `\footnote` 排版（由 LaTeX 自动重编号，故正文显示序号与书中 112–119 不同，属版式差异，非内容差异）。8 条分别为：p.134 的 112（$d_{\mathcal Y}(\varphi)=0$ 的论证）、113（Weil–Chern–Simons，留待 2.8.13 回顾）、p.135 的 114（$\dim X=1$）、115（$h(V)=F$ 与 $\nabla^V$ 的定义）、116（2.7.5.4 的推广）、p.136 的 117（$\rho_n(ch_a(\nabla_n))=0$）、p.138 的 118（$\alpha$ 与 Lie* 括号相容的计算）、p.139 的 119（Tate 扩张在 $B$ 上典范分裂）。

## 八、图表与排版

- 本块无图、无表、无交换图。
- 2.8.13 证明末的长公式链原为单行，超出板心 3.4 pt，改用 `align*` 两行（`&=` 对齐）重排，内容与顺序不变。
- 页标记 `% [p.134]` … `% [p.140]` 共 7 行，逐页置于该页首段之前；p.134 的标记置于块首 `\srcnum{2.8.11.}` 之前（该页上半页属 02-11 块，本块自 2.8.11 起）。

## 九、自检清单

- [x] `grep -c '\srcnum'` = **6**（任务书要求 6）
- [x] `grep -c '% \[p\.'` = **7**（页数 7：p.134–p.140）
- [x] 花括号配对：`{` 1045 / `}` 1045
- [x] `\begin` 10 / `\end` 10（9 个 `equation*` + 1 个 `align*`）
- [x] `$` 数为偶数，无未闭合数学模式
- [x] 无 Markdown 围栏、无 `\documentclass`、无 `\usepackage`、无双反斜杠误写
- [x] xelatex 试编译通过：6 页，0 Overfull，0 Missing character，0 Error
- [x] 公式编号与源文逐一核对（9 个）
- [x] 逐段翻译，无省略、无合并、无概括；段落切分与源文一致
- [x] 术语按表，首现「中文（English）」
- [x] 中文字数：**2965**
