# ch07 块交稿报告

块：第 7 章全章（原书 pp.121–132；底本 PDF p-133–p-144，p.132 为空白页）
译稿：`源码/chunks/ch07.tex`（296 行、20 517 字符、汉字 5 159 个）
编译：`tools/check_chunk.py ch07` → **error 0 / undefined 4 / missing char 0 / Overfull 0**，Underfull 0；xelatex 日志 `Output written ... (8 pages)`

---

## 1. 结构对照（编号一处不缺）

| 原书编号 | 中文标题 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| 章导语 | — | 121 | `\chapter{内蕴对称的作用}` 后 3 段（1:1） |
| §7.1 | 仿射代数再访 | 121 | `\section` + `sec:7.1` |
| — | 两列 Lie 群 / Lie 代数图（原书无编号） | 121 | `figure` + `fig:7.1`，`\srcpage{121}` |
| 7.1.1 | 定义（水平 $k$ 的 $\widehat\fg$-结构） | 122 | `thm:7.1.1` |
| 7.1.2 | 引理（$\widehat\fg$-结构的判据；与引理 3.4.5 类比） | 122 | `thm:7.1.2` |
| 7.1.3 | 半直积（相容 $\widehat\fg$-结构、$c(k)$） | 122 | `\para{7.1.3}` |
| 7.1.4 | Kac–Moody 扭（$\widetilde{\mathcal P}_x$、$\widehat{\mathcal P}_x$、$\widehat{\mathcal P}$） | 123 | `\para{7.1.4}` |
| 7.1.5 | 定义（$\mathcal P$-扭 $\mathcal M^{\mathcal P}$；公式无编号） | 123 | `thm:7.1.5` |
| 7.1.6 | 定理（$\mathcal Y^{\mathcal P}_x$ 与 $\Gamma(D_x^\times,\mathcal V^{\mathcal P})\to\End\mathcal V^{\mathcal P}_x$） | 123 | `thm:7.1.6` |
| §7.2 | 一般的扭性质 | 124 | `\section` + `sec:7.2` |
| 7.2.1 | 内蕴对称（$U(V)$、式 (7.2.1)、$U(V)_+$、$\mathcal G(V)_+$、$\mathcal G(V)$） | 124–125 | `\para{7.2.1}` + `eq:7.2.1` |
| 7.2.2 | 交换关系（$\mathbf a_w$、(7.2.2)） | 125–126 | `\para{7.2.2}` + `eq:7.2.2` |
| 7.2.3 | 指数形式（(7.2.3)、$U(V)[[w]]$） | 126 | `\para{7.2.3}` + `eq:7.2.3` |
| 7.2.4 | 引理（$\mathbf a_w$ 是唯一水平截面） | 126 | `thm:7.2.4` |
| 7.2.5 | 用 $\mathcal G$-主齐性空间作扭（$\mathcal T_0,\mathcal T,\mathcal V^{\mathcal T}$） | 126 | `\para{7.2.5}` |
| 7.2.6 | 定理（$\mathcal Y^{\mathcal T}$ 的矩阵元公式） | 127 | `thm:7.2.6` |
| 7.2.7 | 证明（另一平凡化 $\imath'_0$） | 127 | `thm:7.2.7` |
| 7.2.8 | 纳入坐标变换（$\mathcal G_X$、$\mathcal V^{\mathcal T}$） | 127 | `\para{7.2.8}` |
| 7.2.9 | 定理（$\mathcal Y^{\mathcal T}_x$；$\Gamma(D_x^\times,\mathcal V^{\mathcal T}\otimes\Omega)\to\End\mathcal V^{\mathcal T}_x$） | 127 | `thm:7.2.9` |
| 7.2.10 | $G(\OO)$ 的情形（$\widetilde{\mathcal P}\times_{\mathcal G_X}\mathcal V=\widehat{\mathcal P}\times_{\Aut\OO\ltimes G(\OO)}V$） | 128 | `\para{7.2.10}` |
| §7.3 | $n$ 点函数与模的描述 | 128 | `\section` + `sec:7.3` |
| 7.3.1 | $n$ 点函数再访（$\mathcal V^{\boxtimes n}$、$D_x^n$、(7.3.1)） | 128 | `\para{7.3.1}` + `eq:7.3.1` |
| 7.3.2 | 定理（与坐标无关） | 128 | `thm:7.3.2` |
| 7.3.3 | 平坦联络（$\nabla_i=\partial_{z_i}+L^{(i)}_{-1}$） | 129 | `\para{7.3.3}` |
| 7.3.4 | 命题（$\nabla$ 平坦且不依赖坐标；截面水平） | 129 | `thm:7.3.4` |
| 7.3.5 | 证明 | 129 | `thm:7.3.5` |
| 7.3.6 | 模的坐标无关描述（$\mathcal M=\mathcal Aut_X\times_{\Aut\OO}M$） | 129 | `\para{7.3.6}` |
| 7.3.7 | 定理（$\mathcal Y_{M,x}$、$\mathcal Y^\vee_{M,x}$） | 129 | `thm:7.3.7` |
| 7.3.8 | 平坦联络（$\nabla_M=d+L^M_{-1}$） | 129 | `\para{7.3.8}` |
| 7.3.9 | 非整分次的情形（$\widetilde X$、$\C^\times$-丛、$\mathcal M=\mathcal Aut_X\times_{\Aut_+\OO}M$） | 130 | `\para{7.3.9}` |
| 7.3.10 | 定理（$\mathcal Y_{M,(x,\tau)}$） | 130 | `thm:7.3.10` |
| 7.3.11 | 带 $\widehat\fg$-结构的顶点代数上的模 | 130 | `\para{7.3.11}` |
| §7.4 | 文献注记 | 131 | `\section` + `sec:7.4` |

