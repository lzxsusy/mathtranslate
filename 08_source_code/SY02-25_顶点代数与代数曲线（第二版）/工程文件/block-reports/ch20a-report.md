# ch20a 块交付报告

| 项 | 内容 |
| --- | --- |
| 块 | ch20a（第 20 章开头，§20.1–§20.3） |
| 原书范围 | 第 20 章 pp.351–362（底本 PDF p-363–p-374） |
| 译稿 | `源码/chunks/ch20a.tex`（651 行，汉字 7 772 个） |
| 编译 | `tools/check_chunk.py ch20a`：error 0 / undefined 0 / missing char 0 / Overfull 0；10 页；Underfull 0 |
| 交稿时间 | 2026-11-23 |

## 0. 范围说明（与任务书的差异）

任务书写「原书 pp.351–362，§20.1–§20.4」，但底本 `ch20a.txt` 与契约
`工程文件/work/contracts/ch20a.md` 都只到 §20.3：文字层止于 p.362 中段 §20.3.8 的
"more precisely, the restriction of the"，p.362 之后即 §20.4（属 ch20b）。本块按原书
编号全译 **§20.1–§20.3**（20 个编号项，20.1.1–20.3.8）；§20.4 不在本块，交付时请勿按
任务书的「§20.4」核验缺漏。

## 1. 结构对照

| 原书编号 | 中文标题 / 内容 | 原书页 | 译稿行 |
| --- | --- | --- | --- |
| 章题 | 因子化 | 351 | 8（`\chapter`，`\label{ch:20}`） |
| 章导语 2 段 | 因子化代数由 Beilinson–Drinfeld [BD4] 引入；本章路线图 | 351 | 11–30 |
| §20.1 | 因子化代数 | 351 | 31–34 |
| 20.1.1 注 | 纤维维数沿对角除子「减少」；无限生成层不受上半连续性约束 | 352 | 92–100 |
| 20.1.2 | 用任意有限集 $I$ 标号；$\Delta_{J/I}$、$j_{J/I}$、$U^{J/I}$ 的定义 | 353 | 102–114 |
| 20.1.3 定义 | 因子化代数：三条公理 ＋ 单位 | 353 | 116–134 |
| 20.1.4 注 | $\mathcal V_n\hookrightarrow\mathcal V^{\boxtimes n}$ 的极点截面层；遗忘函子忠实 | 353 | 136–143 |
| 20.1.5 | Ran 空间 $\mathcal R(X)$；三变量形式幂级数论证；可缩；半群结构 | 353–354 | 145–166 |
| §20.2 | 因子化代数与手征代数 | 354 | 168–174 |
| 20.2.1 | 因子化联络：$p_1^*\mathcal V\to\mathcal V_2\leftarrow p_2^*\mathcal V$ 给出平坦联络 | 355 | 205–231 |
| 20.2.2 | 典范分解；式 (20.2.1)；$\mu$ 的斜对称与 Jacobi 恒等式 | 355 | 233–269 |
| 20.2.3 注 | 标准分解正合三角 $i_+i^!M\to M\to j_+j^!M$（[GM]） | 355 | 271–281 |
| 20.2.4 | 从手征代数到因子化代数：$\mathcal A_2=\ker\mu$、$\mathcal V_2=\mathcal A_2\otimes\omega_{X^2}^{-1}$、正规序 | 356 | 283–314 |
| 定理 20.2.5 [BD4] | 因子化代数范畴 ≃ 手征代数范畴；$\mathcal V_2=\ker\mathcal Y^2$ | 356 | 316–322 |
| 20.2.6 | 关联函数与手征同调；$C\cong\Gamma_\nabla$、$H\cong H^{\mathrm{top}}_{\mathrm{dR}}$、$H=H^0_{\mathrm{dR}}(\mathcal R(X),\mathcal V_\bullet)$ | 356–357 | 324–354 |
| 20.2.7 讨论 | $\mathcal V$ 忠实、$\mathcal V,\mathcal V_2$ 全忠实、$\mathcal V_2,\mathcal V_3$ 已是等价；$\mathcal D$-模结构是推论；非线性类比 | 357 | 356–374 |
| §20.3 | Grassmann 簇与因子化空间 | 358 | 376–381 |
| 定理 20.3.1 [BL2] | 局部坐标 $z$ 把 $\mathcal Gr$ 与二元组 $(\mathcal P,\phi)$ 的模空间 $\mathcal Gr_x$ 等同 | 358 | 396–400 |
| 20.3.2 | 三元组 $(\mathcal P,s,\phi)$；$R$ 值函子；$\mathcal Gr_x=G(\mathcal K_x)/G(\OO_x)$；$\Aut_x\times_{\Aut\OO}\mathcal Gr$；$\widehat{\mathcal M}_G(X)$、$\mathcal M_G(X)$ | 358–359 | 402–451 |
| 20.3.3 | $\mathcal Gr$ 作为 ind-概形：ind-有限型严格 ind-概形、形式光滑、既约性 | 359 | 453–462 |
| 20.3.4 | 交换情形：$\mathcal K^\times/\OO^\times=\Z$、$\mathcal Gr(R)=\Z\times(\mathcal K/\OO)$、除子、阿代尔、$\Pic(X)$ 双重商、Hecke 作用、点碰撞 | 359–361 | 464–550 |
| 20.3.5 | Beilinson–Drinfeld Grassmann 簇 $\mathcal Gr_{X,n}$；$x_1\ne x_2$ 的乘积分解；缩小 $X$ 不变 | 361–362 | 552–607 |
| 定义 20.3.6 | 因子化空间 $\mathcal G_X$ | 362 | 609–621 |
| 命题 20.3.7 | $\mathcal Gr_{X,I}\to X^I$ 构成因子化空间 | 362 | 623–625 |
| 20.3.8 | 因子化空间的单位与联络；$\mathcal G_\bullet\to\mathcal R(X)$；$1_I$；$s\boxtimes 1_1$ 延拓；晶体/分层（块末截断） | 362 | 627–651 |

