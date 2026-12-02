# SY02-77（几何 Langlands 猜想 III）W9 语义审校报告

- 工程：`08_source_code/SY02-77_几何Langlands猜想III_抛物诱导相容性`
- 窗口：W9（ch07–ch14，8 节）
- 产物：`analysis/audit_windows/SY02-77_W9.tsv`（19 行，status 全 open）
- 日期：2026-12-02；审校：W9
- 未改动任何 `.tex`，未 `git commit`

## 0. 结论

审完 ch07–ch14 全部 8 节、2492 个译块（源块 2494），逐段对照原文。共 **A 2 条、B 6 条、C 11 条、hold 0**。

A 两条都在 ch09，性质相同：**限定语「的连通子范畴」「的最终余连通子范畴」被吃掉**，把「某子范畴上的断言」读成「整个范畴上的断言」，命题被加强到不成立。翻译整体质量高：ch07/ch09/ch11/ch12 的公式串与原文完全一致（44、111、472、361 串，逐字比对），ch08、ch10 的差异经逐串核对只是语序换位与公式拆并，**无符号、上下标、编号改动**；定理/命题编号与 `\ref` 全部对应，量词与否定辖域未见系统性错误。

## 1. 范围与段数

| 节 | 源行 | 译行 | 源块 | 译块 | 本窗口 TSV 行 |
|---|---|---|---|---|---|
| ch07 | 435 | 411 | 99 | 99 | 4（C 4） |
| ch08 | 1352 | 1340 | 367 | 367 | 3（B 2、C 1） |
| ch09 | 555 | 530 | 163 | 163 | 4（A 2、B 2） |
| ch10 | 1197 | 1148 | 312 | 312 | 2（C 2） |
| ch11 | 1481 | 1445 | 442 | 442 | 1（C 1） |
| ch12 | 1650 | 1601 | 361 | 361 | 4（B 2、C 2） |
| ch13 | 1150 | 1150 | 228 | 228 | 0 |
| ch14 | 2093 | 2074 | 522 | 520 | 1（C 1） |
| 合计 | — | — | 2494 | 2492 | 19 |

ch13 无独立缺陷行：其唯一术语问题（「松弛有单位」）并入 ch09:263 的 B 条，涉及位置写在 issue 列（ch13:327、455、706）。八节均非全注释节，无「跳过」。

## 2. A/B/C 计数

| 级 | 数 | 分布 |
|---|---|---|
| A | 2 | ch09 ×2 |
| B | 6 | ch08 ×2、ch09 ×2、ch12 ×2 |
| C | 11 | ch07 ×4、ch08 ×1、ch10 ×2、ch11 ×1、ch12 ×2、ch14 ×1 |

按性质分：漏译/限定语丢失 2（A）、术语不统一 6（B）、句法/词序/增译/残留英文 11（C）。

## 3. 最严重 3 条

### A1 生成子范畴的限定语丢失（`源码/chunks/ch09.tex:196`，源 ch09:208-211）

- 原文：`the connective subcategory of $\IndCoh^*((\MOp^\Mmf_{\cG,\cP^-})^\wedge_\mf)$ is generated under colimits by the essential image of the connective subcategory of $\IndCoh^*(\MOp^\Pmf_{\cG,\cP^-})$ along the functor`
- 译文：「事实上，`$\IndCoh^*((\MOp^\Mmf_{\cG,\cP^-})^\wedge_\mf)$` 由 `$\IndCoh^*(\MOp^\Pmf_{\cG,\cP^-})$` 的连通子范畴沿下述函子的本质像在余极限下生成」
- 问题：被生成的对象是**该范畴的连通子范畴**，译文主语成了整个 `$\IndCoh^*$`。非连通对象不能由连通对象的余极限生成，命题被加强且不成立。
- 改法：补回 `的连通子范畴`（见 TSV fix 列）。

### A2 等价的一侧被缩写，且「一对子范畴」写成「两族」（`ch09.tex:395-398`，源 ch09:413-416）

