# ch05a 块交稿报告

块：第 5 章 §5.1–§5.3（原书 pp.75–87；底本 PDF p-087–p-099）
译稿：`源码/chunks/ch05a.tex`（765 行、24 778 字符、汉字 4 975 个）
编译：`tools/check_chunk.py ch05a` → **error 0 / undefined 0 / missing char 0 / Overfull 0**，Underfull 1；xelatex 日志 `Output written ... (11 pages)`

---

## 1. 结构对照（编号一处不缺）

| 原书编号 | 中文标题 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| 章导语 | — | 75 | `\chapter` 后 4 段（依次 1:1） |
| §5.1 | 顶点代数的模 | 76 | `\section` + `sec:5.1` |
| 5.1.1 | 定义（$V$-模；$Y_M$ 公式无编号） | 76 | `def:5.1.1` |
| 5.1.2 | 命题（$\partial_z$ 与局部性） | 76 | `thm:5.1.2` |
| 5.1.3 | 证明 | 76 | `\statement{证明}` |
| 5.1.4 | 注（第二公理可减弱） | 77 | `\statement{注}` |
| 5.1.5 | $\widetilde{U}(V)$-模与 $V$-模 | 78 | `\para{5.1.5}` |
| 5.1.6 | 定理（三范畴等价） | 78 | `thm:5.1.6` |
| 5.1.7 | 证明（式 (5.1.3)–(5.1.6)） | 78–79 | `\statement{证明}` |
| 5.1.8 | 特殊情形 | 80 | `\para{5.1.8}` |
| 5.1.9 | 定义（共形 $V$-模；$L^M_n$ 公式无编号） | 80 | `def:5.1.9` |
| §5.2 | 一维整格相伴的顶点代数 | 80 | `\section` + `sec:5.2` |
| 5.2.1 | 外尔代数上的模 | 80–81 | `\para{5.2.1}` |
| 5.2.2 | 引理（不可约模的分类） | 81 | `thm:5.2.2` |
| 5.2.3 | 证明 | 81 | `\statement{证明}` |
| 5.2.4 | Virasoro 作用（式 (5.2.1)） | 81–82 | `\para{5.2.4}` |
| — | 超情形正规序乘积（无编号） | 82 | 5.2.5 前一段 |
| 5.2.5 | 命题（$V_{\sqrt{N}\Z}$ 的结构） | 82 | `thm:5.2.5` |
| 5.2.6 | 证明（式 (5.2.2)–(5.2.10)） | 82–84 | `\statement{证明}` |
| 5.2.7 | 注（玻色顶点算子） | 84 | `\statement{注}` |
| 5.2.8 | 其他共形向量 | 84–85 | `\para{5.2.8}` |
| §5.3 | 玻色–费米对应 | 85 | `\section` + `sec:5.3` |
| 5.3.1 | 自由费米顶点超代数（式 (5.3.1)–(5.3.4)、顶点算子清单） | 85–86 | `\para{5.3.1}` |
| 5.3.2 | 定理（玻色–费米对应） | 86 | `thm:5.3.2` |
| 5.3.3 | 证明（式 (5.3.5)–(5.3.7)） | 86–87 | `\statement{证明}` |
| 5.3.4 | 共形向量（式 (5.3.8)–(5.3.10)） | 87 | `\para{5.3.4}` |
| 5.3.5 | 应用：Jacobi 三重积恒等式（至 $\text{ch}\bigwedge$ 的定义止） | 87 | `\para{5.3.5}` |

编号断言全部译出（含 5.1.2/5.1.6/5.2.2/5.2.5/5.3.2 各命题定理及其证明、5.1.1/5.1.9 两条定义、5.1.4/5.2.7 两条注），无跳过、无合并；5.1.8 末尾的“反之”一段与 5.2.8 末段均保留。

**块边界**：本节止于 p.87 末行 `ch ∧ = Σ dim ∧_{n,m} q^n u^m`；p.88 起「Recall that $\deg\psi_n=\deg\psi^*_n=-n$」属 ch05b，未越界。

---

## 2. 公式核对清单（逐条对页面图 p-087…p-099，非文字层）

文字层把 $\widetilde{U}(V)$、$\widetilde{\mathcal H}$、$\bigwedge$ 分别讹成 `eU(V)`、`eH`、`V`（§5.3 全篇的 `V` 都是大楔形符号），以下每条均以页面图为准。

