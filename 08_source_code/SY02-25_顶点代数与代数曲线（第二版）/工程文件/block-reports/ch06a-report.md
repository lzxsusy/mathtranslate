# ch06a 块交稿报告

块：第 6 章章首及 §6.1–§6.4（原书 pp.99–110；底本 PDF p-111–p-122）
译稿：`源码/chunks/ch06a.tex`（664 行、21 118 字符、汉字 5 668 个）
编译：`tools/check_chunk.py ch06a` → **error 0 / missing char 0 / Overfull 0**；`undefined 4`（跨块 `\ref`，合册即消，见第 6 节）；xelatex 日志 `Output written ... (10 pages)`

---

## 1. 结构对照（编号一处不缺）

| 原书编号 | 中文标题 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| 章首 | 第 6 章 顶点代数丛（含 4 段章导语） | 99 | `\chapter` + `\label{ch:6}` |
| §6.1 | 动机 | 99–103 | `\section` + `sec:6.1` |
| 6.1.1 | 抽象圆盘 | 100 | `\para` |
| 6.1.2 | 附着于圆盘的李代数与模（(6.1.1)(6.1.2)） | 100–101 | `\para` |
| 6.1.3 | 微分（(6.1.3)） | 101 | `\para` |
| 6.1.4 | 引理 | 102 | `thm:6.1.4` |
| 6.1.5 | 证明 | 102 | `\statement{证明}` |
| 6.1.6 | 推论 | 102 | `thm:6.1.6` |
| 6.1.7 | 一般顶点代数 | 102–103 | `\para` |
| §6.2 | 群 $\Aut\OO$ | 103–104 | `\section` + `sec:6.2` |
| 6.2.1 | 引理（三条） | 103 | `thm:6.2.1` |
| 6.2.2 | 证明（含群/李代数图、$\exp$ 公式） | 103–104 | `\statement{证明}` |
| 6.2.3 | 题外话：群函子（ind-概形、$\widehat{\mathbb G}_a$） | 104 | `\para` |
| §6.3 | 向量场的指数化 | 104–108 | `\section` + `sec:6.3` |
| 6.3.1 | 显式公式（(6.3.1)(6.3.2)(6.3.3)） | 105–106 | `\para` |
| 6.3.2 | 引理（$f\mapsto R(f)$ 是表示） | 106 | `thm:6.3.2` |
| 6.3.3 | 交换关系（(6.3.4)(6.3.5)） | 106–107 | `\para` |
| 6.3.4 | 定义（拟共形顶点代数） | 107 | `def:6.3.4` |
| 6.3.5 | 引理（交换顶点代数的拟共形性） | 107 | `thm:6.3.5` |
| 6.3.6 | 证明 | 107–108 | `\statement{证明}` |
| §6.4 | 原初场 | 108–110 | `\section` + `sec:6.4` |
| 6.4.1 | 定义（原初向量、原初场、OPE） | 108 | `def:6.4.1` |
| 6.4.2 | 例（$b_{-1}$、$J^a_{-1}v_k$、$\psi,\psi^*$、$\Vir_c$） | 108 | `\para` |
| 6.4.3 | 坐标变换（(6.4.1)） | 108 | `\para` |
| 6.4.4 | 命题（变换公式） | 109 | `thm:6.4.4` |
| 6.4.5 | 证明（$\widetilde R(\rho)$、$\epsilon$ 展开） | 109 | `\statement{证明}` |
| 6.4.6 | 主齐性空间与扭 | 109–110 | `\para` |
| 6.4.7 | 命题（$\varpi_x=Y(A,z)dz^\Delta$ 典范） | 110 | `thm:6.4.7` |
| 6.4.8 | 证明（止于末行公式） | 110 | `\statement{证明}` |

编号断言全部译出：引理 6.1.4 / 6.2.1 / 6.3.2 / 6.3.5、推论 6.1.6、命题 6.4.4 / 6.4.7、定义 6.3.4 / 6.4.1，各证明一并译出，无跳过、无合并；6.1.7、6.2.3、6.3.1、6.3.3、6.4.2、6.4.3、6.4.6 七个编号段落与章首 4 段导语均在。

