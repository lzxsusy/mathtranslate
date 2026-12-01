# ch03 块交稿报告

块：第 3 章 §3.1–§3.5（原书 pp.47–62；底本 PDF p-059–p-074，其中 p-074 为空白页）
译稿：`源码/chunks/ch03.tex`（846 行、26 242 字符、汉字 4 536 个）
编译：`tools/check_chunk.py ch03` → **error 0 / undefined 0 / missing char 0 / Overfull 0**，Underfull 1；xelatex 日志 `Output written ... (13 pages)`

---

## 1. 结构对照（编号一处不缺）

| 原书编号 | 中文标题 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| 章导语 | — | 47 | `\chapter` 后 4 段合 1 段 |
| §3.1 | Goddard 唯一性定理 | 47–48 | `\section` |
| 3.1.1 | Goddard 唯一性定理 | 47 | `thm:3.1.1` |
| 3.1.2 | 证明 | 47 | `\statement{证明}` |
| 3.1.3 | 引理 $Y(a,z)\vert0\rangle=e^{zT}a$ | 47 | `thm:3.1.3` |
| 3.1.4 | 证明 | 47 | 含 (3.1.1) |
| 3.1.5 | 注（微分方程 + 初始条件） | 48 | `thm:3.1.5` |
| 3.1.6 | 推论 $Y(Ta,z)=\partial_zY(a,z)$ | 48 | `thm:3.1.6` |
| 3.1.7 | 证明（首行为二阶导） | 48 | 同 3.1.6 条 |
| 3.1.8 | 注（两种写法的区别） | 48 | `\statement{注}` |
| §3.2 | 结合性 | 48–50 | `\section` |
| 3.2.1 | 定理（三个表达式 + 式 (3.2.1)） | 48–49 | `thm:3.2.1` |
| 3.2.2 | 注（几何解释 / 解析版 / 式 (3.2.2)） | 49 | `\statement{注}` |
| 3.2.3 | 引理 $e^{wT}Y(A,z)e^{-Tw}=Y(A,z+w)$ | 49 | `thm:3.2.3` |
| 3.2.4 | 证明（形变 Taylor 公式） | 49 | — |
| 3.2.5 | 命题（斜对称，式 (3.2.3)） | 49 | `thm:3.2.5` |
| 3.2.6 | 证明 | 50 | — |
| 3.2.7 | 定理 3.2.1 的证明（式 (3.2.4)(3.2.5)） | 50 | `\para{3.2.7}` |
| §3.3 | 算子乘积展开 | 51–56 | `\section` |
| — | OPE 的定义（式 (3.3.1)） | 51 | `eq:3.3.1` |
| 3.3.1 | 命题（[Kac3]，三条等价） | 51 | `thm:3.3.1` |
| 3.3.2 | 证明（式 (3.3.2)→(3.3.3)，再 (2)→(1)） | 52 | — |
| 3.3.3 | 注（$\widetilde\gamma_j$ 与式 (3.3.4)） | 52 | — |
| 3.3.4 | 正规序乘积与 OPE（式 (3.3.5)–(3.3.9)） | 53 | `\para{3.3.4}` |
| 3.3.5 | 推论（正规序乘积的多重组合公式） | 54 | `thm:3.3.5` |
| 3.3.6 | 交换关系（式 (3.3.10)(3.3.11)(3.3.12)） | 54 | `\para{3.3.6}` |
| 3.3.7 | 命题（傅里叶系数张成李代数） | 54 | `thm:3.3.7` |
| 3.3.8 | 推论（留数 $A_{(0)}$ 是无穷小自同构） | 55 | `thm:3.3.8` |
| 3.3.9 | 注（(3.3.12) 与 (3.3.11) 等价） | 55 | — |
| 3.3.10 | 围道积分与 Borcherds 恒等式（含图） | 55–56 | `\para{3.3.10}` + `fig:3.1` |
| §3.4 | OPE 的例子 | 56–61 | `\section` |
| 3.4.1 | 海森堡顶点代数 | 56–57 | `\para{3.4.1}` |
| 3.4.2 | Kac–Moody 顶点代数（式 (3.4.1)） | 57 | `\para{3.4.2}` |
| 3.4.3 | 共形顶点代数（式 (3.4.2)） | 57–58 | `\para{3.4.3}` |
| 3.4.4 | 共形顶点代数的刻画 | 58 | `\para{3.4.4}` |
| 3.4.5 | 引理（$\omega\in V_2$ 的判别） | 58 | `thm:3.4.5` |
| 3.4.6 | 证明（式 (3.4.3)、PBW、唯一性） | 58–59 | — |
| 3.4.7 | 注（$\Vir_c$ 的不可约性） | 59 | — |
| 3.4.8 | 回到 Segal–菅原构造（式 (3.4.4)(3.4.5)(3.4.6)） | 59–60 | `\para{3.4.8}` |
| 3.4.9 | $\omega_\lambda$ 与中心荷 $1-12\lambda^2$ | 61 | `\para{3.4.9}` |
| §3.5 | 文献注记 | 61 | `\section` |