- ✔ 5.1.1 定义：$Y_M\colon V\to\End M[[z^{\pm1}]]$、$Y_M(A,z)=\sum_{n\in\Z}A^M_{(n)}z^{-n-1}$（p.76，**原书无编号**，已改为 `\[...\]`）
- ✔ 5.1.1 公理三条，尤其 $Y_M(A,z)Y_M(B,w)C\in M((z))((w))$、$Y_M(B,w)Y_M(A,z)C\in M((w))((z))$、$Y_M(Y(A,z-w)B,w)C\in M((w))((z-w))$（p.76）
- ✔ (5.1.1) $\partial_zY[A,z]=Y[TA,z]$；（5.1.2）$Y[A_{(-1)}\cdot B,z]=:Y[A,z]Y[B,z]:,\ \forall A,B\in V$（p.78）
- ✔ $\widetilde{U}(U(V))=\varprojlim U(U(V))/I_N$，$I_N$ 由 $A_{[n]}$（$n>N$）生成（p.78）
- ✔ (5.1.3)(5.1.4)；✔ (5.1.5)(5.1.6)（p.79）；(5.1.6) 的正规序乘积写法为 $:Y[T^mA,w]Y[B,w](z-w)^m:$（冒号包到 $(z-w)^m$ 为止，$C$ 在冒号外），照排
- ✔ p.79 无编号式 $Y[A_{(-m-1)}\cdot B,z]=\frac1{m!}:Y[T^mA,w]Y[B,w]:$（原书左端 $z$、右端 $w$，照排，见第 5 节疑点 2）
- ✔ 5.1.9 的 $Y_M(\omega,z)=\sum L^M_nz^{-n-2}$（p.80，**原书无编号**）
- ✔ $[L^M_{-1},Y_M(A,z)]=Y_M(TA,z)=\partial_zY_M(A,z)$（p.80）
- ✔ (5.2.1) $L_n=\frac12\sum_{m\in\Z}:b_mb_{n-m}:$，中心荷 1（p.81）
- ✔ 超情形 $:A(z)B(w):=\sum_{n\in\Z}\bigl(\sum_{m<0}A_{(m)}B_{(n)}z^{-m-1}+(-1)^{\alpha\beta}\sum_{m\ge0}B_{(n)}A_{(m)}z^{-m-1}\bigr)w^{-n-1}$（p.82）
- ✔ (5.2.2) $\partial_zV_\lambda(z)=\lambda:b(z)V_\lambda(z):$；$b(z)V_\lambda(w)=\frac{\lambda V_\lambda(w)}{z-w}+:b(z)V_\lambda(w):$；(5.2.3)（p.82）
- ✔ (5.2.4)（指数 $-n-\lambda^2/2$）、(5.2.5)(5.2.6)(5.2.7)（p.82–83）；(5.2.8) 两个 $\exp$ 的求和分别为 $n<0$、$n>0$，系数 $-\lambda\frac{b_n}{n}z^{-n}$（p.83）
- ✔ $z^{\lambda b_0}$ 在 $\pi_{k\sqrt{N}}$ 上成 $z^{mkN}$（p.83）；$[T,V_\lambda(z)]=\lambda:b(z)V_\lambda(z):=\partial_zV_\lambda(z)$；$[b(z),V_\lambda(w)]=\lambda V_\lambda(w)\delta(z-w)$（p.83）
- ✔ $\bigl[\sum_{n>0}\frac{b_n}{n}z^{-n},\sum_{m<0}\frac{b_m}{m}w^{-m}\bigr]=-\sum_{n>0}\frac1n(\frac wz)^n=\log(1-\frac wz)$（p.83）
- ✔ (5.2.9) 及 $:V_\lambda(z)V_\mu(w):$ 的两行展开（第二行起首为 $\cdot\exp$，与原书同）（p.83–84）
- ✔ $(z-w)^{\lambda\mu}$ 的解释、局部性条件 $(z-w)^MV_\lambda V_\mu=(-1)^{p(\lambda)p(\mu)}(z-w)^MV_\mu V_\lambda$、$S_\lambda S_\mu=(-1)^{p(\lambda)p(\mu)+\lambda\mu}S_\mu S_\lambda$（p.84）
- ✔ (5.2.10)（p.84）；$p(m\sqrt N)=m^2N\bmod2$；$N$ 偶纯偶、$N$ 奇则 $\pi_{m\sqrt N}$ 奇偶性为 $m\bmod2$（p.84）
- ✔ (5.3.1) $[\psi_n,\psi_m]_+=[\psi^*_n,\psi^*_m]_+=0$、$[\psi_n,\psi^*_m]_+=\delta_{n,-m}$；(5.3.2)(5.3.3)(5.3.4)（p.85）
- ✔ 顶点算子三条：$Y(\psi_{-1}|0\rangle,z)=\psi(z)$、$Y(\psi^*_0|0\rangle,z)=\psi^*(z)$、一般单项式（两条：系数 $\prod\frac1{(-n_i-1)!}\prod\frac1{(-m_j)!}\cdot$ 与下一行起首的 $\cdot:\partial_z^{-n_1-1}\psi(z)\cdots\partial_z^{-m_l}\psi^*(z):$，两个点号均照排）（p.85）
- ✔ $[T,\psi_n]=-n\psi_{n-1}$、$[T,\psi^*_n]=-(n-1)\psi^*_{n-1}$；$\Z_+$-分次 $-\sum n_i-\sum m_j$（p.85）
- ✔ parity 写作 $\bar1$（页面图为带横的 1，非文字层的 `1`）（p.86）
- ✔ $[\psi(z),\psi(w)]_+=[\psi^*(z),\psi^*(w)]_+=0$、$[\psi(z),\psi^*(w)]_+=\delta(z-w)$（p.86）
- ✔ $\deg|m\rangle=\frac12m(m-1)$、$\deg b_n=-n$（用 $Y(\omega_{-1/2},z)$ 而非 $Y(\omega_0,z)$）（p.86）
- ✔ (5.3.5)(5.3.6)（p.86；(5.3.6) 有笔误，见第 3 节）；$V_1(z)=\sum\phi^*_nz^{-n}$、$V_{-1}(z)=\sum\phi_nz^{-n-1}$（p.86）
- ✔ $[\phi_n,\phi_m]_+=[\phi^*_n,\phi^*_m]_+=0$、$[\phi_n,\phi^*_m]_+=\delta_{n,-m}$；$\phi_n|0\rangle=0\ (n\ge0)$、$\phi^*_n|0\rangle=0\ (n>0)$（p.86）
- ✔ $\rho(\psi_n\psi_{n+1}\cdots\psi_{-1}|0\rangle)=|n\rangle\ (n<0)$、$\rho(\psi^*_{-n+1}\psi^*_{-n+2}\cdots\psi^*_0|0\rangle)=|n\rangle\ (n>0)$（p.86）
- ✔ (5.3.7)；$\rho^{-1}(b(z))=h(z)\overset{\text{def}}{=}:\psi^*(z)\psi(z):$；$h^2_{-1}|0\rangle$ 与 $h_{-2}|0\rangle$ 两式（p.87）
- ✔ (5.3.8) $\mu=\lambda+\frac12$；(5.3.9)（右端第二项原书即写作 $\psi(z)^*$，照排）；(5.3.10)（p.87）
- ✔ $\deg\psi_n=-\mu-n$、$\deg\psi^*_n=\mu-n$；$\text{ch}\bigwedge=\sum_{n,m}\dim\bigwedge_{n,m}q^nu^m$（p.87）

