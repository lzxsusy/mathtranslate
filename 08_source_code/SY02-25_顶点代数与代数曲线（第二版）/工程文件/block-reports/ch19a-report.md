# ch19a 块交付报告

| 项 | 内容 |
| --- | --- |
| 块 | ch19a（第 19 章章首，§19.1–§19.3） |
| 原书范围 | 第 19 章 pp.329–341（PDF p.341–353） |
| 译稿 | `源码/chunks/ch19a.tex`（806 行） |
| 编译 | `tools/check_chunk.py ch19a`：error 0 / undefined 0 / missing char 0 / Overfull 0；12 页；Underfull 0 |
| 交稿时间 | 2026-11-23 |

## 1. 结构对照

| 原书编号 | 中文标题 / 内容 | 原书页 | 译稿行 |
| --- | --- | --- | --- |
| 章题 | 手征代数 | 329 | 7（`\chapter`，`\label{ch:19}`） |
| — | 章引：$\mathcal{Y}(\cdot,z)$ 的几何意义、$\mathcal{Y}^2$、全书路线图 | 329 | 10–34 |
| §19.1 | 一些层论 | 329 | 36–37 |
| 19.1.1 | 层上的运算：$\boxtimes$、$(\infty\Delta)$、$\Delta_*,\Delta_+,\Delta_!$ | 330 | 42–104 |
| 19.1.2 | 前推与微分算子：不对称性、Taylor 公式、形式完备化 | 330 | 105–128 |
| 19.1.3 引理 | $\Delta_+\mathcal{M}\cong\sigma_{12}^*\Delta_+\mathcal{M}$，局部坐标公式 | 331 | 129–140 |
| 19.1.4 | δ 函数再论：$\omega_Z$、$(\cdot)^r$、(19.1.2)、$\mu_\Omega$、(19.1.3) | 331 | 141–169 |
| 19.1.5 引理 | $\frac{1}{(z-w)^{n+1}}\mapsto\frac{1}{n!}\partial_w^n\delta(z-w)$ 及其微分形式版 | 332 | 190–203 |
| 19.1.6 | 形式分布语言 ↔ 层论语言的词典 | 332 | 205–209 |
| 19.1.7 | 动机：用层论看代数；Lie* 代数的最简例子；$*$-运算的推广 | 332–334 | 211–335 |
| §19.2 | OPE 的层论解释 | 334 | 337–338 |
| 19.2.1 定理 | $\mathcal{Y}^2_x(fA\boxtimes B)=fY(A,z-w)B\bmod V[[z,w]]$，与坐标无关 | 335 | 366–374 |
| 19.2.2 证明 | 化归 $Y(A,z-w)=R(\mu_w)Y(R(\mu_z)^{-1}A,\mu(z)-\mu(w))R(\mu_w)^{-1}$ | 335 | 376–385 |
| 19.2.3 | 整体版本：$\Delta_+\mathcal{V}$ 支在对角线 | 335 | 387–393 |
| 19.2.4 推论 | 一族 $\mathcal{Y}^2_x$ 给出 $X^2$ 上的层态射 $\mathcal{Y}^2$ | 335 | 395–398 |
| 19.2.5 | $\mathcal{Y}^2$ 的水平性：$\partial_z,\partial_w$ 的作用 | 335–336 | 400–428 |
| 19.2.6 命题 | $\mathcal{Y}^2$ 是 $\mathcal{D}$-模同态 | 336 | 430–431 |
| 19.2.7 证明 | 推论 3.1.6 + 平移公理翻译为两条交换性 | 336 | 433–453 |
| 19.2.8 | $\mathcal{Y}^2$ 的对称性：(19.2.2) 与 $e^{(z-w)T}$ | 336 | 455–466 |
| 19.2.9 引理 | $\mathcal{Y}^2=\sigma_{12}\circ\mathcal{Y}^2$ | 336 | 468–471 |
| 19.2.10 | 动点解释：$\widehat\Delta$、$\widehat\pi_i$、(19.2.3) | 336–337 | 473–491 |
| 19.2.11 引理 | $i:\Hom(\mathcal{V}\boxtimes\mathcal{V},\OO\boxtimes\mathcal{V}(\infty\Delta))\to\Hom(\mathcal{V}\boxtimes\mathcal{V}(\infty\Delta),\Delta_+\mathcal{V})$ + 方块图 | 337 | 493–508 |
| 19.2.12 证明 | 中间空间 $b$；$i(a)$ 的单射性与满射性 | 337 | 510–523 |
| 19.2.13 推论 | $\widehat{\mathcal{Y}}$ 即 $\mathcal{Y}^2|_{\widehat\Delta}$ | 337 | 525–527 |
| §19.3 | 手征代数 | 337 | 529–530 |
| — | 开篇：$\mathcal{Y}^\vee_x$、$\mathcal{V}^r$、$\mu=(\mathcal{Y}^2)^r$ | 337 | 532–562 |
| 19.3.1 | $X^3$ 上的层：$\Delta_{123}$、$\Delta_{ij}$、$\mu_{1\{23\}}$ 的五步链与三个复合 | 338–339 | 564–636 |
| 19.3.2 定义 | 手征代数：斜对称、Jacobi、单位（含交换图） | 339 | 638–662 |
| 19.3.3 定理 | 拟共形顶点代数给出 $\mathcal{V}^r$ 上的手征代数结构 | 339 | 664–666 |
| 19.3.4 | Cousin 复形：正合列 (19.3.1) | 339–340 | 668–686 |
| 19.3.5 引理 | $(\Omega,\mu_\Omega)$ 是手征代数 | 340 | 688–689 |
| 19.3.6 证明 | 斜对称 = (19.1.3)；Jacobi = Cousin 复形微分的平方 | 340 | 691–700 |
| 19.3.7 证明 | 定理 19.3.3 的证明：单位、斜对称、Jacobi | 340–341 | 702–781 |
| 19.3.8 注 | 手征 Jacobi ↔ 顶点代数 Jacobi [FLM, FHL]、[HL] | 341 | 783–785 |
| 19.3.9 | 万有手征代数：$V^r_X=\mathcal{V}_X\otimes\Omega_X$、非万有例子 $V_{-h^\vee}(\fg)^r_X$ | 341 | 787–805 |

