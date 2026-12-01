# ch17a 块交付报告

| 项 | 内容 |
| --- | --- |
| 块 | ch17a（第 17 章章首，§17.1–§17.2） |
| 原书范围 | 第 17 章 pp.291–299（PDF p.303–311） |
| 译稿 | `源码/chunks/ch17a.tex`（477 行） |
| 编译 | `tools/check_chunk.py ch17a`：error 0 / undefined 0 / missing char 0 / Overfull 0；7 页 |
| 交稿时间 | 2026-11-23 |

页数说明：原书 9 页（291–299）；中译排版更密，check 构建为 7 页。脚本自身页数正则被含空格与换行的路径破坏，显示「页数 ?」，实际页数取 `_build/ch17a/check_ch17a.log` 的 `Output written ... (7 pages)`。

## 1. 结构对照

| 原书编号 | 中文标题 / 内容 | 原书页 | 译稿行 |
| --- | --- | --- | --- |
| 章题 | 顶点代数与模空间 I（`\chapter`，`\label{ch:17}`） | 291 | 7 |
| 章引 | 共形块 → 模空间上的层；covacua；Virasoro 单值化；扭 D-模与融合代数；模叠约定 | 291–292 | 10–52 |
| §17.1 | 顶点代数丛上的平坦联络再访 | 292 | 54 |
| 17.1.1 引理 | $\Der\OO$ 在 $\Aut_X$ 上的单传递作用，延拓 $\Der_0\OO$ 的纤维作用 | 293 | 86 |
| 17.1.2 | $V$ 上平坦联络的构造：$\nabla_{\alpha(\xi)}=\alpha(\xi)-\xi$ | 293 | 89 |
| 17.1.3 | 另一种表述：指数化为 $\underline{\Aut}\OO$ 作用，$\underline{\Aut}_X$，拓扑生成元 | 293–294 | 123 |
| 17.1.4 引理 | 丛 $\underline{\Aut}_X$ 有自然平坦联络，诱导 $\mathcal V$ 上的平坦联络 | 294 | 151 |
| 17.1.5 证明 | 完备局部环相同 ⇒ 无穷接近纤维典范等同 ⇒ 平坦联络 | 294 | 154 |
| 17.1.6 | 多点：$\Aut_X^{(n)}$、$\mathcal V^{\boxtimes n}$、$\nabla_i=\partial_{z_i}+L^{(i)}_{-1}$ | 294 | 165 |
| 17.1.7 | 对应于 $V$-模的丛上的联络：$\mathcal M$ 与 $\widehat{\mathcal M}$（$\widetilde X$ 上） | 294 | 176 |
| 17.1.8 引理 | 向量丛 $\widehat{\mathcal M}$ 有平坦联络 | 294 | 186 |
| 17.1.9 证明 | 显式 $d+L^M_{-1}dz+L^M_0dw$ | 294 | 189 |
| 17.1.10 | Kac–Moody 丛上的联络：$\Der\OO\ltimes\fg(\OO)$、$\mathcal V^{\mathcal P}$ | 295 | 197 |
| §17.2 | Harish–Chandra 对 | 295 | 207 |
| 17.2.1 定义 | Harish–Chandra 对；$(\fg,K)$-作用、传递/单传递、$(\fg,K)$-结构 | 295 | 214 |
| 17.2.2 例 | 齐性空间 $K\backslash G$；曲线 $(\Der\OO,\Aut\OO)$-结构；$N$ 维推广与手征 de Rham 复形 | 295–296 | 233 |
| 17.2.3 | 由 $(\fg,K)$-结构得到平坦联络；(17.2.1)、(17.2.2) | 296 | 246 |
| 17.2.4 | 稳定化子：传递而非单传递时的障碍；李代数胚与锚映射 | 296 | 284 |
| 17.2.5 引理 | $V_{\mathrm{stab}}\simeq\DD_Z\otimes_{U(\fg)}V$ | 297 | 320 |
| 17.2.6 | 下降到 $S$：$\Delta(V)$；$\overline{\fg}_S$、$\overline a$、局部化函子与右伴随 $\widehat\Gamma$ | 297 | 323 |
| 17.2.7 注 | 「局部化函子」之名与 $\OO$-模局部化的类比 | 297 | 356 |
| 17.2.8 | $\Delta(V)$ 的纤维：$\fg_s=Z_s\times_K\fg$、$\mathcal V_s$、$\fg^s_{\mathrm{stab}}$ | 298 | 363 |
| 17.2.9 引理 | 纤维 $\simeq\mathcal V_s/\fg^s_{\mathrm{stab}}\cdot\mathcal V_s$ | 298 | 373 |
| 17.2.10 | 例：真空表示 $V_{\fg,K}=\Ind^{U(\fg)}_{U(\mathfrak k)}\C$；$\DD_S\simeq\Delta(V_{\fg,K})$；$N(I)$ 笔误 | 298 | 380 |
| 17.2.11 注 | 「好」代数叠上的同一形式化 | 298 | 414 |
| 17.2.12 | 推广：$\mathfrak l$、$\widetilde{\mathfrak l}$、$\widetilde\Delta(V)$ 与纤维 | 299 | 418 |
| 17.2.13 注 | $V$ 只是 $K$-模时降为 $\OO_S$-模 | 299 | 445 |
| 17.2.14 | 中心扩张的局部化；(17.2.3)；$\mathcal T$ 与 (A.3.5) | 299 | 450 |