**块边界**：起于 `\chapter{内蕴对称的作用}\label{ch:7}`（含 3 段章导语），止于 p.131 §7.4 末句「……由 E. Frenkel 与 M. Szczesny [FrSz1] 得到。」p.132 原书空白（底本 PDF p-144 无字），未越界、无漏段。

---

## 2. 公式核对清单（逐条对页面图 p-133…p-143，非文字层）

文字层把 $\widehat{\mathcal P}$、$\widetilde{\mathcal P}$、$\widehat X$ 一类帽子分别讹成 `bP`、`eP`、`eX`，把下标/上标拍平（如 `J a,V n`、`L(i) −1`），以下每条均以页面图为准。

- ✔ p.121 图：上排 $G^+(\OO)$、$\fg^+(\OO)$，下排 $G(\OO)$、$\fg(\OO)$，两支向上钩箭头（`tikzcd` + `\arrow[u, hook]`）
- ✔ $\fg^+(\OO)=\fg\otimes t\C[[t]]$；$G^+(\OO)=\{g\in G(\OO)\mid g\equiv1\bmod t\C[[t]]\}$（p.121）
- ✔ 7.1.2：$Y(\alpha(J^a),z)=\sum_{n\in\Z}J_n^{a,V}z^{-n-1}$；三式 $J_n^{a,V}\cdot\alpha(J^b)=0\ (n>1)$、$J_1^{a,V}\cdot\alpha(J^b)=k(J^a,J^b)|0\rangle$、$J_0^{a,V}\cdot\alpha(J^b)=\alpha([J^a,J^b])$；同态 $V_k(\fg)\to V$，$v_k\mapsto|0\rangle$，$J^a_{-1}v_k\mapsto\alpha(J^a)$（p.122）
- ✔ $c(k)=k\dim\fg/(k+h^\vee)$（p.122）
- ✔ 7.1.5：$\mathcal M^{\mathcal P}=\widehat{\mathcal P}\times_{\Aut\OO\ltimes G(\OO)}M$（p.123，**原书无编号**，译稿亦不编号）
- ✔ $\nabla_{\partial_z}=\partial_z+L_{-1}$；矩阵元 $\langle\varphi,Y(A,z)v\rangle$（p.123）
- ✔ (7.2.1) $a(z)=\sum_{k\in\Z}a_kz^k$；$\mathbf a=\sum_{k\in\Z}a_kA_{(k)}=\int a(z)Y(A,z)dz=\int a(z)\sum_{n\in\Z}A_{(n)}z^{-n-1}dz$（p.124，算子**加粗**）
- ✔ $\mathbf a_w=\Res_{z=w}a(z)Y(A,z-w)dz=\sum_{n\in\Z}\Res_{z=w}a(z)\frac{A_{(n)}}{(z-w)^{n+1}}dz=\sum_{n\ge0}\frac1{n!}\partial_w^na(w)A_{(n)}$（p.125）
- ✔ $[A_{(k)},Y(B,w)]=\sum_{n\ge0}\Res_{z=w}\frac{z^k}{(z-w)^{n+1}}Y(A_{(n)}\cdot B,w)dz$（p.125）
- ✔ $[\mathbf a,Y(B,w)]$ 三行：$=\bigl[\sum_ka_kA_{(k)},Y(B,w)\bigr]=\Res_{z=w}\sum_{k,n}\frac{a_kz^k}{(z-w)^{n+1}}Y(A_{(n)}\cdot B,w)dz=\sum_{n\ge0}\frac1{n!}\partial_w^na(w)\cdot Y(A_{(n)}\cdot B,w)$（p.125）
- ✔ (7.2.2) $[\mathbf a,Y(B,w)]=Y(\mathbf a_w\cdot B,w)$（p.126）
- ✔ (7.2.3) $Y(B,w)=e^{\mathbf a}Y(e^{-\mathbf a_w}\cdot B,w)e^{-\mathbf a}$（p.126）
- ✔ $U(V)[[w]]=V((z))[[w]]/\im(\partial_z+L_{-1})$（p.126，原书即写 $V((z))$，照排）
- ✔ $(\partial_w+\ad L_{-1})(\mathbf a_w)=(\partial_w+\ad L_{-1})\bigl(\Res_{z=w}a(z)Y(A,z-w)dz\bigr)=0$（p.126）
- ✔ $\mathcal V^{\mathcal T}=\mathcal T\times_{\mathcal G}V$；$\imath_0:\mathcal G\xrightarrow{\sim}\mathcal T_0$；$\imath:D\times\mathcal G\xrightarrow{\sim}\mathcal T$；$\nabla_{\partial_w}=\partial_w+L_{-1}$（p.126）
- ✔ 7.2.6：$\langle\varphi,\mathcal Y^{\mathcal T}(\imath(A))\cdot v\rangle=\langle\varphi,Y(A,w)v\rangle$（p.127）
- ✔ $\mathcal G_X=\mathcal Aut_X\times_{\Aut\OO}\mathcal G$；$\mathcal V=\mathcal Aut_X\times_{\Aut\OO}V$；$\mathcal V^{\mathcal T}=\mathcal T\times_{\mathcal G_{D_x}}(\mathcal V|_{D_x})$（p.127）
- ✔ 7.2.9：$\Gamma(D_x^\times,\mathcal V^{\mathcal T}\otimes\Omega)\to\End\mathcal V^{\mathcal T}_x$（p.127）
- ✔ 7.2.10：$\widetilde{\mathcal P}\times_{\mathcal G_X}\mathcal V=\widehat{\mathcal P}\times_{\Aut\OO\ltimes G(\OO)}V$（p.128，左端是 **tilde**-P、右端是 **hat**-P，已放大裁图逐字确认）
- ✔ $D_x^n=\Spec\C[[z_1,\dots,z_n]]$；$\Gamma(D_x^n,\mathcal V^{\boxtimes n})\simeq V^{\otimes n}[[z_1,\dots,z_n]]$；$\Gamma(D_x^n,(\mathcal V^{\boxtimes n})^*(\infty\Delta))$（p.128）
- ✔ (7.3.1) $A_1\otimes\cdots\otimes A_n\mapsto\langle\varphi,Y(A_1,z_1)\dots Y(A_n,z_n)|0\rangle\rangle$（p.128，右端**确为双右尖括号**，照排）
- ✔ $\nabla_i=\partial_{z_i}+L^{(i)}_{-1}$（p.129）；$\nabla_M=d+L^M_{-1}$；$\nabla_i=\frac{\partial}{\partial z_i}+(L^M_{-1})^{(i)}$（p.129）
- ✔ $\mathcal Y^\vee_{M,x}:\Gamma(D_x^\times,\mathcal V\otimes\Omega)\to\End\mathcal M_x$，$\mu\mapsto\Res_x\langle\mathcal Y_{M,x},\mu\rangle$（p.129）
- ✔ $\mathcal M=\mathcal Aut_X\times_{\Aut_+\OO}M$；$Y_M:V\to\End M[[z,z^{-1}]]$（p.130）
- ✔ $Y_M:V\to\End M[[z^{\pm1}]]$（p.129，与 p.130 的 $[[z,z^{-1}]]$写法不同，**均照原书**）