**块边界**：起点为章首（`\chapter`），无须承接前块。终点按原书 p.362 在
"more precisely, the restriction of the" 处截断，译稿收于「……更确切地说，」，末行为
`% 块末：句子未完，ch20b 从此处接续（原书 p.362）。`；ch20b 应自「……的（限制）」一类
名词短语续起，合册时不要给本块末句补句号。

**编号统计**：原书编号项 20 个（20.1.1–20.1.5、20.2.1–20.2.7、20.3.1–20.3.8）。译稿
`\statement` 5 个（20.1.3、20.2.5、20.3.1、20.3.6、20.3.7）、`\para` 14 个、无标题
编号粗体段 1 个（20.1.2，写法 `\par\medskip\noindent\textbf{20.1.2.}~`，同 ch02b/ch08a/ch11），
合计 20，与原书一一对应。带 `\tag` 的编号公式 1 条（(20.2.1)）；无编号 display 21 条。
5 个 `\stmtlabel`：`def:20.1.3`、`thm:20.2.5`、`thm:20.3.1`、`def:20.3.6`、`prop:20.3.7`。

## 2. 公式核对清单

| 编号 | 原书页 | 内容要点 | 结果 |
| --- | --- | --- | --- |
| (20.2.1) | 355 | $0\to\mathcal V_2\to\mathcal V\boxtimes\mathcal V(\infty\Delta)\xrightarrow{\mathcal Y^2}\Delta_+\mathcal V\to0$ | 逐字核对页面图 p-367，通过 |

无编号式逐条对照页面图核对（重点如下，均通过）：