**块边界**：本块是第 17 章首个块，须写 `\chapter{顶点代数与模空间 I}` 与 `\label{ch:17}`；起点无须承接。终点按原书 p.299 末句收束：「如 (A.3.5) 中那样，并带有自然的李代数胚结构。」下一块 ch17b 应自 §17.3（原书 p.300）开始，**不写 `\chapter`**。

**编号统计**：原书编号项 24 个，译稿 `\statement`/`\para` 共 24 个，一一对应（引理 5、证明 2、定义 1、注 3、编号段 13）。带 `\tag` 的编号公式 3 条：(17.2.1)、(17.2.2)、(17.2.3)。无编号 display 公式 13 条，均按原书排作 `\[ \]`。

## 2. 公式核对清单

| 编号 | 原书页 | 内容要点 | 结果 |
| --- | --- | --- | --- |
| 17.1.2 式 | 293 | $\nabla_{[\alpha(\xi),\alpha(\eta)]}=\nabla_{-\alpha([\xi,\eta])}=-\alpha([\xi,\eta])+[\xi,\eta]=[\nabla_{\alpha(\xi)},\nabla_{\alpha(\eta)}]$ | 逐字核对页面图；译稿拆两行 aligned，符号顺序不变 |
| 17.1.3 式 | 293–294 | $\underline{\Aut}_X=\underline{\Aut}\OO\times_{\Aut\OO}\Aut_X$；$\widehat R\widehat\otimes\mathfrak m_x\simeq t_xR[[t_x]]$ | 通过 |
| 17.1.6 式 | 294 | $\nabla_i=\partial_{z_i}+L^{(i)}_{-1}$ | 通过（上标 $(i)$ 在 $L$ 上，非在 $-1$ 上） |
| 17.1.9 式 | 294 | $d+L^M_{-1}dz+L^M_0dw$ | 通过 |
| 17.1.10 式 | 295 | $\Der_0\OO\ltimes\fg(\OO)$、$\Aut\OO\ltimes G(\OO)$、$\mathcal V^{\mathcal P}=\widehat{\mathcal P}\times_{\Aut\OO\ltimes G(\OO)}V$ | 半直积符号经 PDF 文字层码位确认为 U+22C9（`\ltimes`），非 `\rtimes`、非 `\bowtie` |
| (17.2.1) | 296 | $x\otimes f\mapsto\rho(x)\otimes f+\Id\otimes(\alpha(x)\cdot f)$，$x\in\fg,\ f\in\OO_Z$ | 通过（$\rho$、$\alpha$、$\cdot$ 位置逐一核对） |
| (17.2.2) | 296 | $\Theta_S\simeq((\fg/\mathfrak k)\otimes\pi_*\OO_Z)^K$ | 通过；$\mathfrak k$ 为哥特体，句末有句点 |
| 17.2.5 式 | 297 | $V_{\mathrm{stab}}=V\otimes\OO_Z/\Ker a\cdot(V\otimes\OO_Z)$；$\Theta_Z=\fg\otimes\OO_Z/\Ker a$；$V_{\mathrm{stab}}\simeq\DD_Z\otimes_{U(\fg)}V$ | 通过 |
| 17.2.6 式 | 297 | $\Delta(V)\simeq(\pi_*(\DD_Z\otimes_{U(\fg)}V))^K$；$\overline{\fg}_S=(\fg/\mathfrak k\otimes\OO_Z)^K$；$\Delta(V)=\mathcal V/(\Ker(\overline a)\cdot\mathcal V)=\DD_S\otimes_{\overline{\fg}_S}\mathcal V$ | 通过；上划线只在 $\fg$ 与 $a$ 上 |
| 17.2.6 伴随式 | 297 | $\Hom_{\DD_S}(\Delta(V),\mathcal M)\simeq\Hom_{\fg}(V,\widehat\Gamma(\mathcal M))$ | 通过 |
| 17.2.10 式 | 298 | $V_{\fg,K}=\Ind^{U(\fg)}_{U(\mathfrak k)}\C=U(\fg)\otimes_{U(\mathfrak k)}\C=U(\fg)/U(\fg)\mathfrak k.$ | 通过 |
| 17.2.10 式 | 298 | $\DD_S\cong(U(\fg)/(U(\fg)\mathfrak k)\otimes\pi_*\OO_Z)^K=(V_{\fg,K}\otimes\pi_*\OO_Z)^K,$ | 通过；句末逗号照排 |
| 17.2.10 式 | 298 | $\DD_S\simeq\Delta(V_{\fg,K})=(\pi_*(\DD_Z\otimes_{U(\fg)}V_{\fg,K}))^K,$ | 通过；句末逗号照排 |
| 17.2.12 式 | 299 | $(g\otimes f)\cdot(l\otimes h)=[g,l]\otimes fh+g\otimes(a(g\otimes f))(h)$ | 通过；**$g,l$ 为普通斜体**，段内其余 $\fg$ 为哥特体，照原书不统一 |
| 17.2.14 式 | 299 | $0\to\C\mathbf 1\to\widehat\fg\to\fg\to0$ | 通过 |
| (17.2.3) | 299 | $0\to\OO_Z\cdot\mathbf 1\to\widehat\fg\otimes\OO_Z\to\fg\otimes\OO_Z\to0$ | 通过；句末无标点 |
| 17.2.14 式 | 299 | $\Ker a\hookrightarrow\widehat\fg\otimes\OO_Z$；$0\to\OO_Z\to\mathcal T\to\Theta_Z\to0$ | 通过；$\mathcal T$ 为花体 |

