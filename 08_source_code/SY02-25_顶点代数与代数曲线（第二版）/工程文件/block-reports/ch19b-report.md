# ch19b 块交付报告

| 项 | 内容 |
| --- | --- |
| 块 | ch19b（第 19 章 §19.4–§19.7，含 §19.3.9 末句的谓语承接） |
| 原书范围 | pp.342–350（PDF p.354–362） |
| 译稿 | `源码/chunks/ch19b.tex`（597 行） |
| 编译 | `tools/check_chunk.py ch19b`：error 0 / undefined 0 / missing char 0 / Overfull 0 / Underfull 0；8 页 |
| 交稿时间 | 2026-11-23 |

**范围说明**：任务书初稿写「§19.5–§19.7」，契约 `work/contracts/ch19b.md` 写 §19.4–§19.7。经 lead 确认（2026-11-23），§19.4 无人认领，由本块补入。**本块实际覆盖 §19.4–§19.7，契约页范围以 pp.342–350 为准。** 本块不写 `\chapter`，首句直接承接 ch19a 停在 p.341 的半句「对于相应的手征代数，我们」。

## 1. 结构对照

| 原书编号 | 中文标题 / 内容 | 原书页 | 译稿行 |
| --- | --- | --- | --- |
| — | 承接段：$\mathfrak z(\widehat\fg)^r_X=\Fun_X\otimes\Omega_X$、$\Op_{{}^{L}\fg}(X)$ 的射流解释、正则 ${}^L\fg$-oper $\rho$、$h_\rho$、商 $V_\rho(\fg)^r$、纤维 $V_\rho(\fg)=V_\rho(\fg)^r\otimes\Omega_X^{-1}$、另例 §20.5.7 | 342 | 8–29 |
| §19.4 | Lie* 代数 | 342 | 31–32 |
| — | 开篇：共形代数 $\rightsquigarrow$ 带平坦联络的向量丛 $\mathcal{L}$；命题 16.1.16 给出 $\mathcal{Y}_{x,-}$ | 342 | 34–42 |
| 19.4.1 定理 | $\mathcal{Y}^2_-:\mathcal{L}\boxtimes\mathcal{L}\to\Delta_+\mathcal{L}$，公式 (19.4.1) | 342 | 44–55 |
| 19.4.2 注 | 与顶点代数 $\mathcal{Y}^2$ 的区别：$Y$ 是 Laurent 级数，$\mathcal{Y}^2_-$ 只在 $\mathcal{L}\boxtimes\mathcal{L}$ 上有意义 | 342 | 57–62 |
| 19.4.3 定义 | Lie* 代数：$\mu_-:\mathcal{A}\boxtimes\mathcal{A}\to\Delta_!\mathcal{A}$ + 斜对称 + Jacobi | 342 | 64–75 |
| 19.4.4 引理 | 手征代数的 $\mu$ 限制到 $\mathcal{A}\boxtimes\mathcal{A}$ 得 Lie* 代数 | 342 | 77–82 |
| 19.4.5 | 由共形代数得到 Lie* 代数：$(\mathcal{Y}^2_-)^r$、定理 19.3.3 的证法 | 343 | 84–88 |
| 19.4.6 定理 | $\mathcal{L}^r$ 承载 Lie* 代数结构；$\mathcal{V}^r$ 情形 | 343 | 90–93 |
| 19.4.7 | de Rham 上同调：复形 $0\to\mathcal{A}^l\xrightarrow{d}\mathcal{A}^l\otimes\Omega\to0$、$\mathcal{A}^l\otimes\Theta\to\mathcal{A}^l$、de Rham 分解 | 343 | 95–116 |
| 19.4.8 定义 | de Rham 层 $h(\mathcal{A})=\mathcal{A}/(\mathcal{A}\cdot\Theta)\simeq\mathcal{H}^1_{\mathrm{dR}}(\mathcal{A}^l)$（脚注 2） | 343 | 118–128 |
| 19.4.9 定理 | $h(\mathcal{L}^r)$ 的三条性质 | 343 | 130–141 |
| 19.4.10 证明 | $h(\mu_-)$、$[\,,\,]$、(19.4.2)、形式完备化 $\widehat\Delta$ 与 $\widehat\pi_2$ | 344 | 143–179 |
| 19.4.11 | 由手征代数得到李代数：$h(\mathcal{V}^r)\boxtimes\mathcal{V}^r(\infty\Delta)\to\Delta_*\mathcal{V}^r$ | 344 | 181–189 |
| 19.4.12 命题 | $h(\mathcal{V}^r)(D^\times_x)$、$h(\mathcal{V}^r)(\Sigma)$ 及其作用、$h(\mathcal{V}^r)(D^\times)\simeq U(V)$ | 344 | 191–201 |
| 19.4.13 | $U(\mathcal{V}_x)$ 与 $U_\Sigma(V)$：$\mathcal{Y}^\vee_{x,-}$、(6.5.3) | 345 | 203–234 |
| 19.4.14 推论 | $U_\Sigma(V)\to U(\mathcal{V}_x)\xrightarrow{\mathcal{Y}^\vee_x}\End\mathcal{V}_x$ | 345 | 236–243 |
| 19.4.15 注 | 正规序的手征解释：$:s:=h\boxtimes\id(\mu(s/(z-w)))$ | 345 | 245–259 |
| 19.4.16 引理 | $:A\boxtimes B:$ 与 $:A(z)B(z):|0\rangle|_{z=0}$ 一致 | 345 | 261–267 |
| §19.5 | 手征代数上的模 | 346 | 269–270 |
| 19.5.1 定义 | 模 $(\mathcal{R},a)$ 及两条公理（含交换图；脚注 3） | 346 | 272–308 |
| 19.5.2 命题 | $i_{x!}(\mathcal{M}_x)$ 是 $\mathcal{V}^r$-模 | 346 | 310–312 |
| 19.5.3 证明 | $a^M_x(\imath_z(A)\otimes f(z)dz,B)=Y_M(A,z)B\otimes f(z)dz\bmod M[[z]]dz$ | 346 | 314–323 |
| 19.5.4 | 扭模：$H$、$\mathring C$、$\mathring X$、$\mathcal{A}^{\mathring C}=\mathring C\times_H\mathcal{A}$ | 346–347 | 325–343 |
| §19.6 | 整体 Kac–Moody 代数与 Virasoro 代数 | 347 | 345–349 |
| 19.6.1 | Kac–Moody 代数：$\widehat\fg_x=\Aut_x\times_{\Aut\OO}\widehat\fg$、(19.6.1)、(19.6.2)、$H^0(D^\times_x,\Omega/d\OO)\simeq\C$ | 347 | 351–412 |
| 19.6.2 命题 | $h(\mathcal{G}^r_k)$ 两条：商描述与 $D^\times_x$ 上的 $\Aut_x$-扭 | 348 | 414–422 |
| 19.6.3 | Virasoro 代数：$\Vir_x$、不分裂的原因、(19.6.3)、$\Vir^*_1$ 与射影联络（脚注 4） | 348 | 424–460 |
| — | (19.6.4)、$vir_c$、$\mathcal{L}^r_c$、命题 19.6.4 | 349 | 462–493 |
| 19.6.5 | 仿射曲线上的截面：$\widehat\fg_x=h(\mathcal{G}^r_k)(D^\times_x)$、(19.6.5)、$\fg_{out}(x)$、$U_\Sigma(\Vir_c)=h(\mathcal{V}ir^r_c)(\Sigma)$、(19.6.6) | 349–350 | 495–584 |
| §19.7 | 书目注记：[BD4]、[Gai]、[HL]、[BMS, BS, Wi] | 350 | 586–597 |

