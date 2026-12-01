# ch04 交稿报告

块 id：`ch04`　原书 pp.63–74（PDF pp.75–86）　第 4 章 算子乘积展开的应用
源文件：`源码/chunks/ch04.tex`（415 行）　交稿日期：2026-11-23

## 1. 编译与规模

| 项 | 结果 |
| --- | --- |
| `tools/check_chunk.py ch04` | error 0、missing char 0、undefined 0 |
| Overfull \hbox | 0 |
| Underfull \hbox | 1（4.4.2 末段 badness 1194，checker 不计，未改） |
| 成品页数 | 11 页（`_build/ch04/check_ch04.log` 的 `Output written`；check_chunk 打印的「页数 ?」是长路径换行所致，不可信） |
| 编号公式 | 15 个：(4.1.1)(4.1.2)(4.2.1)–(4.2.4)(4.4.1)–(4.4.3)(4.5.1)–(4.5.6) |
| 译注 `\zhnote` | 5 条（4 页起每 2–3 页 1 条，符合密度要求） |
| 新术语 | 8 条（见 §6） |

## 2. 结构对照

| 原书 | 本块 |
| --- | --- |
| p.63 章首 3 段无编号导言 | `\chapter{算子乘积展开的应用}\label{ch:4}` 后 3 段 |
| §4.1（p.63–65） | `\section{与顶点代数相伴的李代数}\label{sec:4.1}`；`\para{4.1.1}`；`\statement{定理}{4.1.2}`；`\statement{证明}{4.1.3}`；`\para{4.1.4}{注}` |
| §4.2（p.65–69） | `sec:4.2`；`\para{4.2.1}`；`\statement{命题}{4.2.2}`；`\statement{证明}{4.2.3}`；`\statement{引理}{4.2.4}`；`\para{4.2.5}`；`\para{4.2.6}`；`\para{4.2.7}{注}` |
| §4.3（p.69–70） | `sec:4.3`；`\para{4.3.1}`；`\statement{引理}{4.3.2}`；`\statement{证明}{4.3.3}` |
| §4.4（p.70–72） | `sec:4.4`；`\statement{定理}{4.4.1}`；`\statement{证明}{4.4.2}`；`\para{4.4.3}{应用}` |
| §4.5（p.72–74） | `sec:4.5`；`\statement{定理}{4.5.1}`；`\statement{证明}{4.5.2}`；`\para{4.5.3}{$n$ 点函数}`；`\statement{定理}{4.5.4}`；`\statement{证明}{4.5.5}`；`\para{4.5.6}{泛函实现}` |
| §4.6（p.74） | `sec:4.6` 两段 |

跨章引用一律写成字面编号（命题 3.3.7、公式 (3.3.12)、推论 3.1.6、引理 1.1.4、引理 2.2.3,(3)、Dong 引理 2.3.4、定理 2.3.11、公式 (2.3.8)、注 3.1.5、推论 3.3.5、§11.2.3、定义 1.3.4、公式 (2.4.5)、公式 (3.3.1)、方程 (1.2.3)、定理 3.2.1、§16.1、OPE (2.3.2)、§10.5、命题 10.5.3、§5.7.2、公式 (2.5.5)、§3.4.8、§3.4.2、§1.4、§10.3），不写 `\ref`，故 undefined 为 0。本块内同样不 `\ref`，只加 `\label`。

## 3. 公式核对清单（全部回页面图逐符号核对，页图为最终依据）

