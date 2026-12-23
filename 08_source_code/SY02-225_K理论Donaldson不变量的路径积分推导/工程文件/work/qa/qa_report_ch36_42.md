# SY02-225 ch36–ch42 独立语义审校报告

- 审校对象：`源码/chunks/ch36.tex`–`ch42.tex`（共 1239 行；摘录共 1240 行，ch41 摘录末尾多一个空行，内容行一一对应），逐行对照 `工程文件/work/excerpts/ch36.tex`–`ch42.tex`（作者源 `K-DW.tex` 第 6371–7610 行；附录 D–I）。
- 范围：附录 D 序参量 $U$ 精确结果、E 多对数、F $\mathbb{CP}^2$ 的 K 理论 Donaldson 不变量（GNY→$U$-平面）、G 尖点附近展开、H 单极子方程、I 环面几何（扇/锥、构造、环面作用、除子、通量、$\mathbb{CP}^2$ 示例）。
- 审校方式：只审不译。七块全部逐段读完，自然语言（含 5 处作者脚注、标题、证明引导句与列表）逐句与英文核对；含自然语言的公式行核对逻辑连接词、否定、条件、量词、情态与修饰范围，纯公式段只抽看并与上下文衔接检查，不做机械 token 对照。**ch38 后半 L112–L270（今日新补全）逐句重点核对**并核对术语；亦抽查了公式行与原摘录是否一致。
- 行号：均指 `源码/chunks/chNN.tex` 的 1-based 行号；另附摘录行号。ch36–ch40、ch42 译文与摘录行号一一对应；ch41 内容行同号，仅摘录末尾多一空行。
- 分级：**S** 严重（结论错、否定/条件/量词/情态被改、整段遗漏、无依据增译、术语张冠李戴、不可理解等）；**G** 一般（语义偏差但结论大体不变、明显病句/翻译腔、指代不明、术语与冻结表不一致、修饰范围错等）；**A** 建议（措辞可更准确通顺、标点空格小疵，不阻断）。
- 本次只写本报告；未改动任何译文、共享表或其他文件，未做 git。

## 总览

| 块 | 译文行数 | S | G | A | 结论 |
|---|---:|---:|---:|---:|---|
| ch36 | 72 | 0 | 0 | 0 | 未发现需处理项；语义忠实 |
| ch37 | 79 | 0 | 0 | 0 | 未发现需处理项；语义忠实 |
| ch38 | 272 | 0 | 4 | 7 | 整体忠实，无 S；4 处 G（均在 L112 以后的新译段）、7 处 A |
| ch39 | 104 | 0 | 0 | 1 | 公式密集块，未发现语义问题；1 处语序建议 |
| ch40 | 109 | 0 | 0 | 2 | 语义忠实；2 处可读性/术语明晰建议 |
| ch41 | 375 | 0 | 0 | 3 | 语义忠实；跨块体例与语序建议 3 处 |
| ch42 | 228 | 0 | 0 | 1 | 语义忠实；1 处翻译腔建议 |
| **合计** | **1239** | **0** | **4** | **14** | **共 18 项；无 S 级；ch36、ch37 未发现需处理项** |

### 术语与体例核对

逐条查过 `术语冻结.md` 与 `glossary.tsv`：K 理论 Donaldson 不变量 / K 理论、$U$-平面（求值、积分）、瞬子、穿墙、mock 模形式、mock Jacobi 形式、Jacobi 形式、Appell–Lerch 和、多对数 / 二重对数、Seiberg–Witten、Göttsche–Nakajima–Yoshioka、扇 / 锥 / 对偶锥、环面簇 / 环面曲面、环面作用、除子 / Weil 除子、线丛、单极子方程、边缘稳定墙、整体对称性、逸度、部分 theta 函数、SW 基本类、全纯 Euler 示性数等均按冻结表或 `glossary.tsv` 使用，**未发现硬冲突**。仅两处体例/用词需 Lead 定夺（均非硬冲突，已列条目）：patch 在 ch41 作"坐标卡"、在 ch42 等块作"坐标片"（A-11）；gauged 在 ch40 作"被规范化"，与 ch23 一致但易与 normalization 混（A-10）。