## 3. 译注清单

| # | 位置 | 落点（原书页） | 内容 | 依据标注 |
| --- | --- | --- | --- | --- |
| 1 | 17.1.3 拓扑生成元 | p.293–294 | 「拓扑生成元」有两层意思：生成极大理想 $\widehat R\widehat\otimes\mathfrak m_x$ vs 生成整个 $\widehat R\widehat\otimes\OO_x$，二者差一幂零项；$\Aut_X$ 的 $R$-点按后一层定义 | [来源：原书 p.293–294] |
| 2 | (17.2.1) | p.296 | 两项分工：$\rho(x)$ 作用于纤维、$\alpha(x)\cdot f$ 对函数求导，相加即 Leibniz 法则；同态性 ⇒ 自动平坦 | [来源：原书 p.296] |
| 3 | 17.2.10 $N(I)$ | p.298 | 【原文如此】正规化子条件应为 $x\cdot I\subset I$，原书印作 $\in$；照排存疑 | [来源：原书 p.298 页面图] |
| 4 | 17.2.14 $\Delta(V)=0$ | p.299 | 对整个核取余不变量会商掉 $\OO_Z\cdot\mathbf 1$，故 $\mathbf 1$ 的非零纯量作用使 $\Delta(V)=0$；正解是只商比整核更小的子代数 | [来源：原书 p.299] |

4 条 / 9 页，满足「每 2–3 页 ≤1 条」上限；均为易错点、点拨或直觉，无复述原文。

## 4. 新增术语（已追加至 `工程文件/work/glossary.tsv`，2 条）

fusion algebra 融合代数｜localization functor 局部化函子

未加 `\term` 的词及理由：