**公式总量**：带编号公式 4 条（(7.2.1)(7.2.2)(7.2.3)(7.3.1)），编号、顺序与原书一致；无编号 display 20 组（`\[...\]` 18 组、`align*` 2 组），其中定义 7.1.5 的扭公式按原书**不编号**。章内其余式子一律以行内数学处理，未擅自升格为 display。

---

## 3. 原文笔误（2 处，详见 `ch07-formula-fixes.tsv`）

| 页 | 位置 | 原文 | 应为 | 处理 |
| --- | --- | --- | --- | --- |
| 123 | §7.1.4 末段 | `the connection operator is given by by the formula`（重复 `by`） | `given by the formula` | 中文只译一次「由公式 $\nabla_{\partial_z}=\partial_z+L_{-1}$ 给出」；英文重复虚词在汉语中无对应物，**未加【原文如此】**，仅在 tsv 留痕（放大裁图确认重复属实） |
| 127 | 定理 7.2.9 首句 | `If $\mathcal G$ be a group of internal symmetries…`（应为 `is`） | `If $\mathcal G$ is a group…` | 译作「设 $\mathcal G$ 是……」，**未加【原文如此】**；语法笔误在汉语译文中不可见，tsv「处理」列已说明（放大裁图确认原文为 `be`） |