**块边界**：起点无 `\chapter`，首行即谓语「有 $\mathfrak z(\widehat\fg)^r_X=\Fun_X\otimes\Omega_X$」，与 ch19a 末句「对于相应的手征代数，我们」合成一句，**合册时不得补句号或重写引导句**；终点为 §19.7 末句「Virasoro 代数与 Kac–Moody 代数的层在 [BMS, BS, Wi] 中被考虑。」（第 20 章由后续块另起）。

**编号统计**：原书编号项 25 个（19.4.1–19.4.16 十六项；19.5.1–19.5.4 四项；19.6.1–19.6.5 五项），其中 19.4.10、19.5.3 是原书编号的「证明」，按原书排作 `\statement{证明}{19.4.10}{}`、`\statement{证明}{19.5.3}{}`；19.4.2、19.4.5、19.4.7、19.4.11、19.4.13、19.4.15、19.5.4、19.6.1、19.6.3、19.6.5 是带小标题的编号条目，用 `\para`。译稿 `\statement`/`\para` 共 25 个，与原书一一对应；带 `\tag` 的编号公式 8 条（19.4.1、19.4.2、19.6.1–19.6.6），与原书一致。

## 2. 公式核对清单

| 编号 | 原书页 | 内容要点 | 结果 |
| --- | --- | --- | --- |
| 19.4.1 | 342 | $\mathcal{Y}^2_-(A\boxtimes B)=\mathcal{Y}_-(A,z-w)\cdot B\ \operatorname{mod}V[[z,w]]$ | 逐字核对页面图 p-354，通过（照原书用正体 $V$，与 ch19a 定理 19.2.1 的 $\operatorname{mod}V[[z,w]]$ 一致） |
| 19.4.2 | 344 | $h(\mathcal{L}^r)\boxtimes\mathcal{L}^r\to\Delta_*\mathcal{L}^r$ | 通过（p-356） |
| 19.6.1 | 347 | $0\to\OO\to\mathcal{V}_k(\fg)_{\le1}\to\fg\otimes\Theta\to0$ | 通过（p-359，照原书作 $\OO$ 而非 $\OO_X$） |
| 19.6.2 | 347 | $0\to\Omega\to\mathcal{V}_k(\fg)^r_{\le1}\to\fg\otimes\OO\to0$ | 通过（p-359） |
| 19.6.3 | 348 | $0\to\OO_X\to\mathcal{V}ir_{c,\le1}\to\Omega_X^{-2}\to0$ | 通过（p-360，花体 $\mathcal{V}ir$ 照排） |
| 19.6.4 | 349 | $0\to\Omega\to\mathcal{V}ir^r_{c,\le1}\to\Theta\to0$ | 通过（p-361） |
| 19.6.5 | 349 | $H^0(\Sigma,\Omega/d\OO)\to H^0(D^\times_x,\Omega/d\OO)$ | 通过（p-361） |
| 19.6.6 | 350 | $\mathcal{A}_{out}\to\Vir\widehat\otimes\OO_{\widehat{\mathfrak M}_{g,1}}$ | 通过（p-362，$\Vir$ 用正体宏，$\widehat{\mathfrak M}_{g,1}$ 用 `\widehat` 宽帽） |