---

## ch36（72 行）— S 0 / G 0 / A 0

**未发现需处理项。**

全块为序参量 $U$ 的瞬子计数精确结果：标题、2 处作者脚注（局域化公式的失效范围与"单极子冒泡"例外；$k$ 瞬子扇区的求和约定）、5 段自然语言与收束句均逐句核对。`instanton counting`（瞬子计数）、`flavor symmetry fugacity`（味对称性逸度）、`Jeffrey-Kirwan prescription`（规则）、`Weyl transformation`（Weyl 变换）、"up to $\mathcal O(\mathcal R^4)$"、"set $a=a_1=-a_2$ in the end"等范围、条件、时态均无改动，无漏译、增译或术语错位。

---

## ch37（79 行）— S 0 / G 0 / A 0

**未发现需处理项。**

多对数的定义、收敛域（整数 $n$、$|z|<1$、$z=0$ 周围开单位圆盘）、$n=1$ 的分支点、积分递推与主分支（$-\pi<\arg(1-z)\le\pi$）、$x>1$ 跨割线跃变、$-1/8$ 无关的 Bernoulli 多项式恒等式、归纳法证明的每一步引导语均逐句核对。`dilogarithm`（二重对数）、`principal branch`（主分支）、`Bernoulli polynomials`（Bernoulli 多项式）、`analytic continuation`（解析延拓）等无偏差；"the identity is maintained for $n+1$"译"对 $n+1$ 仍然成立"准确。

---

## ch38（272 行）— S 0 / G 4 / A 7

### G-01（ch38:L112；摘录 L112）
- **原文摘句**：`To write the sum over $l$ and $m$ in terms of the Appell-Lerch sum \eqref{Mtuv}, note that the $q$-expansion of $v$ (\ref{vsmallR}) has exponents in $-1/8 \mod 1/4$.`
- **现译**：`为将关于 $l$ 与 $m$ 的求和用 Appell–Lerch 和 \eqref{Mtuv} 表示，注意 $q$-展开中 $v$（\ref{vsmallR}）的指数属于 $-1/8 \mod 1/4$。`
- **问题说明**：原意是"$v$ 的 $q$-展开中，$q$ 的幂次属于 $-1/8 \pmod{1/4}$"。现译"$q$-展开中 $v$ 的指数"把"指数"挂到了 $v$ 上，字面成了一个不存在的量（$v$ 本身不是单项式），读者无法由此看出下文"只取 $v$ 的偶次幂"的论证从何而来。属数学对象错位/指代不明，但后续公式与结论不受影响，列 G。
- **建议改法（可直接替换）**：`为将关于 $l$ 与 $m$ 的求和用 Appell–Lerch 和 \eqref{Mtuv} 表示，注意 $v$（\ref{vsmallR}）的 $q$-展开中 $q$ 的幂次属于 $-1/8 \mod 1/4$。`

### G-02（ch38:L118 脚注；摘录 L118）
- **原文摘句**：`This hinges at the fact that in \eqref{GNYseries} the exponent of $C$ is $(n+3)^2-1$ rather than $(n+3)^2$, and is contrary to the function within the straight brackets in Eq. (\ref{eq:Phi-zero-CP2n}).`
- **现译**：`这取决于以下事实：在 \eqref{GNYseries} 中 $C$ 的指数是 $(n+3)^2-1$ 而不是 $(n+3)^2$，这与式（\ref{eq:Phi-zero-CP2n}）方括号内的函数相反。`
- **问题说明**：作者英文此处本身省了主语（大意为"而式（\ref{eq:Phi-zero-CP2n}）方括号内函数的情形相反/不同"）。现译"与……函数相反"把"相反"直接搭配到"函数"上，中文不成立，读者不知道是比较数值、符号还是奇偶性。属直译病句/指代不明，列 G；按语义顺译即可，不改断言。
- **建议改法（可直接替换）**：`这取决于以下事实：在 \eqref{GNYseries} 中 $C$ 的指数是 $(n+3)^2-1$ 而不是 $(n+3)^2$；式（\ref{eq:Phi-zero-CP2n}）方括号内的函数则不是这种情形。`