- 原文：`induces an equivalence between the eventually coconnective subcategory of $R_\cG^\Op\mod^{\on{fact}}(…)$ and the eventually coconnective subcategory of $(\Gamma^\IndCoh(\Op^\mer_\cG,-)\otimes \on{Id})(R^\Op_\cG)\mod^{\on{fact}}(\Rep(\cG))$`
- 译文：「…在如下**两族**子范畴之间诱导等价：`$R_\cG^\Op\mod^{\on{fact}}(…)$` 的最终余连通子范畴 与 `$(\Gamma^\IndCoh(…)\otimes \on{Id})(R^\Op_\cG)\mod^{\on{fact}}(\Rep(\cG)).$`」
- 问题：第二侧「的最终余连通子范畴」整段丢失，右端以句点收尾，读成「最终余连通子范畴 ≃ 整个模范畴」；「两族」也是原文所无（原文是 between A and B 的一对）。
- 改法：两侧都补「的最终余连通子范畴」，「两族」改「两个」。

### B1 parahoric 子群被译成「抛物子群」（`ch08.tex:1016`，源 ch08:1019；另 1184、1244）

- 原文：`Let $I_{P,\ul{x}}\subset \fL^+(G)_{\ul{x}}$ be the parahoric subgroup corresponding to $P$.`
- 译文：「设 `$I_{P,\ul{x}}\subset \fL^+(G)_{\ul{x}}$` 为对应于 `$P$` 的**抛物子群**。」
- 问题：parahoric 子群是仿射 Hecke 意义下的对象，与同章真正的抛物子群 P 撞名（ch08:946「一般抛物子群的情形」指 P=B 的抛物子群），读者会把 `$I_{P,\ul{x}}$` 误当成代数群 `$P$` 的子群。全书 parahoric 共 7 处，全在 ch08（1184、1244 同病，1244 还把 `adapted to the parahoric setting` 译成「已适配抛物子群情形」）。

## 4. 术语

已按 glossary 与全书用频核对（`ops_grep` 全库计数，均只统计 `源码/chunks/ch*.tex`）：

| 术语 | 现状 | 判定 |
|---|---|---|
| parahoric subgroup | 「抛物子群」全 ch08（7 处） | **B**：与 parabolic（抛物子群）撞名 |
| cohomological amplitude | 「幅度」8（ch09 5、ch23 2、ch25 1）／「上同调振幅」5（ch08 4、ch24 1） | **B**：8:5 分裂；ch09:24 的 zhnote 自称「全节统一」，只统了本章 |
| lax unital | 「松弛带单位」38（ch05 6、ch06 8、ch07 4、ch08 5、ch14 9、ch15 4、ch21 2）／「松弛有单位」25（ch04 13、ch09 1、ch11 4、ch13 3、ch24 4） | **B** |
| constant term | 「常数项」31 处以上（ch01 18、ch10 14、ch13 5…）／「常项」仅 ch12:166、ch17 | **B** |
| cohomological shift | 「上同调平移」31（ch01 2、ch02 6、ch10 5、ch19 14…）／「上同调移位」8（ch12 2、ch17 6） | **B** |
| unipotent radical | 「幂幺根」5（ch01 2、ch04 2、ch05 1）／「单幂根」1（ch08:1094） | **B** |
| tautological | 「自然的」ch10:211、331；「显然的」ch09:393、400；「平凡地」ch12:622 | C（未单列 B，见 TSV 第 14 行） |

核对无问题的项：factorization→因子化（沿用 W2 结论，本窗口无回退）、Eisenstein 级数、常数项函子 `$\on{CT}$`、相容性（compatibility）、抛物子群（parabolic）、Levi 子群、Iwahori 子群；`$\Bun_P$`、`$\LS_G$`、`$\Op_G$` 等记号一律不译；identification→等同为全工程惯例（源 34 处／译 36 处），只报语序问题（ch07:63）。

## 5. 引用抽核（5 条）