无编号公式重点核对者：19.4.3 的两条公理 $\mu_-=-\sigma_{12}\circ\mu_-\circ\sigma_{12}$ 与 $(\mu_-)_{1\{23\}}=(\mu_-)_{\{12\}3}+(\mu_-)_{2\{13\}}$；19.4.7 的两个复形与 $\mathcal{A}^l\otimes\Theta\to\mathcal{A}^l,\ a\otimes\xi\mapsto\xi\cdot a$；19.4.8 的 $h(\mathcal{A})=\mathcal{A}/(\mathcal{A}\cdot\Theta)\simeq\mathcal{H}^1_{\mathrm{dR}}(\mathcal{A}^l)$；19.4.9(3) 的 $\Lie(L)_+\cong h(\mathcal{L}^r)(D)$、$\Lie(L)\cong h(\mathcal{L}^r)(D^\times)$；19.4.10 的 $h(\mu_-):h(\mathcal{L}^r)\boxtimes h(\mathcal{L}^r)\to\Delta_*h(\mathcal{L}^r)$ 与 $[\ ,\ ]:h(\mathcal{L}^r)\otimes h(\mathcal{L}^r)\to h(\mathcal{L}^r)$；19.4.13 的 $\mathcal{Y}^\vee_x(s)=\Res_x\langle\mathcal{Y}_x,s\rangle$；19.4.15/19.4.16 的正规序两式；19.5.1 的公理与交换图（tikzcd 重画）；19.5.3 的 $a^M_x$ 公式；19.5.4 的 $\mathcal{A}^{\mathring C}=\mathring C\times_H\mathcal{A}$；19.6.1 的 $\mathcal{G}_k\overset{def}{=}\Aut_X\times_{\Aut\OO}v_k(\fg)$ 与 $0\to\C K\to\widehat\fg_x\to\fg\otimes\mathcal{K}_x\to0$；19.6.3 的 $\mathcal{L}_c\overset{def}{=}\Aut_X\times_{\Aut\OO}vir_c$；19.6.5 的 $\fg_{out}(x)=\fg\otimes\C[X\setminus x]$、$U(\mathcal{V}ir_{c,x})=h(\mathcal{V}ir^r_c)(D^\times_x)$。