### G-03（ch38:L163；摘录 L163）
- **原文摘句**：`It may seem surprising that such functions occur here, although precisely such functions do also occur in the case of generating functions of Poincaré polynomials of instanton moduli spaces.`
- **现译**：`这类函数出现在此处也许令人惊讶，尽管恰是这类函数也出现在瞬子模空间的 Poincaré 多项式的生成函数中。`
- **问题说明**：`although precisely such functions do also occur` 是"（看似意外，）不过/其实恰恰是这类函数也……"的转折让步，`precisely…do also occur` 是强调。现译"尽管恰是这类函数也出现在"语序黏着，"尽管……也……"又容易被读成假设让步，转折强调的意味丢失，属明显翻译腔，列 G。
- **建议改法（可直接替换）**：`这类函数出现在此处也许令人惊讶，不过，恰恰是这类函数也出现在瞬子模空间的 Poincaré 多项式的生成函数中。`

### G-04（ch38:L49 脚注；摘录 L49）
- **原文摘句**：`These data is presented in \cite{Gottsche:2006bm} somewhat differently in terms of generating functions $P_d(t)$ (and $Q_d(t)$ for $\mu=1/2$) that run over $n$ and with $d$ the dimension of the moduli space.`
- **现译**：`这些数据在 \cite{Gottsche:2006bm} 中以略有不同的方式用生成函数 $P_d(t)$（以及 $Q_d(t)$，对应 $\mu=1/2$）给出，这些生成函数对 $n$ 遍历，且 $d$ 是模空间的维数。`
- **问题说明**：`run over n` 指生成函数以 $n$ 为求和/遍历指标（"对 $n$ 求和"）；现译"对 $n$ 遍历"动宾倒置，读来不成句，且"遍历"在中文数学中常另有所指。属明显病句/翻译腔，列 G。
- **建议改法（可直接替换）**：`这些数据在 \cite{Gottsche:2006bm} 中以略有不同的方式用生成函数 $P_d(t)$（以及 $Q_d(t)$，对应 $\mu=1/2$）给出；这些生成函数以 $n$ 为求和指标，且 $d$ 是模空间的维数。`

### A-01（ch38:L24–L25；摘录 L24–L25）
- **原文摘句**：`we let $d=4c_2-c_1^2-3$ be the complex dimension of the moduli space.`
- **现译**：`令 $d=4c_2-c_1^2-3$ 为复模空间的维数。`
- **问题说明**："复"紧贴"模空间"，易被读成"复模空间"（complex moduli space）的维数；原意是"模空间的复维数"。语义可推知，属语序建议。
- **建议改法（可直接替换）**：`令 $d=4c_2-c_1^2-3$ 为模空间的复维数。`

### A-02（ch38:L59；摘录 L59）
- **原文摘句**：`\CO(\CR^{13})\text{ or less},& n=-2,-1, \\`
- **现译**：`\CO(\CR^{13})\text{ or less},& n=-2,-1, \\`
- **问题说明**：公式分段表内的说明文字 `or less` 仍为英文（在 `\text{}` 内）。此处照录公式本身合体例，故只列建议；若 Lead 允许中文化公式内的说明文字，可改。
- **建议改法（可直接替换）**：`\CO(\CR^{13})\text{或更低阶},& n=-2,-1, \\`

### A-03（ch38:L112；摘录 L112）
- **原文摘句**：`To simplify the analysis, we replace $n+3$ by $n$ on the right-hand side of Eq. (\ref{GNYseries}).`
- **现译**：`为简化分析，我们将 $n+3$ 替换为 $n$，所替换的是式（\ref{GNYseries}）的右端。`
- **问题说明**：后一分句"所替换的是……右端"把地点状语拆成判断句，信息重复、节奏拖沓，可压缩成一处定语。
- **建议改法（可直接替换）**：`为简化分析，我们将式（\ref{GNYseries}）右端的 $n+3$ 替换为 $n$。`