- p-364：$\mathcal V_{x,x}\simeq\mathcal V_x$；$x\ne y$ 时 $\mathcal V_{x,y}\simeq\mathcal V_x\otimes\mathcal V_y$；
  $\mathcal V_{\{x_i\}}=\mathcal V_{\{y_j\}}\otimes\mathcal V_{\{z_k\}}$；$\mathcal V_2|_\Delta\simeq\mathcal V$；
  $\mathcal V_2|_{X^2\setminus\Delta}\simeq\mathcal V\boxtimes\mathcal V|_{X^2\setminus\Delta}$；
  单位延拓式 $\mathcal V\simeq\OO_X\boxtimes\mathcal V|_\Delta\to\mathcal V_2|_\Delta\simeq\mathcal V$。
- p-365：$\Delta^*_{J/I}\mathcal V_{X,J}\to\mathcal V_{X,I}$；
  $j^*_{J/I}\mathcal V_{X,J}\to j^*_{J/I}(\underset{i\in I}{\boxtimes}\mathcal V_{X,p^{-1}(i)})$
  （preamble 无 `\bigboxtimes`，用 `\underset` 排下标，未改公式内容）。
- p-366：$\mathcal Y^2(f(z,w)A\boxtimes B)=f(z,w)Y(A,z-w)\cdot B\bmod\mathcal V[[z,w]]$
  （花体 $\mathcal Y^2$ 与斜体 $Y$ 严格区分，见译注 #2）；$\mu:\mathcal A\boxtimes\mathcal A(\infty\Delta)\to\Delta_!\mathcal A$。
- p-367：$\mathcal Y^2:\mathcal V\boxtimes\mathcal V(\infty\Delta)\to\Delta_+\mathcal V$；
  $p_1^*\mathcal V=\mathcal V\boxtimes\OO_X\to\mathcal V_2\leftarrow\OO_X\boxtimes\mathcal V=p_2^*\mathcal V$。
- p-368：$\mathcal A_2=\ker\mu\subset\mathcal A\boxtimes\mathcal A(\infty\Delta)$；
  $\mathcal V_2=\mathcal A_2\otimes\omega_{X^2}^{-1}$；$\mathcal V_2|_\Delta\simeq\mathcal V$；
  定理 20.2.5 的 $\{\mathcal V_I\}\mapsto\{\mathcal A=\mathcal V^r,\mu,\Omega_X\to\mathcal A\}$。
- p-369：$C(X,x,V)\cong\Gamma_\nabla(X^n,\mathcal V_n^*)$；$H(X,x,V)\cong H^{\mathrm{top}}_{\mathrm{dR}}(X^n,\mathcal V_n^r)$；
  $H(X,x,V)=H^0_{\mathrm{dR}}(\mathcal R(X),\mathcal V_\bullet)$（$n\ge2$）。
- p-370：$\mathcal Gr=G(\mathcal K)/G(\OO)$，$\mathcal K=\C((z))$、$\OO=\C[[z]]$；定理 20.3.1 的 $(\mathcal P,\phi)$。
- p-371：$\mathcal Gr_x=G(\mathcal K_x)/G(\OO_x)$；$\mathcal Gr_x\simeq\Aut_x\times_{\Aut\OO}\mathcal Gr$；
  $\widehat{\mathcal M}_G(X,x)\simeq G(\mathcal K_x)_{\mathrm{out}}\backslash G(\mathcal K_x)$；
  $\mathcal M_G(X)\simeq G(\mathcal K_x)_{\mathrm{out}}\backslash G(\mathcal K_x)/G(\OO_x)$。
- p-372：$\mathcal Gr(R)=\Z\times(\mathcal K/\OO)$（$R=\C[\epsilon]/(\epsilon^2)$）；
  $\operatorname{ord}_{x_i}(\phi)\in\mathcal K_{x_i}^\times/\OO_{x_i}^\times(\C)=\Z$；
  $\mathbb A_F=\prod'_{x\in X}\mathcal K_x$；$\OO_F=\prod_{x\in X}\OO_x$；
  $\Pic(X)=\C(X)^\times\backslash\mathbb A_F^\times/\OO_F^\times$；$\Z\ni n:\mathcal L\mapsto\mathcal L(nx)$。