## 3. 译注清单

| # | 位置 | 落点（原书页） | 依据标注 |
| --- | --- | --- | --- |
| 1 | 承接段末：为何 $V_\rho(\fg)^r$ 不能来自顶点代数（「万有」二字的分量） | p.342 | [来源：原书 p.342 本段与 §19.3.9 的对照] |
| 2 | 定义 19.4.8 后：de Rham 函子 $h$ 是整套机制的枢纽 | p.343 | [来源：原书 p.343–344，定义 19.4.8 与定理 19.4.9(1)] |
| 3 | 19.5.1 第一条公理：$f(z,y,z)$ 照排，加【原文如此】 | p.346 | [来源：原书 p.346 与 p.339 式 (19.3.1)] |
| 4 | 19.6.3 末：Virasoro 扩张不分裂 vs 仿射情形有残数配对的典范补空间 | p.348 | [来源：原书 p.348 与 §8.2.1] |

4 条脚注 / 8 页，密度约每 2 页 1 条，符合「每 2–3 页 ≤1 条」。脚注分落第 1、2、4、6 页页底，无孤行。

## 4. 新增术语（已追加至 `工程文件/work/glossary.tsv`，5 条）

de Rham sheaf de Rham 层｜module over a chiral algebra 手征代数上的模｜chiral algebra ideal 手征代数理想｜global Kac–Moody algebra 整体 Kac–Moody 代数｜global Virasoro algebra 整体 Virasoro 代数

（`Lie* algebra` 已在 ch19a 预登记；本块在 19.4.3 正式定义处以 `\term` 首标，因 ch19a 正文未标。`oper`、`projective connection`、`residue pairing`、`affine Kac–Moody algebra`、`Virasoro algebra` 等既有行未改动。）

## 5. 原文笔误与疑点（详见 `ch19b-formula-fixes.tsv`，3 行）

1. **p.346 (19.5.1) 第一条公理的第一个自变量 «$f(z,y,z)$»**：同式另两处作 $f(x,y,z)$、$f(y,x,z)$，§19.3.2 的公理亦作 $f(x,y,z)$。照排，脚注 3 标【原文如此】。
2. **p.342 «$\mathcal{L}^*_{\mathcal{K}_x/\mathcal{L}^*_{\mathcal{O}_x}}$»**：页面图把商排在下标层，而 p.345 同一式（19.4.13 开篇）把商排在基线层，§16.1.16 亦为两个层之商。按 p.345 与 §16.1.16 排作 $\mathcal{L}^*_{\mathcal{K}_x}/\mathcal{L}^*_{\mathcal{O}_x}$，行内不标，tsv 备查。
3. **p.345 (19.4.15) 的 $A$ 与 $\mathcal{A}$**：同一注中先写 $(A=\mathcal{V}^r,\ \mu=(\mathcal{Y}^2)^r)$，随后又用花体 $\mathcal{A}$ 指同一对象。照排，行内不标（花体＝层、正体＝向量空间之别见报告 §7）。