### A-04（ch38:L112；摘录 L112）
- **原文摘句**：`Since the combination of all other terms within the straight brackets in (\ref{GNYseries}) have an expansion in $q^{1/4}$, the $q^0$ term only depends on even powers of $v$ in the Taylor expansion of $w$.`
- **现译**：`由于（\ref{GNYseries}）方括号内其余所有项的组合具有 $q^{1/4}$ 的展开，$q^0$ 项只依赖于 $v$ 的偶次幂（在 $w$ 的 Taylor 展开中）。`
- **问题说明**：两处可顺：（1）`have an expansion in q^{1/4}` 中文宜作"可展开为 $q^{1/4}$ 的幂级数"；（2）句末括注"（在 $w$ 的 Taylor 展开中）"与所修饰的"$v$ 的偶次幂"被隔开，属悬置修饰，建议前置。语义尚可辨，列 A。
- **建议改法（可直接替换）**：`由于（\ref{GNYseries}）方括号内其余所有项的组合可展开为 $q^{1/4}$ 的幂级数，$q^0$ 项只依赖于 $w$ 的 Taylor 展开中 $v$ 的偶次幂。`

### A-05（ch38:L124；摘录 L124）
- **原文摘句**：`We proceed by rewriting the first term.`
- **现译**：`我们通过改写第一项继续。`
- **问题说明**："通过……继续"是 `proceed by` 的逐词直译，中文不顺。
- **建议改法（可直接替换）**：`下面我们改写第一项。`

### A-06（ch38:L135；摘录 L135）
- **原文摘句**：`Now we can carry out the sum over $m$ as a geometric series,`
- **现译**：`现在，我们可以作为几何级数完成对 $m$ 的求和，`
- **问题说明**："作为几何级数完成对 $m$ 的求和"搭配生硬，宜说"将关于 $m$ 的求和作为几何级数算出"。
- **建议改法（可直接替换）**：`现在，我们可以将关于 $m$ 的求和作为几何级数算出，`

### A-07（ch38:L177；摘录 L177）
- **原文摘句**：`We will next relate this expression to the result in Eq. (\ref{eq:Phi-zero-CP2n}) obtained from the $U$-plane in terms of $G_{0,n}$ (\ref{G0n}).`
- **现译**：`接下来，我们将这一表达式与式 \eqref{eq:Phi-zero-CP2n} 中由 $U$-平面以 $G_{0,n}$（\ref{G0n}）表示的结果联系起来。`
- **问题说明**：原译"由 $U$-平面以 $G_{0,n}$ 表示的结果"把 `obtained from the U-plane` 与 `in terms of G` 压进同一状语串，读起来像"$U$-平面表示 $G$"，修饰层次不清；宜明说"由 $U$-平面得到、用 $G$ 表示的结果"。
- **建议改法（可直接替换）**：`接下来，我们将这一表达式与式 \eqref{eq:Phi-zero-CP2n} 中由 $U$-平面得到、用 $G_{0,n}$（\ref{G0n}）表示的结果联系起来。`

**ch38 块结论**：译文整体忠实，术语（K 理论、$U$-平面、mock Jacobi 形式、Appell–Lerch 和、部分 theta 函数、Weil 等）准确统一；**无 S**。前半 L1–L110 只有 A-01、A-02 两处措辞/公式内文字建议；**今日新补全的后半 L112–L270 逐句核对，未发现漏译、增译或逻辑、否定、条件、时态情态的改变**，G-01～G-04 均落在此段的表述层面（数学对象错位、直译病句、翻译腔），另有 A-03～A-07。L202–L270 的"类似操作""特殊化""代入式……联系到 $G_{1/2,n}$"等长句逻辑链完整。

---

## ch39（104 行）— S 0 / G 0 / A 1