**块边界**：止于 p.122 末行公式 $R(\rho)Y(A,\rho(z))R(\rho)^{-1}(\rho'(z))^\Delta dz^\Delta$。其后的结句「This expression coincides with $Y(A,z)dz^\Delta$ by Proposition 6.4.4…」在 p.123，已由 ch06b 开头接续，本块未写。

---

## 2. 公式核对清单（逐条对页面图 p-111…p-122）

文字层不可信：$\bigwedge$ 被讹成 `V`（p.108），$\bigoplus$ 被讹成 `L`/`∪`（p.105、p.106），$\varpi$ 被讹成 `φ`/`̟`（p.102、p.110），花体 $\mathcal V$ 全篇被讹成正体 `V`，$\operatorname{Spf}$ 被讹成 `Spf`，$\Aut_x$ 的字体亦失真。以下均以页面图为准。

- ✔ (6.1.1) $\mathcal V_k(\fg)_x=\Ind^{\hat\fg_x}_{\fg\otimes\OO_x\oplus\C K}\C_k$（p.101；上指标为 $\hat\fg_x$，下指标为 $\fg\otimes\OO_x\oplus\C K$；$\mathcal V$ 为花体，与正体 $V_k(\fg)$ 区分）
- ✔ (6.1.2) $J^a(z)=\sum_{n\in\Z}J^a_nz^{-n-1}$（p.101）
- ✔ (6.1.3) $f(z)=g(\rho(z))(\rho'(z))^\Delta$（p.101）
- ✔ 引理 6.1.4：$\varpi_x=\sum_{n\in\Z}\rho(t_x^n)t_x^{-n-1}dt_x$（p.102，符号为 ϖ，非 φ）
- ✔ 6.1.5：配对 $f,\omega\mapsto\Res_x f\omega$；$\Res_x f\omega=f_{-1}$（p.102）
- ✔ 推论 6.1.6：$J^a(t_x)dt_x=\sum_{n\in\Z}J^a_nt_x^{-n-1}dt_x$ 及 $J^a\otimes t_x^n\in J^a\otimes\C((t_x))\simeq J^a\otimes\KK_x\subset\hat\fg_x$（p.102）
- ✔ §6.2 群/李代数三行图：$\Aut_+\OO=\{z+a_2z^2+\dots\}\subset\Aut\OO=\{a_1z+\dots,a_1\ne0\}$，$\Der_+\OO=z^2\C[[z]]\partial_z\subset\Der_0\OO=z\C[[z]]\partial_z\subset\Der\OO=\C[[z]]\partial_z$，两列 $\cap$ 的个数左右不同（左 1、右 2），用 `array` 照排（p.103）
- ✔ 6.2.2：$h\cdot\rho(z)=h\rho(z/h)$；$\exp(\rho\partial_z)(z)=z+\rho+\frac12\rho\rho'+\dots$（p.103–104）
- ✔ 6.2.3：$\underline{\Aut}\OO=\varinjlim\Spec\C[a_0,a_1,a_1^{-1},a_2,a_3,\dots]/(a_0^N)$（p.104，页面图为 $a_0^N$，非 $a_0^N$ 之外的下标）
- ✔ (6.3.1) $z\mapsto f(z)=a_1z+a_2z^2+\dots,\ a_1\ne0$（p.105）
- ✔ $f(z)=\exp\bigl(\sum_{i>0}v_iz^{i+1}\partial_z\bigr)v_0^{z\partial_z}\cdot z$ 及其 $\frac12$ 项展开（p.105）
- ✔ 方程组 $v_0=a_1$、$v_1v_0=a_2$、$v_2v_0+v_1^2v_0=a_3$（p.106，$v_1^2v_0$ 非 $v_1v_0^2$）
- ✔ (6.3.2) $v_0=f'(0)$、$v_1=\frac12\frac{f''(0)}{f'(0)}$、$v_2=\frac16\frac{f'''(0)}{f'(0)}-\frac14\bigl(\frac{f''(0)}{f'(0)}\bigr)^2$（p.106，逐项验算相符）
- ✔ (6.3.3) $R(f)=\exp\bigl(-\sum_{j>0}v_jL_j\bigr)v_0^{-L_0}$（p.106）
- ✔ $V_{\le m}\overset{\mathrm{def}}{=}\bigoplus_{n=K}^mV_n$（p.106，原文为直和 $\oplus$，非并集）
- ✔ $T(z)=\sum L_nz^{-n-2}$；$T(z)Y(A,w)=\sum_{m\in\Z}Y(L_mA,w)(z-w)^{-m-2}$（p.106）
- ✔ (6.3.4) 两行：$\sum_{m\ge-1}\binom{n+1}{m+1}Y(L_mA,w)w^{n-m}=\sum_{m\ge-1}\frac1{(m+1)!}(\partial_w^{m+1}w^{n+1})Y(L_mA,w)$（p.106）
- ✔ $v(z)\partial_z=\sum_{n\ge-1}v_nz^{n+1}\partial_z\in\Der\OO$；$\mathbf v=-\sum_{n\ge-1}v_nL_n$（p.106–107）
- ✔ (6.3.5) $[\mathbf v,Y(A,w)]=-\sum_{m\ge-1}\frac1{(m+1)!}(\partial_w^{m+1}v(w))Y(L_mA,w)$（p.107）
- ✔ 6.3.6：$[L_n,T]=(n+1)L_{n-1}$；$[L_n,Y(A,w)]=\sum_k\frac{w^k}{k!}[L_n,T^kA]=\sum_{m\ge-1}\binom{n+1}{m+1}w^{n-m}e^{wT}(L_mA)=\sum_{m\ge-1}\binom{n+1}{m+1}w^{n-m}Y(L_mA,w)$（p.107）
- ✔ 定义 6.4.1：$L_n\cdot A=0\ (n>0)$、$L_0\cdot A=\Delta A$；OPE $T(z)A(w)=\frac{\Delta A(w)}{(z-w)^2}+\frac{\partial_wA(w)}{z-w}+\mathrm{reg.}$（p.108）
- ✔ 6.4.2：$\omega_0=\frac12b_{-1}^2$、$J^a_{-1}v_k\in V_k(\fg)$、共形维数 $1-\mu$ 与 $\mu$（p.108）；$\bigwedge$ 为大楔形（页面图），非 $V$
- ✔ (6.4.1) 两行：$-\!v(w)Y(L_{-1}A,w)-\Delta\partial_wv(w)Y(A,w)=-\!v(w)\partial_wY(A,w)-\Delta\partial_wv(w)Y(A,w)$（p.108）
- ✔ 命题 6.4.4：$Y(A,z)=R(\rho)Y(A,\rho(z))R(\rho)^{-1}(\rho'(z))^\Delta$（p.109）
- ✔ 6.4.5：$\rho(z)^{-1}=a_1^{-1}z^{-1}(1+a_2a_1^{-1}z+\dots)^{-1}\in z^{-1}\C[[z]]$；$\widetilde R(\rho)\cdot B(z)=R(\rho)B(\rho(z))R(\rho)^{-1}(\rho'(z))^\Delta$；$\epsilon$ 展开三行 $=Y(A,z)$（p.109）
- ✔ 6.4.6：$V_S=S\times_GV=S\times V/\{(s\cdot g,v)\sim(s,gv)\}$；$\mathcal V_x\overset{\mathrm{def}}{=}\Aut_x\times_{\Aut\OO}V$（p.109–110）
- ✔ 6.4.7：$\varpi_x=Y(A,z)dz^\Delta$；$\langle\varphi,Y(A,z)\cdot v\rangle dz^\Delta$，$\tilde v=(z,v)$、$\tilde\varphi=(z,\varphi)$（p.110）
- ✔ 6.4.8 末行：$R(\rho)Y(A,\rho(z))R(\rho)^{-1}(\rho'(z))^\Delta dz^\Delta$（p.110）

**公式总量**：带编号 9 条（(6.1.1)–(6.1.3)、(6.3.1)–(6.3.5)、(6.4.1)），编号与顺序同原书；无编号 display 40 组（`\[...\]` 40 对，其中 `aligned` 3 处；另群/李代数图用 `array`，其 `\\[2pt]` 不计入 display）。

---

## 3. 原文笔误（3 处，详见 `ch06a-formula-fixes.tsv`）

| 页 | 位置 | 原文 | 应为 | 处理 |
| --- | --- | --- | --- | --- |
| 100 | 6.1.1 第 2 段 | "In contract, there is usually no preferred generator" | "In contrast, …" | 文字笔误，中文按「相反」译出，未加注 |
| 101 | 6.1.2 第 4 段问句 | vertex algebra structure on $V_k(\hat\fg)$ | $V_k(\fg)$ | 照排 + `\zhnote`【原文如此】；未改 |
| 107 | 6.3.4 定义前一段 | "Let V is a commutative vertex algebra" | "Let V be …" | 文字笔误，中文按「设 $V$ 是交换顶点代数」译出，未加注 |

说明：第 1、3 条是英语行文笔误，中文无法「照排」，故按文意译出且不加脚注（若强行加注，读者得到的只是英文拼写信息）；第 2 条涉及数学内容，按规范照排并加注。文字层另有 OCR 噪声（见第 2 节开头），已据页面图还原，**不登记**为笔误。

第 106 页「把 $a_i$ 与 $f(z)$ 的 Taylor 系数 $\frac1{n!}f^{(n)}(0)$ 等同」中的 $n$ 是通用指标（指代 $a_i$ 时取 $n=i$），原书如此，**照排未改**。

---

## 4. 新增术语（8 条，已追加至 `work/glossary.tsv` 末尾）

| 英文 | 中文 | 首现 |
| --- | --- | --- |
| standard disc | 标准圆盘 | p.100 §6.1.1 |
| abstract disc | 抽象圆盘 | p.100 §6.1.1 |
| differential | 微分（含 $\Delta$-微分） | p.101 §6.1.3 |
| one-form | 一次形式 | p.101 §6.1.3 |
| group functor | 群函子 | p.104 §6.2.3 |
| prounipotent proalgebraic group | 幂单投射代数群 | p.103 §6.2.1 |
| primary vector | 原初向量 | p.108 §6.4.1 |
| primary field | 原初场 | p.108 §6.4.1 |

沿用既有译名：顶点代数丛、共形顶点代数、拟共形顶点代数、共形维数、真空模、扭、主齐性空间（torsor）、向量丛、平坦联络、形式坐标、形式圆盘、去心圆盘、留数、场、导子、自同构、Virasoro 代数、中心荷。

---

## 5. 译注（`\zhnote` 共 5 条，约每 2 页 1 条）

1. p.99 章首：花体 $\mathcal V$（丛、扭 $\mathcal V_x$、真空模 $\mathcal V_k(\fg)_x$）与正体 $V$（顶点代数）不可混同［来源：原书 p.99、p.103–104 的用法］。
2. p.101：$V_k(\hat\fg)$ 的【原文如此】说明（见第 3 节）［来源：原书 p.101］。
3. p.102 引理 6.1.4：$\rho(\mathfrak m_x)^N\cdot v=0$ 正是「场」的条件，保证 $\varpi_xv\in W((t_x))$［来源：原书 p.102］。
4. p.104：$\Aut\OO$（$\C$-点群）与 $\underline{\Aut}\OO$（群函子，可取幂零值）的区别，以及它为何能指数化 $\partial_z$［来源：原书 p.104 §6.2.3］。
5. p.109 证明 6.4.5：$R(\rho)$（作用在 $V$ 上）与 $\widetilde R(\rho)$（作用在场空间）不可混淆；$R(f)$ 指数中的负号来自 $z^{j+1}\partial_z\mapsto-L_j$［来源：原书 p.106 (6.3.3)、p.109］。

---

## 6. 交叉引用与编译

- 本块 label：`ch:6`、`sec:6.1`–`sec:6.4`、`eq:6.1.1`–`eq:6.1.3`、`eq:6.3.1`–`eq:6.3.5`、`eq:6.4.1`、`thm:6.1.4`、`thm:6.1.6`、`thm:6.2.1`、`thm:6.3.2`、`thm:6.3.5`、`thm:6.4.4`、`thm:6.4.7`、`def:6.3.4`、`def:6.4.1`。
- `undefined 4` 全是跨块 `\ref`：`sec:6.5`（ch06b）、`sec:2.4`（ch02b）、`sec:1.4`（ch01，两处）。已逐一核实这些 label 存在于对应块，合册后即为 0。
- 其余跨块引用一律按原书字面编号：公式 (2.4.2)、(3.3.1)、(3.3.12)、(4.4.3)、(5.3.8)，引理 6.5.6，§1.2.1、§5.3.1、§8.3.1、§9.1.2、§17.1.3、§18.4、§§4.4.3 与 5.5.5、§A.1、§A.1.2。
- `check_chunk.py` 报「页数 ?」是 xelatex 日志路径过长折行、正则未匹配；实际页数取自日志 `Output written ... (10 pages)`（preamble + 本块，非原书 12 页）。
- Overfull 0；Underfull 未单独计数（日志中无版面告警影响交稿判据）。

---

## 7. 疑点与未决事项

1. **glossary 中 torsor 与 twist 的「首现」有误**：现有行写 `torsor … ch06b`、`twist … ch07`，但二者在本块 §6.1.7 / §6.4.6 已首现。按「只许末尾追加」的纪律未改动他人行，请负责人订正为 `ch06a`。
2. **章标题与契约模板的冲突**：契约「本块明确不做」写「不写章标题」，但任务书明确本块是第 6 章开头、须写 `\chapter{顶点代数丛}` 与 `\label{ch:6}`。已按任务书执行；ch06b 开头也确实未重复 `\chapter`（改为 `\setcounter{section}{4}`）。
3. **丛的记号与 ch06b 需统一**：本块按原书用 $\mathcal V$ 记曲线 $X$ 上的丛、$\mathcal V_x$ 记纤维/扭；ch06b 中段起另用 $\mathcal V_X$ 指同一丛。合册时建议统一为 $\mathcal V$（或全书统一为 $\mathcal V_X$），本块未擅改。
4. **6.4.8 跨块收尾**：本块止于末行公式，未写「证毕」；ch06b 首句「由命题 6.4.4，此表达式与 $Y(A,z)dz^\Delta$ 相合，命题得证」正是其续文。合册时必须保证 ch06b 紧随本块，否则该证明看似悬空。
5. **`\operatorname{Spf}`**：preamble 未定义 `\Spf`，本块用 `\operatorname{Spf}`（首次编译即因此报 undefined control sequence）。若后续统一提供 `\Spf` 宏，可全局替换。
6. **页数口径**：报告中的 10 页是 `check_chunk.py` 单块编译页数，与原书 12 页（pp.99–110）不是同一口径。