说明：文字层另有 OCR 噪声（`bP`/`eP`/`eX`、上下标拍平），已据页面图还原，**不登记**为笔误。§7.3.11 中 $\widehat{\mathcal P}^\phi_{(x,\tau)}$ 与同段 $\widehat{\mathcal P}_{\tau,\phi}$ 的下标次序不一致，属原书记号不统一而非笔误，照排并见第 5 节疑点 3。

---

## 4. 新增术语（8 条，建议由负责人并入 `work/glossary.tsv`）

| 英文 | 中文 | 出处 |
| --- | --- | --- |
| prounipotent | 投射幂零 | p.121（§7.1 导语） |
| proalgebraic group | 投射代数群 | p.121 |
| ind-group | ind-群 | p.121（章导语）/ p.125 |
| one-jet | 一阶 jet | p.130（§7.3.9） |
| external tensor power | 外张量幂 | p.128（§7.3.1） |
| total derivatives | 全导数 | p.123（定理 7.1.6） |
| horizontal section | 水平截面 | p.123（定理 7.1.6） |
| Kac–Moody twisting | Kac–Moody 扭 | p.123（§7.1.4 标题） |

另有 projective limit（投射极限）、$R$-points（$R$-点）、group scheme（群概形，glossary 已有）、punctured disc（去心圆盘，已有）等按通行译名处理，未单列。

沿用 glossary 既有译名：internal symmetry 内蕴对称、twist 扭、torsor 主齐性空间（首现处不加英文，因 glossary 已定）、level 水平、conformal vertex algebra 共形顶点代数、quasi-conformal vertex algebra 拟共形顶点代数、Segal–Sugawara construction Segal–菅原构造、affine Kac–Moody algebra 仿射 Kac–Moody 代数、dual Coxeter number 对偶 Coxeter 数、formal coordinate 形式坐标、trivialization 平凡化、flat connection 平坦联络、principal bundle 主丛、vector bundle 向量丛、$n$-point function $n$ 点函数、module 模、gradation 分次、creation operator 产生算子、central charge 中心荷、Fourier coefficient 傅里叶系数、matrix element 矩阵元。