ch07–ch14 内**没有** `for a proof see [N]` 型句式（全 8 节 `proof` 共 24 处，指向的都是本文内部 `\secref`），因此不存在「定理 X 的证明见 [N]」被误删的实例。抽查 5 条外部 `\cite`，逐条回 `工程文件/work/source_sections/chNN.tex` 核对：

| # | 译文 | 原文 | 结论 |
|---|---|---|---|
| 1 | `ch07.tex:63` 参见 `\cite[Sect. 5.1.3]{GLC2}` | ch07 src:76-77 `… see \cite[Sect. 5.1.3]{GLC2}.` | 一致 |
| 2 | `ch08.tex:946` 见 `\cite[Theorem 11.3]{Fr}` 或 `\cite[Sect. 10]{FG2}` | ch08 src:947-948 `… see \cite[Theorem 11.3]{Fr} or \cite[Sect. 10]{FG2}.` | 一致（"或"保留） |
| 3 | `ch10.tex:470` 其含义见 `\cite[Sect. 11.3]{GLC2}` | ch10 src:494 `unital structure, in the sense of \cite[Sect. 11.3]{GLC2}.` | 语义等价（in the sense of→其含义见） |
| 4 | `ch08.tex:1244` 从论文 `\cite[Theorem 4.11]{FG1}` 中取用下述输入（已适配抛物子群情形） | ch08 src:1253 附近 `We will take the following input from \cite[Theorem 4.11]{FG1} (adapted to the parahoric setting)` | 一致；parahoric 术语见 B1 |
| 5 | `ch14.tex:37` `\cite[Proposition 13.2.6]{AG}` 表明，函子 `$\Eis^{-,\on{spec}}$` 保持幂零性 | ch14 src:39-40 `It is shown in \cite[Proposition 13.2.6]{AG} that the functor $\Eis^{-,\on{spec}}$ sends …` | 一致（"表明"未误作"证明见"） |

结论：引用语义无变化；`\cite` 键与定理号的多重集经 L0 核对逐章相等（见下表）。文献表 `\bibitem` 未改动。

## 6. 机器预检（L0）

`tools/gl_audit.py --only ch07 … ch14`：**0 处**未定义 label/cite/ref，多重集逐章相等：

| 节 | label | cite | ref |
|---|---|---|---|
| ch07 | 27/27 | 1/1 | 34/34 |
| ch08 | 69/69 | 1/1 | 84/84 |
| ch09 | 16/16 | 1/1 | 40/40 |
| ch10 | 62/62 | 1/1 | 48/48 |
| ch11 | 77/77 | 1/1 | 57/57 |
| ch12 | 74/74 | 2/2 | 55/55 |
| ch13 | 71/71 | 0/0 | 47/47 |
| ch14 | 103/103 | 1/1 | 85/85 |

- 块数：八节中仅 ch14 为 522 源／520 译；通读与公式流比对确认是空块合并，**无整段丢失**。
- 括号配平：ch10 源、译各多 1 个 `{`（同一 LaTeX 写法，两边一致），非缺文；ch11、ch12 的 dollars 旗标均为跨行 `$…$`（如 ch11:184-185、1467-1468）造成的假阳性。
- 公式流：按 `$…$`／`$$…$$` 抽取后逐串比对。ch07（44 串）、ch09（111 串）、ch11（472 串）、ch12（361 串）与原文完全一致；ch08 仅相邻公式因中文语序换位、`\text{and}`→`\text{与}`、标点移入移出公式；ch10 的计数差来自公式被拆分/合并（含 zhnote 剥离噪声），逐串核对无符号改动。上下标、箭头方向、编号均未见变化。唯一需人工核的两处（ch08 两式合并、ch12 `$U_0$`）已核：ch08 属排版合并，ch12 两侧都有 `$U_0$`，此前「$U_0$ 缺失」不成立。
- 块对齐：ch08 源 180 行附近整体偏移 1 块（译文提前一块），故本窗口所有行号均以 `ops_grep` 在 `源码/chunks/chNN.tex` 中重定位中文原句，不依赖块号。