**公式总量**：带编号 26 条（(5.1.1)–(5.1.6)、(5.2.1)–(5.2.10)、(5.3.1)–(5.3.10)），编号、顺序与原书完全一致；无编号 display 45 组（`\[...\]` 45 对、其中 `aligned` 5 处）。**两处原书无编号的公式（5.1.1 定义式、5.1.9 的 $L^M_n$ 式）已按原书不编号**，不用自动编号。

---

## 3. 原文笔误（4 处，详见 `ch05a-formula-fixes.tsv`）

| 页 | 位置 | 原文 | 应为 | 处理 |
| --- | --- | --- | --- | --- |
| 78 | 5.1.7 证明 | $(TA)^M_{(n)}=-nA^M_{(n)}$ | $-nA^M_{(n-1)}$ | 照排 + 页下【原文如此】+ `\zhnote` |
| 81 | 5.2.3 证明 | $b_m$（$m<0$）的次数为负 | $m>0$ | 照排 + 页下【原文如此】+ `\zhnote` |
| 84 | 5.2.6 证明 | $c_{\sqrt N,m\sqrt N}=1$ 对一切 $k\in\Z$ | 对一切 $m\in\Z$ | 照排 + 页下【原文如此】+ `\zhnote` |
| 86 | 式 (5.3.6) | $(z-w):V_1(z)V_{-1}(w):$ | $(z-w):V_{\pm1}(z)V_{\pm1}(w):$ | 照排 + 页下【原文如此】+ `\zhnote` |