- **moduli space 模空间、moduli stack 模叠、pointed curve 带点曲线、projective flat connection 射影平坦联络**：`源码/chunks/intro_a.tex`（导言，全书最前）已用中文「模空间」「带点曲线」「射影平坦联络」，`\term` 只在全书首现使用，故本块不再加。glossary 预置的「首现 ch17a」实为该书正文首现，与导言冲突，未改既有行。
- **chiral de Rham complex 手征 de Rham 复形**：`intro_a.tex:37` 已首现（「称为手征 de Rham 复形」），本块 p.295 只作回指，故不加 `\term`。glossary 第 145 行首现列作 ch19a，与导言冲突，未改既有行。
- **vacuum representation 真空表示**：`ch02b.tex:109` 已 `\term` 首现，本块 17.2.10 标题沿用中文，不重复。
- **Harish–Chandra pair**：`intro_b.tex` 已用中文「Harish–Chandra 对」，本块 §17.2 标题与定义沿用，不加 `\term`。
- **Lie algebroid 李代数胚、D-module D-模、torsor 主齐性空间、coinvariant 余不变量、conformal block 共形块、vacuum module 真空模**：glossary 均已有，未重复登记。

**合册注意**：`ch18b.tex:17` 有 `\term{fusion algebra}{融合代数}`，但 ch17a（p.291）更早，属重复首现标记；合册时应保留 ch17a 这一处、删去 ch18b 那一处（本块无法改他块）。

## 5. 原文笔误与疑点（详见 `ch17a-formula-fixes.tsv`）

1. **17.2.10 $N(I)$（p.298）**：$N(I)=\{x\in U(\fg)\mid x\cdot I\in I\}$，正规化子定义应为 $x\cdot I\subset I$，原书印作 $\in$。照排 + 【原文如此】译注（脚注 3）。
2. **章引末段「contangent stack」（p.292）**：应为 cotangent（余切）。译文按原意作「余切叠」，不加行内标记，登记备查。
3. **p.291「moduli space f Mg,n」**：底本文字层把 $\widetilde{\mathfrak M}_{g,n}$ 的宽波浪号断成独立字符，页面图作 $\widetilde{\mathfrak M}_{g,n}$，译文照图，非原书笔误。

## 6. 图表与排版

- 全块 7 页，无浮动体（原书此段无图表），无跨页 display 被截断。
- 编译级别：error 0、undefined 0、missing char 0、Overfull 0。
- 4 条脚注均落在被注段落所在页（第 3、4、6、7 页），无孤行、无跨页。
- `\zhnote` 宏自带【译注】前缀（preamble.tex:166）；本块注 3 采用与 ch01/ch02a 相同的 `\zhnote{【原文如此】…}` 写法，最终显示「【译注】【原文如此】…」，与既有块一致。
- 半直积下标 $\times_{\Aut\OO\ltimes G(\OO)}$ 较长，17.1.10 末行按原书随文断行，未溢出。
- 章标题、节标题、`\para` 加粗段号、三处 `\tag` 右对齐均按 ch16a 版式。

## 7. 未决事项 / 合册注意

1. **块尾**：译稿止于「……并带有自然的李代数胚结构。」ch17b 自 §17.3 起，勿在 ch17a 末尾补内容。
2. **半直积**：$\Der_0\OO\ltimes\fg(\OO)$、$\Aut\OO\ltimes G(\OO)$、$\Der\OO\ltimes\fg(\OO)$ 三处均 `\ltimes`，不可写成 `\rtimes`。
3. **17.2.12 的斜体**：公式内 $g,l$ 与后文 $l$、$\widetilde l$、$l_s$、$\widetilde l_s$ 均为普通斜体，**不是** $\fg$ / `\mathfrak l`；不可全局替换。
4. **$\Ad$ 无宏**：preamble 只有 `\ad`（preamble.tex:126），本块 3 处写作 `\operatorname{Ad}`（$\operatorname{Ad}\rho(\partial_t)$、$\operatorname{Ad}_k(a)$、作用 $\operatorname{Ad}$）。本块未改 preamble；合册若加 `\Ad` 宏可统一替换。
5. **标签**：`ch:17`、`sec:17.1`、`sec:17.2`、`eq:17.2.1`–`eq:17.2.3`、`thm:17.1.1`、`thm:17.1.4`、`thm:17.1.5`、`thm:17.1.8`、`thm:17.1.9`、`thm:17.2.1`、`thm:17.2.5`、`thm:17.2.9`。跨块引用（§9.2、§6.5、§6.2.3、§6.6、§7.1.1、§7.3.8、§7.3.9、§18.5、§A.2.3、§A.3.2、定理 5.5.3、定理 6.6.3、定理 17.3.2、命题 7.3.4、(A.3.5)、[BD3] 第 1 节）均写文字，不用 `\ref`，合册无 ?? 风险。
6. **页数**：原书 9 页对应 check 构建 7 页，属中文排版密度差异，不是漏译。