**块边界**：起点为章首（`\chapter` + `\label{ch:19}`），无须承接前块；终点按原书 p.341 末句在 "For the corresponding chiral algebra we" 处截断，译稿收于「对于相应的手征代数，我们」，末行以 `%` 注释标明截断，ch19b 应自该句宾语续起。

**编号统计**：原书编号项 29 个（19.1.1–19.1.7 七项；19.2.1–19.2.13 十三项；19.3.1–19.3.9 九项），译稿 `\statement`/`\para` 共 29 个，一一对应；带 `\tag` 的编号公式 10 条（19.1.1–19.1.6、19.2.1–19.2.3、19.3.1），与原书一致；无编号 display 公式按原书排作 `\[ \]`。

## 2. 公式核对清单

| 编号 | 原书页 | 内容要点 | 结果 |
| --- | --- | --- | --- |
| 19.1.1 | 330 | $\Res:\Delta_!\mathcal{M}\to\Delta_!\mathcal{M}/\Img(d\otimes1)\simeq\Delta_*\mathcal{M}$ | 逐字核对页面图 p-342，通过 |
| 19.1.2 | 331 | $dz\boxtimes dw\mapsto dz\wedge dw$ | 通过（p-343） |
| 19.1.3 | 331 | $\sigma_{12}\circ\mu_\Omega\circ\sigma_{12}=-\mu_\Omega$ | 通过（p-343） |
| 19.1.4 | 333 | $\mathcal{M}\boxtimes\mathcal{M}\to\Delta_*\mathcal{M}$ | 通过（p-345） |
| 19.1.5 | 333 | $[A_1\otimes f_1(z),A_2\otimes f_2(w)]=[A_1,A_2]\otimes f_1(z)f_2(w)\delta(z-w)dz=[A_1,A_2]\otimes(f_1\cdot f_2)(w)\delta(z-w)dz$ | 通过（p-345，两行 `aligned` 照原书断行） |
| 19.1.6 | 334 | $\Delta_!\mathcal{M}\simeq\Omega\boxtimes\mathcal{M}(\infty\Delta)/\Omega\boxtimes\mathcal{M}$ | 通过（p-346） |
| 19.2.1 | 334 | $Y(A,z-w)\cdot B=\sum_{n\in\Z}(z-w)^{-n-1}A_{(n)}\cdot B$ | 通过（p-346） |
| 19.2.2 | 336 | $Y(A,z-w)B=e^{(z-w)T}Y(B,w-z)A$ | 通过（p-348） |
| 19.2.3 | 337 | $\widehat{\mathcal{Y}}:\mathcal{V}\boxtimes\mathcal{V}\to\OO\boxtimes\mathcal{V}(\infty\Delta)$ | 通过（p-349） |
| 19.3.1 | 339 | $0\to\omega_{X^3}\to\omega_{X^3}(\infty(\cup\Delta_{ij}))\to\bigoplus_{i,j}\Delta_{ij!}\omega_{X^2}(\infty(\cup\Delta_{ij}))\to\Delta_{123!}\Omega\to0$ | 通过（p-351） |