译注（`\zhnote`）共 4 条，位置：7.1.2 末（§3.4.1 三条交换关系的顶点算子翻译，[来源：原书 p.57 公式 (3.4.1)]）；§7.2.2 $\mathbf a_w$ 展开式后（Taylor 系数即留数，[译者按（无外部依据）：形式留数的定义]）；7.2.5 首段末（圆盘上平坦丛由零纤维决定，[译者按（无外部依据）：平坦联络的初值问题]）；7.3.9 第二段末（非整特征值时 $\Der_0\OO$ 无法指数化，[来源：原书 p.130 §7.3.9]）。密度约每 2 页 1 条，未超「每 2–3 页 ≤1 条」。

---

## 5. 疑点与未决事项

1. **记号 $\mathcal G$ 与 $G$ 必须始终区分**：原书用花体 $\mathcal G$ 表示内蕴对称（ind-）群/群概形，用正体 $G$ 表示 Lie 群（$G(\OO)$、$G$-丛）。译稿严格照此：`\mathcal G`、`\mathcal G_X`、`\widehat{\mathcal G}`（7.2.8 的 $\Aut\OO\ltimes\mathcal G$）与 `G`、`G(\OO)` 不可混。合册后如统一字体需整套替换。
2. **$\widetilde{\mathcal P}$ 与 $\widehat{\mathcal P}$ 不可混**：$\widetilde{\mathcal P}_x$ 是平凡化集（$G(\OO)_x$-主齐性空间），$\widehat{\mathcal P}_x$ 是二元组 $(z,s)$ 之集（$\Aut\OO\ltimes G(\OO)$-主齐性空间），$\widehat{\mathcal P}$ 是 $X$ 上的主丛。p.140 的 (7.2.10) 左端为 $\widetilde{\mathcal P}$、右端为 $\widehat{\mathcal P}$，已放大裁图确认；文字层的 `eP`/`bP` 即此二者。
3. **§7.3.11 记号不统一**：同段先写 $\widehat{\mathcal P}^\phi_{(x,\tau)}$，后写 $\widehat{\mathcal P}_{\tau,\phi}$（下标次序与 $\phi$ 位置都变了）。原书如此，照排未改，未加译注。
4. **$U(V)[[w]]=V((z))[[w]]/\im(\partial_z+L_{-1})$**（p.126）：左端写 $U(V)$、右端写 $V((z))$，原书如此。作为向量空间 $\End V$ 的完备化与 $V((z))$ 未必同一，但无法确证作者本意，照排未改。
5. **跨块引用**：章内 3 处「第 \ref{ch:6} 章」、1 处「第 \ref{ch:13} 章」用 `\ref`，单块编译显示 `??`（`undefined 4`），**合册挂入 ch06/ch13 后自动消解**，不属错误。
6. **$n$ 点函数小标题的 PDF 书签**：`\section{$n$ 点函数与模的描述}` 会触发 hyperref 的 "Token not allowed in a PDF string" 警告，已改用 `\section{\texorpdfstring{$n$}{n} 点函数与模的描述}`，版面仍为斜体 $n$，警告消除。
7. **`\statement` 后接数学符号会粘连**：`\statement{引理}{7.2.4}{}` 末尾 `\ignorespaces` 会吞掉空格，正文若以 `$\mathbf a_w$` 起头会排成「引理 7.2.4.$\mathbf a_w$」。已改写为「元素 $\mathbf a_w$ 可以刻画为……」，其他断言均以汉字起头，无此问题。
8. **glossary.tsv 未改**：受「只许写四个文件」约束，8 条新增术语只列在本报告第 4 节。
9. **页数**：`check_chunk.py` 报「页数 ?」（日志中输出路径过长被折行、正则未匹配），实际页数取自日志 `Output written ... (8 pages)`（preamble + 本块），非原书 12 页。