### A-08（ch39:L11；摘录 L11）
- **原文摘句**：`This gives for the first terms of the $q_1$-expansion for $v_1$,`
- **现译**：`由此得到 $q_1$-展开中 $v_1$ 的前几项，`
- **问题说明**：语序把"$q_1$-展开"放到"$v_1$"之前，初读像"$q_1$-展开中的 $v_1$"；宜以 $v_1$ 为主语、展开式为定语。属语序建议。
- **建议改法（可直接替换）**：`由此得到 $v_1$ 的 $q_1$-展开的前几项，`

**ch39 块结论**：本块为四个强耦合尖点的局部耦合展开，几乎全为公式；各尖点的局部坐标引入句、"于是得到/可以推出/得到首项"等引导语、`where we used that ... for small q1` 的限定（L35）及 `or reversely` 的逆向定义（L39–L40、L60–L61、L82–L83）均完整准确。无 S/G，仅 A-08 一处语序建议。

---

## ch40（109 行）— S 0 / G 0 / A 2

### A-09（ch40:L88；摘录 L88）
- **原文摘句**：`with the $j^{th}$ $\mathrm{U}(1)$ factor acting only on $M_j$ and taking $M_j \mapsto e^{i\theta_j}M_j$.`
- **现译**：`该群的 $j^{th}$ $\mathrm{U}(1)$ 因子仅作用于 $M_j$，并作 $M_j \mapsto e^{i\theta_j}M_j$ 的变换。`
- **问题说明**：叙述文字中保留英文序数上标 `j^{th}`，中文可读性差；源为数学记号，不改数学即可改为"第 $j$ 个"。
- **建议改法（可直接替换）**：`该群的第 $j$ 个 $\mathrm{U}(1)$ 因子仅作用于 $M_j$，并作 $M_j \mapsto e^{i\theta_j}M_j$ 的变换。`

### A-10（ch40:L88；摘录 L88）
- **原文摘句**：`The diagonal $\mathrm{U}(1)$ with $\theta_j=\theta$ for all $j$ is gauged, while a complementary subgroup $\cong \mathrm{U}(1)^{N-1}$ is a global symmetry.`
- **现译**：`对所有 $j$ 都有 $\theta_j=\theta$ 的对角 $\mathrm{U}(1)$ 被规范化，而一个补子群 $\cong \mathrm{U}(1)^{N-1}$ 是整体对称性。`
- **问题说明**：`gauged` 译"被规范化"与 ch23:L67 用法一致，不构成对冻结表的硬冲突；但在中文里"规范化"也常对应 normalization（本块 L62 的 normalization 即译"归一化"），这里与"整体对称性"对照，宜直接说"是规范对称性/被规范"，以免读者误认作归一化。属措辞明晰建议（若 Lead 决定统一改，ch23:L67 需同步）。
- **建议改法（可直接替换）**：`对所有 $j$ 都有 $\theta_j=\theta$ 的对角 $\mathrm{U}(1)$ 是规范对称性，而一个补子群 $\cong \mathrm{U}(1)^{N-1}$ 是整体对称性。`

**ch40 块结论**：扰动 SW 方程的物理推导、$\bar{\CQ}$-恰当项与 $c$ 非零的理由、完全平方整理、积掉 $D$、修正 SW 方程与跃变位置、多单极子方程（含两个归一化条件）、定义与脚注、虚拟复维数、$\mathrm{U}(1)^N$ 对称性、万有线丛与 $\mu$-映射、等变积分、边缘稳定墙条件等全部逐句核对，**未发现漏译、错译、条件/量词改动或增译**；无 S/G，仅 A-09、A-10 两处。

---

## ch41（375 行）— S 0 / G 0 / A 3