- p-373：$V_{\sqrt{N}\Z}$、$V_k(\fg)$；
  $\mathcal Gr_{X,n}=\{(\mathcal P\in\mathcal M_G(X),\{x_1,\dots,x_n\}\in X^n,\phi\ \text{——}\ \mathcal P|_{X\setminus\{x_1,\dots,x_n\}}\ \text{的平凡化})\}$；
  $\mathcal Gr_{X,x_1,x_2}\simeq\mathcal Gr_{X,x_1}\times\mathcal Gr_{X,x_2}$；$\mathcal Gr_{X,x}=\mathcal Gr_{X\setminus\{x_i\},x}$。
- p-374：$\mathcal Gr_{X,\{x_i\}}\simeq\mathcal Gr_{X,\{y_j\}}$；
  $\{x_i\}=\{y_j\}\coprod\{z_k\}$（原书用 `\coprod`，照排）；定义 20.3.6 的
  $\mathcal G_{X,J}|_{U^{J/I}}\to\prod_{i\in I}\mathcal G_{X,p^{-1}(i)}|_{U^{J/I}}$。

## 3. 译注清单（5 条，均为脚注型 `\zhnote`）

| # | 位置 | 落点（原书页） | 依据标注 |
| --- | --- | --- | --- |
| 1 | 20.1.1 纤维维数「减少」与上半连续性 | p.352 | [来源：原书 p.352 §20.1.1] |
| 2 | §20.2 花体 $\mathcal Y^2$ 与斜体 $Y$ 之别 | p.354–355 | [来源：原书 p.354 §20.2、p.355 §20.2.2；第 19 章 §19.2] |
| 3 | 20.2.2 (20.2.1) 两端：层 = 核 + 像 | p.355 | [来源：原书 p.355 §20.2.2] |
| 4 | 20.3.4 $\Z=\mathcal K_x^\times/\OO_x^\times$ 即阶（次数） | p.360 | [来源：原书 p.360 §20.3.4] |
| 5 | 20.3.5 「缩小 $X$ 不影响 $\mathcal Gr_{X,x}$」 | p.361 | [来源：原书 p.361 §20.3.5] |

五条均为易错点/点拨/直觉，渲染后每条 ≤3 行，未复述原文；10 页 5 条，密度符合
「每 2–3 页 ≤1 条」的上限（5 条 / 10 页）。除第 2 条引第 19 章（原书他章）外，均只
引原书本节页码，无外部依据，未使用「译者按（无外部依据）」。

## 4. 新增术语（3 条；本块写作范围限四文件，**未写入** `glossary.tsv`，请合册时追加）

| 英文 | 中文 | 条级 | 出现处 |
| --- | --- | --- | --- |
| Ran space | Ran 空间 | A | §20.1.5（p.353），`\term{Ran space}{Ran 空间}` |
| chiral homology | 手征同调 | A | §20.2.6（p.357），`\term{chiral homology}{手征同调}` |
| adèles | 阿代尔 | A | §20.3.4（p.360），`\term{adèles}{阿代尔}` |

另建议补登（全书已用、glossary 未列）：`factorization space 因子化空间`（导论、ch20a
§20.3 反复出现，本块未重复 `\term`）；`Chiral homology group 手征同调群` 可并入
`chiral homology` 条。`affine Grassmannian 仿射 Grassmann 簇`、`Grassmannian`、
`formal disc`、`punctured disc`、`transition function`、`lattice vertex algebra`、
`Heisenberg vertex algebra` 均已在库，未重复登记。

## 5. 原文笔误与疑点（详见 `ch20a-formula-fixes.tsv`）