编号断言全部译出（含原书中不成“定理”的 3.1.2/3.1.4/3.1.7/3.2.4/3.2.6/3.2.7/3.3.2/3.4.6 各条证明），无跳过、无合并。

---

## 2. 公式核对清单（逐条对页面图，非文字层）

下列每条都对照了 p-059…p-073 的页面图；文字层只用来定位。标 ✔ 者与页面图逐符号一致。

- ✔ (3.1.1) $a_{(-n-1)}|0\rangle=\frac{1}{n!}T^n\cdot a$，$n>0$（p.47）
- ✔ 3.1.7 首行 $\partial_z^2Y(a,z)|0\rangle=\partial_z([T,Y(a,z)]|0\rangle)=\partial_z(TY(a,z)|0\rangle)=T\partial_zY(a,z)|0\rangle$（p.48，确是二阶导，照印）
- ✔ (3.2.2) $R(Y(A,z)Y(B,w))=R(Y(Y(A,z-w)B,w))$（p.49）
- ✔ 3.2.4 $\sum_{n\ge0}\frac{w^n}{n!}\partial_z^nY(A,z)=e^{wT}Y(A,z)e^{-Tw}$ 与形式 Taylor 公式 $\sum\frac{w^n}{n!}\partial_z^nf(z)=f(z+w)$（p.49）
- ✔ (3.2.3) $Y(A,z)B=e^{zT}Y(B,-z)A$（p.49）
- ✔ (3.2.4)(3.2.5)（p.50）
- ✔ (3.3.1) $\sum_{n\in\Z}\frac{Y(A_{(n)}\cdot B,w)}{(z-w)^{n+1}}C$（p.51）
- ✔ (3.3.2)(3.3.3)：$\frac1{j!}\gamma_j(w)\partial_w^j\delta(z-w)$、$\sum\frac{\gamma_j(w)}{(z-w)^{j+1}}+:\varphi\psi:$（p.51）
- ✔ (3.3.4) 以 $\widetilde\gamma_j(z)$、$(w-z)^{j+1}$ 记（p.52）
- ✔ (3.3.5)–(3.3.9)（p.53）；尤其 (3.3.7) 中 $\sum_{m\ge0}\frac{(z-w)^m}{m!}:\partial_w^mY(A,w)\cdot Y(B,w):$（页面图确认是 $\partial_w$）
- ✔ 3.3.5 推论的多重正规序乘积（p.54）
- ✔ (3.3.10)；✔ (3.3.11)；✔ $\frac1{n!}\partial_w^n\delta(z-w)=\sum_{m\in\Z}\binom{m}{n}z^{-m-1}w^{m-n}$；✔ (3.3.12)；✔ $\binom{m}{n}$ 的分段定义（p.54）
- ✔ p.55 两个围道积分之差 $=\int\!\!\int_{C^R_z-C^r_z}R(Y(A,z)Y(B,w))f$，再 $=\int\!\!\int_{C^R_z-C^r_z}R(Y(Y(A,z-w)B,w))f=\int\!\!\int_{C^R_z-C^r_z}\sum_{n\in\Z}Y(A_{(n)}\cdot B,w)(z-w)^{-n-1}f$
- ✔ p.56 把 $C^R_z-C^r_z$ 换成 $C^\delta_z(w)$ 后的恒等式；$f=z^mw^k$ 得 (3.3.12)；Newton 型恒等式 $\sum_{j\ge0}\binom{l}{j}[(-1)^jA_{(m+l-j)}B_{(k+j)}-(-1)^{j+l}B_{(k+l-j)}A_{(m+j)}]=\sum_{n\ge0}\binom{m}{n}(A_{(n+l)}\cdot B)_{(m+k-n)}$
- ✔ p.56 三圆盘图（$R$、$\rho$、$r$、$\delta$）→ TikZ 重画，`figure`+`caption`+`\srcpage{56}`，`label{fig:3.1}`
- ✔ $b(z)b(w)=\frac{1}{(z-w)^2}+\sum_{m\ge0}\frac1{m!}:\partial_w^mb(w)b(w):(z-w)^m$；$\sum_{n\in\Z}\frac{Y(b_nb_{-1},w)}{(z-w)^{n+1}}=\frac{Y(b_1b_{-1},w)}{(z-w)^2}+\sum_{n\le-1}Y(b_nb_{-1},w)(z-w)^{-n-1}$；$[b_m,b_k]=m\delta_{m,-k}$（p.56–57）
- ✔ (3.4.1) 及右端三行；✔ $[J^a_m,J^b_l]=[J^a,J^b]_{m+l}+m(J^a,J^b)k\delta_{m,-l}$（p.57）
- ✔ (3.4.2) 及右端四行；✔ $L_2L_{-2}v_c=(4L_0+\frac1{12}(8-2)C)v_c=\frac12cv_c$（p.57–58）
- ✔ 3.4.5 引理；✔ (3.4.3)；✔ PBW 基 $Y(L^V_{j_1}\cdots L^V_{j_m}|0\rangle,z)=\prod\frac{1}{(-j_i-2)!}:\partial_z^{-j_1-2}Y(\omega,z)\cdots\partial_z^{-j_m-2}Y(\omega,z):$（p.58–59）
- ✔ (3.4.4)、$S(z)\stackrel{\mathrm{def}}{=}Y(S,z)=\sum S_nz^{-n-2}$、$S_1\cdot J^b_{-1}v_k$ 的两项、$\frac k2\sum_a(J^a,[J_a,J^b])v_k=0$、✔ (3.4.5)（p.59）
- ✔ $\frac12cas(\fg)$、双对偶基与 $\sum_aJ^aJ_a=2h^\vee\sum_a\widetilde J^a\widetilde J_a$、$S_0\cdot J^b_{-1}v_k=(k+h^\vee)J^b_{-1}v_k$、$S_{-1}\cdot J^b_{-1}v_k=(k+h^\vee)J^b_{-2}v_k$、$S(z)J^a(w)=(k+h^\vee)(\frac{J^a(w)}{(z-w)^2}+\frac{\partial_wJ^a(w)}{z-w})+\mathrm{reg}$、$[S_n,J^a_m]=0$、✔ (3.4.6)、$c(k)=\frac{k\dim\fg}{k+h^\vee}$、$S_2\cdot S=\frac{k\dim\fg(k+h^\vee)}{2}v_k$（p.60）
- ✔ $L_2\cdot\omega_\lambda=(\frac12b_1^2+\sum_{n>1}b_{-n+2}b_n-3\lambda b_2)\omega_\lambda=\frac12b_1^2\cdot\frac12b_{-1}^2-3\lambda b_2\cdot\lambda b_{-2}=\frac12(1-12\lambda^2)$（p.61）