说明：文字层另有若干 OCR 噪声（如 `eU`/`eH`/`V`），已据页面图还原，**不登记**为笔误。

---

## 4. 新增术语（18 条，建议由负责人并入 `work/glossary.tsv`）

| 英文 | 中文 | 出处 |
| --- | --- | --- |
| coherent | 相容的 | p.78（§5.1.5） |
| conformal $V$-module | 共形 $V$-模 | p.80（5.1.9） |
| integral lattice | 整格 | p.80（§5.2 导语） |
| rational vertex algebra | 有理顶点代数 | p.75（章导语） |
| orbifold construction | 轨形构造 | p.75（章导语） |
| twisted module | 扭模 | p.75（章导语） |
| coset construction | 陪集构造 | p.75（章导语） |
| BRST construction | BRST 构造 | p.75（章导语） |
| vertex superalgebra | 顶点超代数 | p.82（5.2.5） |
| bosonic vertex operator | 玻色顶点算子 | p.84（5.2.7） |
| free fermionic vertex superalgebra | 自由费米顶点超代数 | p.85（5.3.1） |
| fermionic Fock representation | 费米福克表示 | p.85（5.3.1） |
| Clifford algebra | Clifford 代数（记 $\mathcal{C}l$） | p.85（5.3.1） |
| exterior algebra | 外代数 | p.85（5.3.1） |
| boson-fermion correspondence | 玻色–费米对应 | p.75 / 5.3.2 |
| bc-system | bc 系统 | p.86（§5.3.1） |
| shift operator | 平移算子 | p.83（5.2.6） |
| charge | 荷 | p.87（5.3.5） |

另有 Jacobi triple product identity（Jacobi 三重积恒等式，p.87）、superspace（超空间）、parity（奇偶性）、character（特征标）等按通行译名处理，未单列。

其余术语沿用 glossary 既有译名：module 模、smooth module 光滑模、Fock space 福克空间、Weyl algebra 外尔代数、Heisenberg vertex algebra 海森堡顶点代数、normal ordering 正规序、Virasoro algebra Virasoro 代数、central charge 中心荷、gradation 分次、Moonshine module 月光模、integrable representation 可积表示。

译注（`\zhnote`）共 6 条：4 条【原文如此】+ 2 条（$\bigwedge$ 记号辨析、式 (5.3.10) 验算），密度约每 2.2 页 1 条，未超“每 2–3 页 ≤1 条”。

---

## 5. 疑点与未决事项

1. **“Proposition 5.1.6”应为 Theorem**：p.80「we obtain from Proposition 5.1.6」与 p.80「Lemma 3.4.5 and Proposition 5.1.6 imply」两处，原书 5.1.6 实为定理（Theorem 5.1.6）。已照排为「命题 5.1.6」未改，仅在此记录；若出版方要求，可一并改为「定理 5.1.6」。
2. **p.79 无编号恒等式 $Y[A_{(-m-1)}\cdot B,z]=\frac1{m!}:Y[T^mA,w]Y[B,w]:$** 左端变量为 $z$、右端为 $w$，原书如此。作为恒等式两边的宗量应一致；因非排版错误、无法确证作者本意，照排未改、未加译注。
3. **$Y(T\cdot|\lambda\rangle,z)=\lambda Y(b_{-1}|\lambda\rangle)$**（p.82）末项漏了宗量 `,z`，原书如此，照排。
4. **$\mathcal{C}l$ 的字体**：原书为花体 C 加 l，译稿写作 `\mathcal{C}l`，与页面图字形接近但非逐像素一致；若统一字体可全局替换。
5. **术语“coherent”**：此处指满足正规序关系 (5.1.2) 的 $U'(V)$-模，与同调代数中的「凝聚模」无关，故译「相容的」而非「凝聚的」；已在报告中记明，正文首次出现处附英文原词。
6. **交叉引用**：对第 1、2、3、4、18 章的条目一律按原书编号写成「引理 1.1.4」「注 1.3.2.3」「命题 3.2.5」「命题 3.3.1」「§3.3.6」「§4.3.1」「§18.4.6」等，不用跨块 `\ref`；本块内公式用 `\eqref`（10 处），`undefined` 为 0。
7. **glossary.tsv 未改**：受“只许写四个文件”约束，新增 18 条术语只列在本报告第 4 节。
8. **页数解析**：`check_chunk.py` 报「页数 ?」，因 xelatex 日志中输出路径过长被折行、正则未匹配；实际页数取自日志 `Output written ... (11 pages)`（preamble+本块的编译页数，非原书 13 页）。