## 6. 图表与排版

- 全块 8 页，无浮动体；19.5.1 的交换图用 tikzcd 重画（未用截图），未加 `samepage` 亦未漂移。
- 编译级别：error 0、undefined 0、missing char 0、Overfull 0、Underfull 0。
- 逐页目视（poppler `pdftoppm` 渲染 8 页 PNG；**本机 pdfium / Ghostscript 渲染本工程 PDF 时中日韩字形全空白，poppler 正常**，ch19a 与 main.pdf 同样如此，属本机渲染器问题）：无溢出竖线、无缺字、行距与首行缩进一致；`\statement` 后接数学处未出现编号与正文粘连。
- 19.5.1 第一条公理原排作「项目符号 + 独立行间公式」，符号独占一行；已改为行内公式跨行书写，符号与公式首行同行（原书亦如此）。
- 独立编译时因本块无 `\chapter`，节号显示「18.4–18.7」；合册后（ch19a 的 `\chapter` 已把 chapter 计数置 19）为 19.4–19.7，属 check_chunk 的固有行为，未加 `\setcounter` 之类的补丁。

## 7. 未决事项 / 合册注意

1. **首句承接**：`ch19b.tex:8` 起首「有 $\mathfrak z(\widehat\fg)^r_X=\Fun_X\otimes\Omega_X$」，与 ch19a 末行「对于相应的手征代数，我们」连读成句；合册时不要在两块之间补句号、空行或重写引导语。
2. **花体与正体之别**（合册勿统一）：$\mathcal{Y}_{x,-}$、$\mathcal{Y}^2_-$、$\mathcal{Y}^\vee_{x,-}$、$\mathcal{Y}^\vee_x$ 为**花体**（几何运算）；$Y(A,z)$、$Y_M(A,z)$ 为**正体/斜体**（顶点算子）。$\mathcal{V}$（丛）与 $V$（顶点代数）、$\mathcal{L}$（丛）与 $L$（共形代数）、$\mathcal{A}$（层）与 $A$（顶点代数中的向量）同理。
3. **Virasoro 的两种字形**：Lie 代数本体用 `\Vir`（=$\mathrm{Vir}$：$\Vir$、$\Vir_x$、$\Vir^*_1$）；丛/层用花体 $\mathcal{V}ir$（$\mathcal{V}ir_c$、$\mathcal{V}ir_{c,\le1}$、$\mathcal{V}ir^r_{c,\le1}$）。原书 p.348 起混排两种字形，本块按「代数正体、丛花体」区分，未统一。
4. **宽帽**：$\widehat\fg$（仿射代数）、$\widehat\Delta$、$\widehat\pi_2$、$\widehat{\mathfrak M}_{g,1}$、$\widehat{\mathfrak M}'_{g,1}$、$\mathcal{V}ir\widehat\otimes\OO$ 一律 `\widehat`（与 ch17b 的 `\widetilde{\mathfrak M}_{g,1}` 不同：本块按页面图用宽帽，合册时若统一字形需同时改 ch17b）。
5. **圆圈记号**：19.5.4 的 $\mathring C,\mathring X,\mathring\nu$ 用 `\mathring{}`；原书为字母上方小圆圈，非点。
6. **$\Op$**：$\Op_{{}^{L}\fg}(X)$ 沿用 ch18b 的前置左上标写法 `\Op_{{}^{L}\fg}`，未改成 `\Op_{\!{}^{L}\fg}` 之类。
7. **`\para` 与无标题条目**：19.6.4 前的「这里 $\mathcal{A}_{out}$ 是 $\widehat{\mathfrak M}_{g,1}$ 上的层……」不是编号项，按原书随文排出；本块所有编号项均有小标题或断言类型，未遇到 ch19a 的 `\para` 空标题问题。
8. 本块未改 preamble.tex、main.tex 及其他块，未执行任何 git 操作，未把底本 PDF/页面图复制进仓库。