### A-11（ch41:L140，另见 L198、L229、L290；摘录同号）
- **原文摘句**：`The local patch $U_\ell \cong \mathbb{C}^2$ corresponding to the cone $\sigma^{(\ell)}$ is defined by ...`（patch）
- **现译**：`与锥 $\sigma^{(\ell)}$ 对应的局部坐标卡 $U_\ell \cong \mathbb{C}^2$ 由 ... 定义 ...`
- **问题说明**：patch 在本块 L140、L198（"其他坐标卡"）、L229（"相邻坐标卡"）、L290（"每个局部坐标卡"）均作"坐标卡"；ch42:L40/L134/L167/L194 及其他块（据 handoff，ch26、ch31、ch44、ch46）作"坐标片"。`glossary.tsv` 未冻结该词，非硬冲突，但同一篇附录 I 内前后两小节用词不一致，建议统一为多数写法"坐标片"（若 Lead 决定统一为"坐标卡"，则改 ch42 等其余块）。
- **建议改法（可直接替换）**：ch41 内 `局部坐标卡`→`局部坐标片`（L140、L290）、`其他坐标卡`→`其他坐标片`（L198）、`相邻坐标卡`→`相邻坐标片`（L229）；其余字句及公式不动。示例 L140：`与锥 $\sigma^{(\ell)}$ 对应的局部坐标片 $U_\ell \cong \mathbb{C}^2$ 由 $y_s \neq 0$ 定义，但对 $s= \ell , \ell +1$ 除外。`

### A-12（ch41:L140；摘录 L140）
- **原文摘句**：`The local patch $U_\ell \cong \mathbb{C}^2$ corresponding to the cone $\sigma^{(\ell)}$ is defined by $y_s \neq 0$ except for $s= \ell , \ell +1$.`
- **现译**：`与锥 $\sigma^{(\ell)}$ 对应的局部坐标卡 $U_\ell \cong \mathbb{C}^2$ 由 $y_s \neq 0$ 定义，但对 $s= \ell , \ell +1$ 除外。`
- **问题说明**："由……定义，但……除外"把限定语后置且用"但"衔接，稍绕、易生歧义；把"除……外"前置更合数学文风。仅措辞建议。
- **建议改法（可直接替换）**：`与锥 $\sigma^{(\ell)}$ 对应的局部坐标卡 $U_\ell \cong \mathbb{C}^2$ 由除 $s= \ell , \ell +1$ 外的所有 $y_s \neq 0$ 定义。`（若采纳 A-11，则此处"坐标卡"作"坐标片"）

### A-13（ch41:L301；摘录 L301）
- **原文摘句**：`On the intersection $U_{\ell} \cap U_{\ell+1}$, defined by $y_s \neq 0$ for all $s\neq \ell +1$, we find using \eqref{inequalities for vec n} that`
- **现译**：`在由对所有 $s\neq \ell +1$ 的 $y_s \neq 0$ 定义的交 $U_{\ell} \cap U_{\ell+1}$ 上，利用 \eqref{inequalities for vec n} 可得`
- **问题说明**："由对所有……的 $y_s\neq0$ 定义"语序堆叠，"对"的宾语悬空，易读成"对所有 $s$，由 $y_s\neq0$ 定义"；把条件括注后置更清楚。属语序/病句建议。
- **建议改法（可直接替换）**：`在由 $y_s \neq 0$（对所有 $s\neq \ell +1$）定义的交 $U_{\ell} \cap U_{\ell+1}$ 上，利用 \eqref{inequalities for vec n} 可得`