**公式总量**：带编号 24 条（(3.1.1)、(3.2.1)–(3.2.5)、(3.3.1)–(3.3.12)、(3.4.1)–(3.4.6)），编号与顺序与原书完全一致；无编号公式 50 组（`\[...\]` 25 对 + `align*` 24 处）。

---

## 3. 原文笔误（3 处，详见 `ch03-formula-fixes.tsv`）

| 页 | 位置 | 处理 |
| --- | --- | --- |
| p.54 | OPE 奇异部分分母 $(z-w)^{-n-1}$ | 照排 + 页下【原文如此】+ `\zhnote` |
| p.57 | (3.4.1) 右端 $\sum_{n\le-1}Y(J^a_nJ^b_{-1},w)$ 漏 $v_k$ | 照排 + 【原文如此】+ `\zhnote` |
| p.57 | 同右端 Taylor 项 $\partial_z^mJ^a(w)$ 应为 $\partial_w^m$ | 照排 + 【原文如此】+ `\zhnote` |

说明：底本文字层在 p.50 末句给出 $Y((Y(A,z-w)B,w))C$（多一右括号），经页面图裁放大核对，原书实为 $Y(Y(A,z-w)B,w)C$，属 OCR 噪声，**不登记**。

---

## 4. 新增术语（8 条，建议由负责人并入 `work/glossary.tsv`）