| 编号 | 原书页 | 核对要点 |
| --- | --- | --- |
| 无编号 | 63 | $\partial=T\otimes\Id+\Id\otimes\partial_t$ |
| (4.1.1) | 64 | $(TA)_{[n]}=-nA_{[n-1]}$ |
| (4.1.2) | 64 | $[A_{[m]},B_{[k]}]=\sum_{n\ge0}\binom{m}{n}(A_{(n)}\cdot B)_{[m+k-n]}$；上标的 $m$、下标的 $k$ 与 $m+k-n$ 三处索引关系逐一核过 |
| (4.2.1) | 66 | 正规序乘积：$\delta(z-w)_-$ 配 $A(z)B(w)$，$\delta(z-w)_+$ 配 $B(w)A(z)$ |
| (4.2.2) | 67 | $\Res_{z=0}(z-w)^n\frac{1}{m!}\partial_w^m\delta(z-w)=\delta_{n,m}$（初稿漏译整段，见 §7.1，已补） |
| (4.2.3) | 67 | 引理 4.2.4：第二项是 $(A(w)_{(m)}C(w))$，不是 $(m-1-j)$；括号位置照图 |
| (4.2.4) | 68 | $A(w)_{(m)}{:}B(w)C(w){:}=\Res_{z=0}(z-w)^m[A(z),{:}B(w)C(w){:}]$ |
| (4.4.1) | 70 | 张成向量 $a^{\alpha_1}_{(j_1)}\cdots a^{\alpha_m}_{(j_m)}|0\rangle$，$j_i<0$ |
| (4.4.2) | 71 | 系数 $\frac{1}{(-j_1-1)!\cdots(-j_m-1)!}$；$\partial_z^{-j_1-1}a^{\alpha_1}(z)\cdots$ |
| (4.4.3) | 72 | $c=1-6(p-q)^2/pq$，$p,q>1$，$(p,q)=1$；`def` 上标照排 |
| (4.5.1)–(4.5.2) | 72 | $n$ 点函数与 $\sigma$ 置换的展开；系数环 $\C[[z_1,\dots,z_n]][(z_i-z_j)^{-1}]_{i\ne j}$ |
| (4.5.3)–(4.5.4) | 73 | 集合式 $\{f_{A_1,\dots,A_m}\in\C[[z_1,\dots,z_m]][(z_i-z_j)^{-1}]_{i\ne j}\mid 1\le m\le n,\ A_i\in V\}$；断行处 `\mid` 与 `\{` 对齐 |
| (4.5.5)–(4.5.6) | 74 | 海森堡情形 $\omega_n=\langle\varphi,b(z_1)\cdots b(z_n)|0\rangle$；自举条件分母 $(z_i-z_j)^2$、末尾 `+ regular` 译作「+ 正则项」 |