## 7. 源文疑似笔误（不记 TSV，无对应译文错）

以下仅登记，供作者裁决；译文均按原文照译：

- ch07:15 zhnote：`adapt the setting the critical FLE` 疑脱 `of`；ch07:103 zhnote：源式多一个右括号。
- ch08：`one should thing of`（thing→think）；`the required property holds follows`（源 1320 附近语序坏）。
- ch11:701：`the last arrow in e:pre CT enh glob` 出现在 Eis 段，标签名疑为 `e:pre Eis enh glob`。
- **ch12:383-385**：`there exists a quasi-compact open $U_0\subset CY_{S,i}$, such for any $U\subset U_0$, … its restriction to $U_0$ along $U_0\hookrightarrow U$` —— `U⊂U_0` 与 `U_0↪U` 方向自相矛盾（应为 `U_0⊂U`）。译文逐字照译，语义上无法自洽，建议作者裁决后加译注。
- ch14:440：`parallel to one the proof of \corref{c:coeff of Eis !}` 疑脱 `in`。

## 8. 未做与限制

- 按 lead 指示，A/B 8 条与 10 条 C 已改入 `ch07–ch14` 的 `.tex`（清单见 §9），未 `git commit`；TSV 与报告为新增文件，`main.pdf` 等编译产物重生成。
- 术语在 ch07–ch14 窗口内已统一；ch04（「松弛有单位」13 处）、ch24（4 处）等窗口外章节未动，留给汇总窗口。
- ch13 无独立行（原因见 §1）；如汇总时要求「每节至少一行」，可把 ch09:263 的 B 条拆出 ch13:327 一条，但按 README「同一问题只报一次」本次未拆。

## 9. 落地记录（2026-12-02）

A/B **8 条全部落盘**；C 11 条中 10 条落盘，`ch10:211`（tautological 译名）保留意见、TSV 标 `hold`。TSV 现状：**fixed 18、hold 1**。

| 文件 | 改动 |
|---|---|
| `ch07.tex` | 54 删「只需」；63「等同 \eqref{e:twisted FF} 可由」→「\eqref{e:twisted FF} 中的等同可由」；355「复合」→「合起来」；399 删增句「二者分别对应几何侧与谱侧。」 |
| `ch08.tex` | 1016/1184/1244 parahoric→「parahoric 子群（仿射抛物子群）」；1094「单幂根」→「幂幺根」；1130 改「……的上同调振幅都在左侧有界」；169 删「存在」并补 \eqref{e:Rep to mer} |
| `ch09.tex` | 195 补「的连通子范畴」（A1）；395-398 补第二侧「的最终余连通子范畴」、「两族」→「两个」（A2）；24/31/73/77/133「幅度」→「振幅」（含 zhnote）；263 改「松弛带单位」 |
| `ch10.tex` | 616「带有带单位结构」→「具有带单位结构」 |
| `ch11.tex` | 284「是本质的」→「是必不可少的」；365/375/1159/1166 改「松弛带单位」 |
| `ch12.tex` | 46 `and`→「与」；166「常项」→「常数项」并删过时 zhnote；1032/1298「上同调移位」→「上同调平移」（1298 脚注「该移位」→「该平移」）；622「平凡地有」→「显然有」 |
| `ch13.tex` | 327/455/706 改「松弛带单位」；461「严格有单位」→「严格带单位」 |
| `ch14.tex` | 198「如所欲」→「如所愿」 |

重编（`源码/` 下 `xelatex main.tex`）：`Output written on main.pdf (370 pages)`；`LaTeX Error` 0、`Undefined control sequence` 0。日志 2 条 `Missing character`（lmroman5，第 225–226 页附近，ch14:2049 一带）已用 HEAD 原版在临时目录对照编译复现，属原有字体缺字警告，与本次改动无关；Underfull 为原有排版提示。页数与改动前一致（370），无新增/丢失页。
