# 块 03-15 块报告

## 1. 基本数据

| 项 | 值 |
|---|---|
| 底本源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\03-15.txt`（384 行 / 16 343 字节） |
| 输出文件 | `源码/chapters/03-15.tex`（127 行 / 16 816 字符 / 22 431 字节） |
| 原书印刷页 | p.258–p.263（PDF 260–265），共 6 页 |
| 编号段落 | **5**：3.10.3.、3.10.4.、3.10.5.、3.10.6.、3.10.7.（首末与任务书一致） |
| 页标记 | **6**：`% [p.258]` … `% [p.263]`，逐页一次 |
| 带号公式 | 7：3.10.3.1、3.10.4.1、3.10.5.1、3.10.7.1、3.10.7.2、3.10.7.3、3.10.7.4 |
| 脚注 | 4：97、98、99、100（原文脚注号照录，用 `\footnote`） |
| 中文字数 | 2 469（仅计 CJK 汉字，不含标点与 LaTeX 源码） |
| 节 | 3.10 格手征代数与手征幺半群（节标题在上一块 03-14，本块不写 `\section`） |

**关于任务书"编号段落数"的说明**：任务书给 5，与源文一致，无需修正。本块源文行首除 5 个真编号段落外，另有 5 个以数字开头的行（`96If A1, A2 …`、`97To construct one …`、`98Our F^ℓ_X …`、`99We will see …`、`100Recall that …`），它们是**脚注正文的起头**（脚注号紧跟文字，抽取时无空格），不是段落编号，也未计入 5；源文没有把节标题行折到行首的情况。

## 2. 段落清单（逐段一句）

| # | 位置 | 内容 |
|---|---|---|
| 1 | `\srcnum{3.10.3.}` p.258 | θ-数据：把 (3.10.2.1) 推广到非交换情形，以 θ-数据取代 $T^\vee_X$-主齐性空间 |
| 2 | `\bdhead{定义.}` p.258 | θ-数据 $(\kappa,\lambda,c)$ 的定义，及 (i) 结合性、(ii) 扭曲交换性两条公理 |
| 3 | 无号 p.259 | 由 (ii) 得超线 $\lambda^\gamma$ 的奇偶性 $=\kappa(\gamma,\gamma)\bmod 2$；典范同构 $\OO_X\simeq\lambda^0$ |
| 4 | 无号 p.259 | $\kappa$-扭曲 θ-数据；全体构成群胚 $\mathcal{P}^\theta(X,\Gamma)$，及其 Picard 群胚结构与乘积公式 |
| 5 | 无号 p.259 | $\mathcal{P}(X,\Gamma):=\mathcal{P}^\theta(X,\Gamma)^0$ 是 Picard 子群胚，每个 $\kappa$-分支是 $\mathcal{P}(X,\Gamma)$-主齐性空间 |
| 6 | 无号 p.259 | θ-数据的 étale 局部性 ⇒ $X_{\mathrm{ét}}$ 上 Picard 群胚的层 $\mathcal{P}^\theta(\Gamma)$ |
| 7 | `\bdhead{引理.}` p.259 | (i) (3.10.3.1) 典范等价 $\mathcal{P}(X,\Gamma)\simeq\operatorname{Tors}(X,T^\vee)$；(ii) 各 $\kappa$-分支非空，$\mathcal{P}^\theta(\Gamma)^\kappa$ 是中性 $T^\vee$-gerbe |
| 8 | `\bdhead{证明.}` p.259 | (i) $N(\theta)=\sum\lambda^\gamma$、$\Spec N(\theta)$ 是 $T^\vee$-主齐性空间；(ii) 造中心超 $\mathbb{G}_m$-扩张 $\Gamma^\epsilon$ 与半形式线丛 $\omega^{\otimes1/2}$ |
| 9 | `\bdhead{注.}` p.259 | (i) 范畴 $\mathcal{P}^\theta(X)$ 及其对称幺半结构；(ii) $\Aut(\Gamma)$-作用、等变 θ-数据与对称 θ-数据的刚性 |
| 10 | `\srcnum{3.10.4.}` p.259 | 定理 (3.10.4.1)：Picard 群胚的典范等价 $\mathcal{P}^{Heis}(X,\Gamma)\simeq\mathcal{P}^\theta(X,\Gamma)$ |
| 11 | 无号 + `证明` p.260 | 等价与 $\Aut(\Gamma)$-作用相容；证明路线（3.10.5–3.10.8 的分工） |
| 12 | `\srcnum{3.10.5.}` p.260 | (i) $T^\vee_X$-模预备：$\OO_X[\Gamma]\hookrightarrow\FF^\ell_X\twoheadrightarrow\OO_X[\Gamma]$、$\overset{F}{\otimes}$ 张量范畴、$\Gamma$-分次、(3.10.5.1)、子模 $N_0$ |
| 13 | 无号 p.260 | (ii) 对偶 $\FF^{\ell*}$-模图像：ind-概形 $\Spec\FF^{\ell*}_X$、投影到 $\Gamma_X$、按支撑刻画 $N_0$ 与 $N^\gamma$ |
| 14 | `\srcnum{3.10.6.}` p.261 | 从格代数到 θ-数据：$\lambda^\gamma_A:=A^{\ell\gamma}_0$、$\kappa_A$ 为 ope 在对角线处的零点阶、$c_A$ 为最高 Taylor 系数 |
| 15 | 无号 p.261 | 与 $\overset{F}{\otimes}$-积相容（$\kappa_A+\kappa_B$、$c_A\otimes c_B$），有逆 ⇒ $\kappa_A<\infty$、$c_A$ 为同构 |
| 16 | `引理` + `证明` p.261 | $(\kappa_A,\lambda_A,c_A)$ 是 θ-数据；用三重 ope 的零点阶证 $\kappa_A$ 双线性、对称，并证 $c_A$ 结合、扭曲交换 |
| 17 | 无号 p.261 | Picard 函子 $A\mapsto\theta_A$ 全忠实，右逆留到 3.10.8 |
| 18 | `\srcnum{3.10.7.}` p.261–262 | $\mathcal{D}iv(X)$、$\Gamma$-除子、$\lambda$ 上的因子化结构定义 (i)(ii)、$\operatorname{Pic}^f(\mathcal{D}iv(X,\Gamma))$ |
| 19 | `命题` + `证明` p.262–263 | (3.10.7.1) $\operatorname{Pic}^f(\mathcal{D}iv(X,\Gamma))\simeq\mathcal{P}^\theta(X,\Gamma)$；构造 $i^\gamma$、(3.10.7.2)、忠实性、(3.10.7.3)、(3.10.7.4) 与 $\Gamma$ 任意时的化归，末以 $\square$ 收 |

## 3. 公式与记号处理

- 7 个带号公式全部用 `\begin{equation*}\tag{...}`，编号与源文逐字一致（注意 3.10.7.x 在源文里是 `\tag` 行在公式**上方**的排版，本译按 `equation*` 正常位置排）。
- 花体：书中 Picard 群胚为花体 $\mathscr{P}$，$\mathcal{D}iv$ 亦为花体 D。**preamble 未加载 mathrsfs，`\mathscr` 会编译失败**，故一律用 `\mathcal{P}`、`\mathcal{D}`（`\DD iv`）；`\mathcal{H}om` 直接写出（preamble 的 `\Hom` 是正体）。
- jet 概形按页面图作 $\mathcal{T}^\vee_X:=\Spec\FF^\ell_X$（花体 T 加 $\vee$；对偶 Hopf 代数是 $\mathcal{F}^\ell_X$，**上标是 ℓ 不是 ∨**），并保留书中的 $\mathscr{D}\mathcal{T}^\vee_X$ 语义（写作 $\mathcal{D}_X$-概形）。
- $\overset{F}{\otimes}$ 与相邻块 03-14 写法一致；$\xrightarrow{\sim}$ 表示 $\overset{\sim}{\to}$。
- (3.10.7.2) 的 $\boxtimes$ 在原书为大号运算符且无线标，按上下文补 `\underset{i\in I}{\boxtimes}`。
- 正文中的 $\theta$ 一律写 `$\theta$-数据`，不出现 Unicode θ（符合 STYLE_GUIDE §5.6）。

## 4. 存疑 / 校记（页码 + 公式号）

1. **p.258，定义 (i)**：源文第二个结合性态射作
   $c^{\gamma_1+\gamma_2,\gamma_3}(c^{\gamma_1,\gamma_2}\otimes\id_{\lambda^{\gamma_3}})$，
   第一个作 $c^{\gamma_1,\gamma_2+\gamma_3}(\id_{\lambda^{\gamma_1}}\otimes c^{\gamma_2,\gamma_3})$ —— 此处第一项下标正确。
2. **p.262，(i)（无公式号）**：印刷本作
   $c_{D_1,D_2+D_3}(\id_{\lambda_{D_3}}\otimes c_{D_1,D_2})$，按上下文应为 $\id_{\lambda_{D_1}}\otimes c_{D_2,D_3}$；**已照印刷本照录**，并在该句后加行内注释 `% 原文如此：…`。这是原书笔误，不是翻译改动。
3. **p.260，3.10.5(i)**：张量积 $\overset{F}{\otimes}$ 的截面条件按印刷本作
   $\delta_M\otimes\id_N,\ \id_N\otimes\delta_M$（数学上疑应为 $\id_M\otimes\delta_N$），照录未改。
4. **(3.10.7.2)**：原式 $\boxtimes\lambda^{\gamma_i}$ 无下标，补 $i\in I$（见上）。
5. **p.263，脚注 100**：`demanding Nm_{D/Z} to be multiplicative with respect to D` 译作"要求 $\operatorname{Nm}_{D/Z}$ 关于 $D$ 是可乘的"；此处 `multiplicative` 是 SGA 4 的术语用法，译法待核。

## 5. 图表处理

本块**没有交换图、没有图表**：源文六页全为正文、公式与脚注，故未使用 `tikzcd`，也没有 `% DIAGRAM-MISSING`。

## 6. 新术语（术语表中没有，建议译名；供 Lead 合并）

| english | 建议中译 | 依据 / 备注 |
|---|---|---|
| super line bundle | 超线丛 | 首现括注；与"超线 $\epsilon^\gamma$"区分 |
| θ-datum | θ-数据 | 原书术语，θ 保留 |
| Picard groupoid / subgroupoid | Picard 群胚 / Picard 子群胚 | Picard 保留 |
| torsor | 主齐性空间 | 表内已有，首现括注 torsor |
| half-forms | 半形式 | $\omega^{\otimes1/2}$ 即半形式线丛 |
| commutator pairing | 换位子配对 | $\Gamma\times\Gamma\to\mathbb{G}_m$ |
| transport of structure | 结构搬运 | 范畴论惯用 |
| neutral gerbe | 中性 gerbe | 表内 gerbe 保留 |
| norm functor / norm homomorphism | 范函子 / 范同态 | $\operatorname{Nm}_{D/Z}$ |
| multiplicative (w.r.t. $D$) | 可乘的 | 待核，见 §4.5 |
| effective divisor | 有效除子 | — |
| Cartier divisor | Cartier 除子 | 保留 Cartier |
| order of zero | 零点阶 | — |
| top Taylor coefficient | 最高 Taylor 系数 | — |
| triple ope | 三重 ope | ope 照 3.5.10 保留 |
| product pairing | 乘积配对 | $\Z$ 上的乘法配对 |
| group ind-$X$-scheme | 群归纳-$X$-概形 | ind-scheme 表内为"归纳概形" |
| discrete module structure | 离散模结构 | — |
| factorization structure | 因子化结构 | factorization 表内为"因子化" |
| commutativity constraint | 交换性约束 | 幺半范畴惯用 |
| jet scheme | jet 概形 | jet 表内保留 |

## 7. 与源文 / 其他块的不一致处（已核对，均有意为之）

1. **脚注 96 未译**：源文件第 20–23 行残留脚注 96 正文（`If A1, A2 are commutative lattice algebras…`），但其锚点在 **3.10.2**（属块 03-14），已由 `03-14.tex:172` 的 `\footnote{若 $A_1,A_2$ 是交换格代数…}` 覆盖，故本块不重复翻译，以免全书重复出注。
2. **与 03-14 的记法差异（供 Lead 决定是否全书统一）**：
   - 本块按印刷本用正体 `\operatorname{Tors}`、`\operatorname{Pic}^f`、`\operatorname{Ext}`、`\operatorname{Nm}`；03-14 用 $\mathcal{T}ors$。
   - 本块按页面图保留花体 $\FF^\ell_X$、$\mathcal{T}^\vee_X$；03-14 作 $F^\ell_X$、$\mathcal{J}T^\vee_X$（$\mathcal{J}$ 应即花体 T 的误认）。
   - 若要统一，建议以页面图为准（花体），改动量：本块 `\FF` 出现 30 处、`\mathcal{T}` 出现 13 处；03-14 相应位置 3 处。本块未改动他人 chunk。
3. **页界落点**：p.262 起于定义句中 `isomorphism $c_{D_1,D_2}\cdots$`，页标记只能落在句中（`指派` 与 `一个同构` 之间）；p.263 起于 `assigns to $\mathcal{L}\in\operatorname{Pic}(X)$…`，译文用行尾 `%` 吃掉换行空格，保证"反函子把"不被拆出空格。
4. **块尾**：止于 3.10.7 证明末的 $\square$（印刷 p.263 第 7 行）。源文页尾另有 `100Recall that…` 的脚注正文与 3.10.8 的开头，但 3.10.8（PDF 265 中部起）属**下一块**，本块不含；脚注 100 已随其锚点译入。
5. 原文 `3.10.5. Preliminaries on $T^\vee_X$-modules` 中的 `latice`（p.261 `From latice algebras`）为原书拼写错误（应为 lattice），译文按"格代数"处理，不另注。

## 8. 自检结果

| 检查 | 命令 / 方法 | 结果 |
|---|---|---|
| 编号段落数 | `grep -c '\\srcnum'` | **5** ✓（= 任务书 5；3.10.3.–3.10.7.） |
| 页标记数 | `grep -o '% \[p\.[0-9]*\]' \| sort -u \| wc -l` | **6** ✓（258–263 全覆盖，每页一次） |
| Markdown 围栏 | `grep -c '```'` | **0** ✓ |
| preamble 污染 | 查 `\documentclass`/`\usepackage`/`\newcommand` | **无** ✓ |
| 环境配对 | `\begin`/`\end` 计数 | `equation*` 7:7 ✓，无其他环境 |
| 花括号平衡 | 逐字符扫描（跳过 `\{`/`\}`） | 净深 0 ✓ |
| `$` 成对 | 计未转义 `$` | 806 个（偶）✓ |
| 双反斜杠 | 全文查 `\\` | 0 ✓ |
| 英文残留 | 查 `the `、` of the `、` is a `、` we have ` 等 | 0 ✓ |
| Unicode 数学符号 | 全文扫描 | 0 ✓（θ 已改 `$\theta$`） |
| 实际编译 | 把 `preamble.tex` + 本块复制到临时目录，`xelatex` 编 `probe.tex` | **通过**：0 error，输出 4 页，中文/公式/脚注/$(\square)$ 均正常（临时目录已删，未污染工程） |

**结论**：块 03-15 已按任务书完成，编号段落、页标记、公式编号与源文一一对应；无跳过内容、无 `% TODO`、无 `% DIAGRAM-MISSING`。