其余无编号式（$A(w)_{(m)}B(w)\overset{\mathrm{def}}{=}\cdots$、$C_m(w)=A(w)_{(m)}B(w)$、交换子公式、两个 Res Res 双行式、二项式展开、$(x-w)^k\delta(x-w)_\pm=\mp(x-w)^{k-1}$、$\int P(f,f',\dots)\varphi\,dt$、$\int{:}P(J^a,\partial_zJ^a,\dots){:}\varphi\,dz$、$\widetilde U(U(V))=\varprojlim U(U(V))/I_N$、$Y[A_{(-1)}B,z]-{:}Y[A,z]Y[B,z]{:}$、$Y[A,z]=\sum A_{[n]}z^{-n-1}$、$a^\alpha(z)$ 与 $J^a(z)$ 的展开、$[T,\partial_z^nY]=\partial_z^{n+1}Y$、$Y_1/Y_2$ 两式、$(e^{\alpha_m}_{-1})^{k+1}v_k$、条件 (2) 的融合式与系数环、条件 (3) 的 $\partial_{z_i}$ 式、$\prod_{i<j}(z_{\sigma(i)}-z_{\sigma(j)})^{N_{ij}}$ 式）均逐字对图照排，未加、未删任何符号（不补乘号、不约分、不改下标大小写）。

## 4. 原文笔误（照排 + `\zhnote`【原文如此】+ 登记）

| # | 原书页 | 内容 | 处理 |
| --- | --- | --- | --- |
| 1 | 67 | $C_j(w)=\widetilde Y(A,w)_{(m)}\widetilde Y(B,w),\ m\ge0$：下标 $j$ 与 $m$ 不一致 | 照排，脚注 2 |
| 2 | 68 | 归纳步大式左端 $\widetilde Y(A,w)_{(m)}\widetilde Y(J^a_nC,w)$，右端改用 $\widetilde Y(J^a_nv_k,w)$ 与 $\widetilde Y(B,w)$ | 照排，脚注 3（说明 $B$ 即左端 $C$，$J^a_nv_k$ 为次数 1 单项式） |
| 3 | 71 | $Y_1(a,z)=Y_2(A,z)$ 首变量小写 $a$ | 照排，脚注 4 |
| 4 | 73 | $f(A)=\varphi,Y(A,z)|0\rangle$ 缺左尖括号 $\langle$ | 照排，脚注 5（给出读法） |
| 5 | 73 | $Y(A,z)|0\rangle|_{Z=0}=A$ 下标大写 $Z$ | 照排，并入脚注 5 |

明细见 `工程文件/block-reports/ch04-formula-fixes.tsv`（5 行）。

## 5. 译注清单（5 条）

1. **（4.1.1 后）** 方括号下标 $A_{[n]}$ 是抽象空间 $U'(V)$ 中的元素，圆括号下标 $A_{(n)}$ 是 $\End V$ 中的算子，二者由线性映射对应但不可混同，$(TA)_{[n]}$ 与 $(TA)_{(n)}$ 分属两边。［译者按（无外部依据）：据本节记号约定］
2. **（4.2.5）** $C_j$ 笔误说明（见 §4 第 1 条）。
3. **（4.2.5 归纳步）** 记号不一致说明（见 §4 第 2 条）。
4. **（4.4.2）** $Y_1(a,z)$ 笔误说明（见 §4 第 3 条）。
5. **（4.5.3）** $f(A)$ 缺括号与大写 $Z$ 的读法（见 §4 第 4、5 条）。

均 ≤4 行，均带 `[来源：…]` 或 `[译者按（无外部依据）：…]`。

## 6. 新增术语（已追加到 `工程文件/work/glossary.tsv` 末尾，均为 A 级、首现 ch04）

| 英文 | 中文 | 依据 |
| --- | --- | --- |
| strong reconstruction theorem | 强重构定理 | 原书 §4.4 定理 4.4.1 |
| local completion | 局部完备化 | 原书 §4.2.7；沿用 [FF7] 术语 |
| local functional | 局部泛函 | 原书 §4.2.7 |
| bootstrap condition | 自举条件 | 原书 §4.5.3；定理 4.5.1 条件 (2) |
| functional realization | 泛函实现 | 原书 §4.5.6 |
| simple vertex algebra | 单顶点代数 | 原书 §4.4.3 |
| complete topological algebra | 完备拓扑代数 | 原书 §4.2.1 |
| horizontality condition | 水平性条件 | 原书 §4.5.3；定理 4.5.1 条件 (3) |

## 7. 疑点与未决事项

1. **已补的漏译**：初稿漏掉 p.67 的整段（恒等式 (4.2.2) 及「若 $A(z),B(z)$ 相互局部，则 $C_m(w)=A(w)_{(m)}B(w)$」）。复核时以源文 pp.67–68 与页面图对照发现，已补回并重编（现 11 页不变，见 §3）。
2. **§4.3 的结合代数记号**：原书始终写 $\widetilde U(V)$，未用 $A(V)$；本译按原书，仅在标题与行文中译作「与顶点代数相伴的结合代数」。若后续章节（ch05a）引入 $A(V)$ 记号，需要在此加一条跨块呼应说明。
3. **$\pi^*$（§4.5.6）** 指海森堡顶点代数 $\pi$ 的对偶，不是笔误；已按原样保留。
4. **术语首现年份不一致**：`n-point function`、`correlation function` 在 glossary 中首现标 `ch10a`，但 ch04 已实际首现；按纪律未改旧行，建议主任统一。
5. **唯一的 Underfull**（4.4.2 末段，badness 1194）不影响指标，未改文字。
6. **页数依赖**：11 页是 `check_chunk` 单独编译 ch04 的结果（`\setcounter{chapter}{3}`）。并入 `main.tex` 后因前后章浮动体与页码可能变为 10 或 12 页，报告以本块单独编译为准。

## 8. 纪律自查

- 只写了 `源码/chunks/ch04.tex`、`工程文件/block-reports/ch04-report.md`、`工程文件/block-reports/ch04-formula-fixes.tsv`、`工程文件/work/handoff/ch04.md`；`工程文件/work/glossary.tsv` 仅末尾追加 8 行。
- 未改 `preamble.tex`、`main.tex`、其他块、任何既有 `\label`；未新增 `\newcommand`/`\def`。
- 未做 git 操作；未把底本 PDF 或页面图复制进仓库（核对用的裁切图在仓库外的临时目录）。
- 排版修正均为局部：`\begingroup … \endgroup` 内设 `\interfootnotelinepenalty=10000`，防止脚注跨页拆断；不改页边距、不调字号、不手动 `\vspace`。