**ch41 块结论**：环面几何的组合定义（格、对偶格、凸有理多面锥、对偶锥、面、扇）、两个性质的证明、由齐次坐标的商构造、局部坐标与转移、$(\mathbb C^*)^2$ 环面作用与递推、$A^{\ell,\ell'}$ 矩阵、除子/线丛/典范类/相交数等全部逐句核对；证明中的"这意味着 $a=-1$""可直接推广到任意 $\ell$""注意有 $\chi-2$ 个独立关系"等均准确，**无漏译、错译或逻辑改变**。无 S/G；A-11～A-13 为跨块体例与语序建议。译文与摘录仅差末尾一个空行，无内容缺失。

---

## ch42（228 行）— S 0 / G 0 / A 1

### A-14（ch42:L81；摘录 L81）
- **原文摘句**：`Since $X$ is a 4d compact manifold, the integral only receives contributions from the four-form part of the integrand.`
- **现译**：`由于 $X$ 是四维紧致流形，该积分只从被积函数的四形式部分获得贡献。`
- **问题说明**："只从……获得贡献"是 `receive contributions from` 的逐词直译，中文宜以"被积函数"作主语，属翻译腔建议。
- **建议改法（可直接替换）**：`由于 $X$ 是四维紧致流形，被积函数只有四形式部分对该积分有贡献。`

**ch42 块结论**：通量的等价类定义、以 $\{D_\ell,\ell=3,\dots,\chi\}$ 为基、$\mathfrak p_1,\mathfrak p_2$ 标记代表元与求和规则、相邻坐标片库仑分支变量之差的等价类不变性、两通量相交式、等变除子 $D_s^{\rm eq}=D_s+\nu_s$ 的两种验证、$\mathbb{CP}^2$ 的扇/对偶向量/三坐标片/除子局部方程/转移函数/典范丛推导等全部逐句核对，**未发现漏译、错译、指代或量词改动**。无 S/G；仅 A-14 一处。本块的"坐标片"与 ch42 自身一致；与 ch41"坐标卡"的统一见 A-11。

---

## 附：照录未计的原文疑似疑点（不计 S/G/A，亦非译文错误）

- **ch38**：L58 `\CO(\CR^{13})\cdots`、L80 `19432\CR^{12}\cdots` 缺 `+`、L188 `Eq. s (5.61)` 等均为作者源排版/用词疑点，译文照录；L59 `\text{ or less}` 英文已单列 A-02（可选）。
- **ch39**：L61（源 L60–L61）把 $U_3$ 的逆变换写成 $\tau_2=-1/(\tau-4)$、$v_2=-v/(\tau-4)$，与同段 $\tau_3,v_3$ 不一致；照录未改。
- **ch40**：L37 末项 $F^{(I)}$ 与 L31 的 $F^{(1)}$ 不一致；L62、L70、L75、L79 的 $A^{(j)}$、$A^j$、$A_j$ 混用；L24 `fieldspace` 连写。均照录，非译误。
- **ch41**：L49 $h_s$ 与同行 $h_\ell$ 不一致；L284、L315 写 $D_\ell$ 支撑在 $U_{\ell-1}\cap U_\ell$（交集），而 ch42:L142 写支集包含于 $U_{\ell-1}\cup U_\ell$（并集），且 ch42:L145–L150 两片均有方程，疑 ch41 的 $\cap$ 为笔误；L83/L94 的 $n$ 与 $\vec n$、L273 的 $A^{1,l}$ 与 $\ell$ 不统一。均照录，未改公式，也不计译误。
- **ch42**：L175 以 $\mathfrak p$ 指除子（上下文多作 $\boldsymbol p$）；L191 `equivalent class` 疑为 `equivalence class`，译文按"等价类"理解。均照录，不计译误。

---

## 最需 Lead 回改 Top 5

1. **G-01（ch38:L112）**：新译段开头把"$v$ 的 $q$-展开中 $q$ 的幂次"写成"$q$-展开中 $v$ 的指数"，数学对象错位，建议立即回改（给出可直接替换句）。
2. **G-02（ch38:L118 脚注）**："这与……方括号内的函数相反"直译成病句/指代不明，建议顺译为"……函数则不是这种情形"。
3. **G-03（ch38:L163）**："尽管恰是这类函数也出现在……"转折强调含混、翻译腔明显，建议改"不过，恰恰是这类函数也出现在……"。
4. **G-04（ch38:L49 脚注）**："这些生成函数对 $n$ 遍历"动宾倒置，建议改"以 $n$ 为求和指标"。
5. **A-10（ch40:L88）**："对角 $\mathrm{U}(1)$ 被规范化"易被误读为归一化，建议改"是规范对称性"（与 ch23:L67 同步；另 A-11 的"坐标卡/坐标片"跨块统一请 Lead 一并定夺）。

**合计：S 0 / G 4 / A 14（共 18 项）；无 S 级问题；ch36、ch37 未发现需处理项。**