| 英文 | 中文 | 出处 |
| --- | --- | --- |
| state–field correspondence | 态–场对应 | p.48（§3.1 注 3.1.5） |
| Borcherds identity | Borcherds 恒等式 | p.56（§3.3.10） |
| conformal vector | 共形向量 | p.57（§3.4.3） |
| Casimir operator | Casimir 算子 | p.60（§3.4.8） |
| Killing form | Killing 型 | p.60（§3.4.8） |
| contour integral | 围道积分 | p.55（§3.3.10） |
| formal residue | 形式留数 | p.55 译注（说明本书积分约定） |
| gradation operator | 分次算子 | p.59（§3.4.8） |

其余术语（顶点代数、顶点算子、算子乘积展开、正规序、正规序乘积、傅里叶系数、共形顶点代数、Virasoro 代数、中心荷、海森堡顶点代数、仿射 Kac–Moody 代数、Segal–菅原构造、对偶 Coxeter 数、水平、光滑模、Verma 模）沿用 glossary 既有译名，未改动。

译注（`\zhnote`）共 3 条，密度约每 4.3 页 1 条，符合“每 2–3 页 ≤1 条”的上限。

---

## 5. 疑点与未决事项

1. **$L_n$ 与 $L^V_n$ 记号混用**：原书 3.4.3 用 $L_n$（并断言 $Y(L_n\omega,w)$），3.4.4 起改用 $L^V_n$，同一页内两种写法并存。已按页照排，未统一。
2. **$R(\,\cdot\,)$ 的作用范围**：p.49 式 (3.2.2) 写成 $R(Y(A,z)Y(B,w))$，而 p.55 围道推导中把 $R$ 写在两重积分号之内。已按原书照排。
3. **积分号的归一化**：原书 $\int$ 实为形式留数，不含 $2\pi i$。已在 §3.3.10 加一条译注点明（这是读者最易卡住处）。
4. **交叉引用**：对第 1、2、4、5 章的条目一律按原书编号写成「命题 1.2.5」「公式 (2.3.8)」「(4.4.3)」「§5.7.3」等中文/阿拉伯数字，未使用 `\ref`；本块内公式与断言用 `\eqref`/`\ref`，`undefined` 为 0。
5. **glossary.tsv 未改**：受“只许写四个文件”约束，新增 8 条术语只列在本报告第 4 节，请负责人决定是否合并。
6. **页数解析**：`check_chunk.py` 报「页数 ?」，因 xelatex 日志中输出路径过长被折行、正则未匹配；实际页数取自日志 `Output written ... (13 pages)`。
7. **PDF 预览陷阱**：用 poppler / Ghostscript 把 `check_ch03.pdf` 转 PNG 时，若本机缺 Adobe-GB1 CMap 包，中文会整段渲染成空白（`pdftotext` 同样丢字）。PDF 本身已嵌入 FandolSong，用 PyMuPDF 渲染正常。核版时请勿据此误判为“缺字”。