无编号公式重点核对者：19.1.1 的 $\mathcal{M}\boxtimes\mathcal{N}=\pi_1^*\mathcal{M}\otimes_{\OO_{X^2}}\pi_2^*\mathcal{N}$、$\varinjlim\mathcal{M}\boxtimes\mathcal{N}(n\Delta)=j_*j^*(\mathcal{M}\boxtimes\mathcal{N})$、$\Delta_*\mathcal{M}=\mathcal{M}\otimes_{\OO_X}\OO_{X^2}$ 与两个分式定义；19.1.2 的 Taylor 公式；19.1.3 的局部坐标公式（含 $\sum_{m=0}^{k-1}\frac{\partial_w^m\psi\otimes1}{m!(z-w)^{k-m}}$）；19.1.4 的 $x\cdot\tau=-\Lie_\tau(x)$、$\mathcal{F}^r\overset{def}{=}\mathcal{F}\otimes\omega_Z$、$\Delta_!\Omega\simeq\omega_{X^2}(\infty\Delta)/\omega_{X^2}$；19.1.5 的两条 $\mapsto$；19.1.7 的 $\mathcal{M}\otimes_{\OO_X}\mathcal{M}=\Delta^*(\mathcal{M}\boxtimes\mathcal{M})$（页面图为 $\Delta^*$，非 $\Delta_*$）与 $\Delta_*(\mathcal{M})\simeq\Omega\boxtimes\mathcal{M}(\Delta)/\Omega\boxtimes\mathcal{M}$（原书确作 $(\Delta)$，指一阶极点，非笔误）；19.2.5 的两条 $\partial_z,\partial_w$ 作用；19.2.10 的 $\widehat{\mathcal{Y}}$ 与 19.2.12 的 $b(\cdot)$ 极部/系数描述；19.3.1 的五步链与三个复合（含 $\mu_{1\{23\}}=\mu(\mathcal{A}\boxtimes\mu(fB\boxtimes C))$ 中第一个自变量作 $\mathcal{A}$，照原书）；19.3.7 的 $\mu(f(x,y)A\boxtimes B)=-\sigma_{12}\circ\mu(f(y,x)B\boxtimes A)$ 与四行 `aligned` 链。

## 3. 译注清单

| # | 位置 | 落点（原书页） | 依据标注 |
| --- | --- | --- | --- |
| 1 | 19.1.1 末：$\Delta_*$、$\Delta_+$、$\Delta_!$ 三函子的分界（脚注） | p.330 | [来源：原书 p.330] |
| 2 | §19.3 开篇：为何要用 $\mathcal{V}^r=\mathcal{V}\otimes\Omega$（脚注） | p.337 | [来源：原书 p.337] |
| 3 | 19.3.9：万有手征代数的函子性（脚注） | p.341 | [译者按（无外部依据）：…] |

另有 2 处行内【原文如此】（不占脚注）：(19.1.5) 后的 $g_i$ 与式中 $A_i$ 不一致；「借助 (19.1.3) 的同构」应指 (19.1.2)。3 条脚注 / 12 页，密度远低于「每 2–3 页 ≤1 条」的上限。

## 4. 新增术语（已追加至 `工程文件/work/glossary.tsv`，8 条）

external tensor product 外张量积｜skyscraper sheaf 摩天楼层｜Cousin complex Cousin 复形｜Lie* algebra Lie* 代数｜chiral multiplication 手征乘法｜universal chiral algebra 万有手征代数｜partial diagonal 部分对角线｜chiral Jacobi identity 手征 Jacobi 恒等式

（glossary 中 ch19a 预置 3 条：chiral algebra、chiral、chiral de Rham complex；`vertex algebra bundle` 首现已登记为 ch06a；`D-module`、`principal part`、`formal completion`、`de Rham cohomology`、`quasi-coherent` 等既有行未改动。）