1. **p.356 §20.2.4 记号混用**：$\mathcal V_2=\mathcal A_2\otimes\omega_{X^2}^{-1}$ 用 $\omega_{X^2}$，
   而同节前文与 §20.2.2 一律用 $\Omega_X$。疑为同一典范层的两种记号（非公式错误），
   照排，tsv 备查，不加行内标记。
2. **p.361 $\mathcal Gr_{X,x}=\mathcal Gr_{X\setminus\{x_i\},x}$**：左端下标只写一个点 $x$，
   右端却用 $x_i$（条件 $x_i\ne x$）。原书行文如此，照排；译文用「当 $x_i\ne x$ 时」交代。
3. **p.373 的 "$\phi$ − trivialization"**：原书用连字符式破折号，中文排作「$\phi$ ——
   …的平凡化」，非笔误，tsv 备查。

全块未发现影响数学内容的确定性笔误，故正文未加【原文如此】标记，tsv 仅 3 条备查项。

## 6. 图表与排版

- 全块 10 页，无浮动体（原书此段无图表），无跨页 display 被截断；`Overfull 0`、`Underfull 0`。
- 5 条 `\zhnote` 均为脚注型，分别落在 p.2、p.3、p.4、p.8、p.9，均在本页页底，无孤行、无跨页。
- 五个 `\statement`（定义 20.1.3、定理 20.2.5、定理 20.3.1、定义 20.3.6、命题 20.3.7）按
  ch14 范式紧接 `\stmtlabel`；定理/命题正文照原书排斜体（`\emph`）。
- 定理 20.2.5、定理 20.3.1 的原始文献标号 `[BD4]`、`[BL2]` 排于编号之后（`~[BD4]`）。
- `\eqref{eq:20.2.1}` 只用于本块自定义的 (20.2.1)；其余跨块引用（第 18/19 章、§20.4.4、
  定理 19.2.1、定理 18.1.6、§19.3.4、注 19.4.15、§A.1.2、§A.2 等）均为文字编号，未用 `\ref`，
  合册不会出 `??`。

## 7. 未决事项 / 合册注意

1. **末句截断**：译稿收于「……更确切地说，」，ch20b 须以名词短语续接；合册不要补标点、
   不要改动本块末行注释。
2. **记号铁律**（ch20b 及后文沿用）：
   - 花体 $\mathcal V$ 是层/顶点代数丛，斜体 $V$ 是顶点代数本体；花体 $\mathcal A$ 是手征代数，
     斜体 $A$ 是元素。二者不可互换。
   - 花体 $\mathcal Y^2$ 是因子化粘合给出的运算，斜体 $Y$ 是顶点算子（§20.2、定理 19.2.1）。
   - $\mathcal Gr$ 是「花体 G ＋ 斜体 r」，不是 `\mathcal{G}r` 的统一写法；$\mathcal G_X$ 是因子化空间；
     $\mathcal G_{\mathrm{out}}$、$\mathcal M_G(X)$、$\widehat{\mathcal M}_G(X,x)$ 各有其形。
   - $\mathcal K=\C((z))$、$\OO=\C[[z]]$（本块用 `\mathcal K` 与 `\OO`，与 preamble 的
     `\KK`/`\OO` 同形），$K_x$（点处的商域）不排花体时仅在与 $G(\mathcal K)$ 并列处出现，
     已在译文中显式写出 $\mathcal K_x$。
3. **术语**：见 §4，需在合册时追加 glossary 3 条；`factorization space` 建议一并补登。
4. **§20.4 归属**：本块不含 §20.4；任务书写的「§20.1–§20.4」应理解为 ch20a+ch20b 合计。
5. **渲染坑**：本机 poppler 缺 Adobe-GB1 语言包，`pdftoppm`/`pdftotext`/`convert_file` 会把中文
   整页丢字（日志不报 missing char）；核版请用 `mutool draw` 或 PyMuPDF。本块已用 PyMuPDF
   逐页目视 10 页：无溢出、无缺字、itemize 与 display 位置正常。