## 5. 原文笔误与疑点（详见 `ch19a-formula-fixes.tsv`）

1. **p.333 (19.1.5) 后 «where $g_i\in\fg$»**：式中是 $A_1\otimes f_1(z)$、$A_2\otimes f_2(w)$，文字说明却用 $g_i$。照排，加行内【原文如此；式中的 $A_1,A_2$ 即此处的 $g_1,g_2$】。
2. **p.337 «Via the isomorphism of (19.1.3)»**：此处需要的是 (19.1.2) 给出的 $\Omega\boxtimes\Omega\simeq\omega_{X^2}$；(19.1.3) 是 $\mu_\Omega$ 的斜对称式。照排，加行内【原文如此；此处应指 (19.1.2)】。
3. **p.333 «An $R$-linearLie bracket»**：原文 R-linear 与 Lie 之间漏空格。非公式问题，中文照译，tsv 备查，正文不加标记。

## 6. 图表与排版

- 全块 12 页，无浮动体；两处交换图用 tikzcd 重画（19.2.11 的方块图、19.3.2 单位公理的方块图），未用截图。
- 编译级别：error 0、undefined 0、missing char 0、Overfull 0、Underfull 0。
- 3 条脚注型译注分落 2、8、12 页页底，无孤行；末页仅半页正文（块在此截断），非排版故障。
- 19.3.2 单位公理的交换图原被排到次页顶部、与「下图交换」分家；已在图前加 `\nopagebreak[4]`、并用 `samepage` 包住图与其说明，现图随条目整体落在 p.10 顶部。
- 逐页目视（PyMuPDF 渲染 12 页 PNG）：无 Overfull 竖线、无缺字、行距与首行缩进一致；`\statement` 后接数学之处（如 19.2.5 的 $\mathcal{Y}^2$）未见编号与正文粘连。

## 7. 未决事项 / 合册注意

1. **§19.4 的归属**：任务书写「§19.1–§19.4 全部译出」，但 §19.4（Lie* 代数）起于原书 p.342（PDF p.354），已在 ch19a 的页面范围（pp.329–341）之外，契约 `work/contracts/ch19a.md` 亦只要求 §19.1–§19.3。本块按页面范围与契约收于 §19.3.9；§19.1.7 与 §19.3 中「将在 §19.4 引入 Lie* 代数」的预告原样保留，供 ch19b 接续。
2. **末句截断**：译稿收于「对于相应的手征代数，我们」，ch19b 须以「将……」一类谓语续接（原文："For the corresponding chiral algebra we …"），合册时不要补句号。
3. **花体与斜体之别**（合册勿统一）：$\mathcal{Y}(\cdot,z)$、$\mathcal{Y}_x$、$\mathcal{Y}^2$、$\widehat{\mathcal{Y}}$ 为**花体**（几何运算）；$Y(A,z)$ 为**斜体**（顶点算子）。同理 $\mathcal{V}$（丛）与 $V$（顶点代数）、$\mathcal{M},\mathcal{N},\mathcal{A}$（层）与 $M$（$R$-模）。
4. **上标记号**：$\mathcal{V}^r=\mathcal{V}\otimes\Omega$ 全块用花体 $r$；$D_x^2=\Spec\C[[z,w]]$；$\widehat\Delta$、$\widehat\pi_i$ 用 `\widehat`（原书为宽帽，非 `\hat`）。
5. **「上闭链」**：cocycle 沿用 glossary 既有译法（Čech 上闭链、2-上闭链），19.3.9 的 cocycle condition 作「上闭链条件」，未另立「余循环」。
6. **「前推」与「直接像」并存**：ch14 已用「直接像」译 direct image；本块按原书 push-forward 的字面作「前推」（$\Delta_*,\Delta_+,\Delta_!$），首次出现处以 `\term{push-forward}{前推}` 登记。若合册要统一，需同时改 ch14 与本块。
7. **`\para` 空标题**：19.1.6 原书无小标题，若用 `\para{19.1.6}{}` 会排出「19.1.6. .」，故改用 `\statement{}{19.1.6}{}`；preamble 未改，建议合册时统一修 `\para`。
8. 本块未改 preamble.tex、main.tex 及其他块，未执行任何 git 操作，未把底本 PDF/页面图复制进仓库。
