# ch05b 块报告

- 块 id：`ch05b`
- 原书范围：pp. 88–98（PDF 第 100–110 页；p.98 即 PDF 110 为章末空白页）
- 源文件：`_底本\SY02-25\ch_blocks\ch05b.txt`（只读，662 行）
- 产物：`源码\chunks\ch05b.tex`（600 行，正文汉字 4644 字）
- 编译：`tools/check_chunk.py ch05b` → **error 0 | undefined 0 | missing char 0 | Overfull 0 | 9 页**

## 一、范围与结构

本块不写 `\chapter`（章标题在 ch05a）。开头先补译 p.88 上半（见第六节），再按原书编号译 §5.4–§5.8：

| 节 | 原书标题 | 本块内容 | 原书页 |
|---|---|---|---|
| 5.4 | Lattice vertex algebras | 5.4.1 与格相伴的海森堡李代数；5.4.2 顶点超代数 `V_L`；5.4.3 非退化情形；注 5.4.4；5.4.5 模 | p.88–90 |
| 5.5 | Rational vertex algebras | 定义 5.5.1；性质 5.5.2；`C_2` 余有限；定理 5.5.3；注 5.5.4；例 5.5.5（四条） | p.90–91 |
| 5.6 | Twisted modules | 自同构与 `σ`-扭模的引入；定义 5.6.1（三条公理）；例 5.6.2；5.6.3 与自同构相伴的李代数；`U'_σ(V)`；`V_k(\fg)` 的扭模 | p.91–94 |
| 5.7 | Constructing new vertex algebras | 5.7.1 轨形与 Monster（三条预期模式 + 月光模）；5.7.2 陪集构造（含 GKO）；5.7.3 BRST 构造 | p.94–97 |
| 5.8 | Bibliographical notes | 五段文献注记 | p.97 |

- 编号式 8 个：`(5.4.1)`–`(5.4.3)`、`(5.6.1)`–`(5.6.3)`、`(5.7.1)`–`(5.7.2)`，全部用 `\tag{原书字面编号}`，未用自动编号。
- 无编号行间式 31 个，均用 `\[ \]`（`ch` 公式、Jacobi 三重积、`\omega`、特征标、`U'(V)`、`U'_σ(V)`、`V_h=\oplus V_h(i)`、`C(L_1\otimes L_k,L_{k+1})\cong L_{c(k+2,k+3)}` 等）。
- 段内小标题用 `\para{5.4.1}{…}`；断言用 `\statement{定义/定理/注/例}{…}{}`；`enumerate` 4 处、`itemize` 1 处（定义 5.6.1 的三条公理）。
- 公式以外的英文夹注 8 处：`rational`、`holomorphic`、`orbifold theory`、`coset vertex algebra`、`coherent`、`cofiniteness condition`、`simply-laced`、`Hauptmodul`。

## 二、公式核对（对照 p-100…p-110 页面图）

逐页比对，重点：

1. `(5.4.2)` 的符号是 `c_{\lambda,\mu}=(-1)^{p(\lambda)p(\mu)+(\lambda,\mu)}c_{\mu,\lambda}`：指数里是**两项相加**、宇称是 `p(\lambda)p(\mu)`（乘积），`(\lambda,\mu)` 在指数内、不在外面；`c` 的下标顺序是 `\mu,\lambda`（右侧反序）。页面图与文字层一致。
2. `(5.4.3)` 为 `c_{\mu,\nu}c_{\mu+\nu,\lambda}=c_{\mu,\nu+\lambda}c_{\nu,\lambda}`，四项下标逐个核对：左端两项分别加 `\lambda`、`\nu`，右端第二项加 `\lambda`。
3. 2-上闭链与上边缘：`c_{\lambda,\mu}\mapsto a_\lambda a_\mu a_{\lambda+\mu}^{-1}c_{\lambda,\mu}`，指数是 `-1` 且加在 `a_{\lambda+\mu}` 上；`\phi` 与上边缘的叙述、`H^2(L,\C^\times)` 的系数群均按图。
4. 扭模的指数因子（最易错处，逐符号看过）：
   - `Y_{M^\sigma}(A,z^{1/N})=\sum_{n\in\frac1N\Z}A^{M^\sigma}_{(n)}z^{-n-1}`，指数是 `-n-1`（不是 `-n-1/N`）；
   - `\sigma(A)=e^{2\pi im/N}A\Rightarrow A^{M^\sigma}_{(n)}=0` 除非 `n\in m/N+\Z`；
   - `(5.6.1)` 的 `\tilde b(z)=\sum_{n\in\frac12+\Z}\tilde b_n z^{-n-1}`，求和指标是 `\frac12+\Z`；
   - `(5.6.2)` 的 `W_{\pi^\sigma}` 前置因子为 `\frac1{(-n_1-1)!}\cdots\frac1{(-n_k-1)!}`，`\partial_z` 的幂是 `-n_i-1`（负幂）；
   - `\Delta_z=\sum_{m,n\ge0}c_{mn}b_mb_nz^{-m-n}`，生成函数为 `-\log\frac{(1+x)^{1/2}+(1+y)^{1/2}}2`（根号与 `2` 的位置按图）。
5. `(5.6.3)` 为 `[A^{M^\sigma}_{(m)},B^{M^\sigma}_{(k)}]=\sum_{n\ge0}\binom mn (A_{(n)}\cdot B)^{M^\sigma}_{(m+k-n)}`：二项式系数是 `\binom mn`，右端指标 `m+k-n`。
6. `(5.7.1)` `[L^{\fg}_n,A_m]=-mA_{n+m}` 与 `(5.7.2)` `[L^{\fg/\fh}_n,A_m]=0\ (\forall A\in\fh)`：负号、`n+m`、`\fg/\fh` 上下标均按图。
7. `\omega=\frac12\sum_{i=1}^{\dim\fh}(h_i)_{-1}(h^i)_{-1}`：两处 `-1` 下标与 `h_i`/`h^i` 的上下位置按图；中心荷 `\dim\fh=\rank L`。
8. 逐条比对结果另见 `ch05b-formula-fixes.tsv`（3 行）：p.91 的 `\lambda v`、p.94 的 `e^{2\pi ik/n}`、p.94 的「顶点代数 `\widehat{\fg}`」三处，均**照排未改**，加 `【原文如此】` 与译注。

## 三、译注（8 条，均 ≤4 行、带来源）

1. §5.4.1 关系 `[h_n,g_m]=n(h,g)\delta_{n,-m}` 无结尾 `1`，以及「模去关系 1=1」两端 `1` 的不同所指。[译者按（无外部依据）：按中心扩张与「模去关系」的通常含义理解。]
2. `(5.4.2)` 取 `\lambda=\mu` 得 `p(\lambda)\equiv(\lambda,\lambda)\pmod2` 的验算。[来源：由 (5.4.2) 直接验算。]
3. 定理 5.5.3 是 `\Z`-分次，而定义 5.5.1、性质 5.5.2 是 `\Z_+`-分次，不可混。[来源：对照三条原文。]
4. §5.6 `\sigma\cdot A=\lambda v` 的 `v` 未定义，疑为 `A`。[来源：原书 p.91；对照 §5.6.1 第三条公理。]
5. `(5.6.2)` 的 `c_{mn}` 无封闭公式，`\exp\Delta_z` 是指数因子中 `1/2` 与半整数模的来源。[来源：原书 p.93 公式 (5.6.2) 及其后定义。]
6. §5.7 前「顶点代数 `\widehat{\fg}` 的自同构」应为 `V_k(\fg)`。[来源：原书 p.94；对照 §2.4.2。]
7. §5.7.1 第 (2) 条 `e^{2\pi ik/n}` 的指标应为 `i`。[来源：原书 p.94；对照同条 `V_h=\oplus_{i}V_h(i)`。]
8. §5.7.2 `k_i` 的归一化由 `\psi|_{\fg_i}` 与标准型之比确定，中心荷公式里的 `k_i` 是同一个量。[来源：原书 p.95；对照 §2.4.1。]

密度 8 条 / 11 页，高于「每 2–3 页 ≤1 条」；理由：本块是三处原文笔误的唯一登记处，另加两处纯记号易错点。若 Lead 认为过密，可删第 2、8 条（纯验算与归一化提示）。

## 四、术语

- `\term` 未使用：`lattice vertex algebra` 的首次出现是节标题「5.4 格顶点代数」，在标题里加英文夹注会重复；`rational` 等已在正文用 `\en{…}` 夹注。glossary 已把 `lattice vertex algebra` 的首现记为 `ch05b`，是否补 `\term` 请 Lead 统一决定。
- glossary.tsv 追加 26 行（未改动任何既有行，221 → 247 行）：rational vertex algebra、holomorphic vertex algebra、orbifold、coset vertex algebra、coset construction、twisted module、twisted vertex operator、cofinite、completely reducible、simple module、dual lattice、theta function、basic representation、minimal model、Wess–Zumino–Witten model、Leech lattice、Thompson series、Hauptmodul、genus zero subgroup、topological vertex algebra、Batalin–Vilkovisky algebra、quantum Hamiltonian reduction、monodromy、horizontal section、N=2 superconformal algebra、Jacobi triple product identity。
- 既有译名照表：2-上闭链（two-cocycle）、上边缘（coboundary）、格顶点代数、顶点超代数、月光模、Monster 群、特征标、中心荷、共形向量、手征对称代数、余不变量、W-代数、BRST 上同调、余不变量空间。

## 五、交叉引用

- 正文一律用原书字面编号（`(5.2.8)`、`§4.4.3`、`定理 2.3.7` 等），**未用 `\ref`**；与 ch05a、ch02b 的现状一致（两者 `\ref` 计数均为 0）。因编号是 `\tag` 字面值，不会漂移；单块编译 `undefined` 恰为 0。
- 本块自建 label 16 个：`sec:5.4`–`sec:5.8`、`eq:5.4.1`–`eq:5.4.3`、`eq:5.6.1`–`eq:5.6.3`、`eq:5.7.1`、`eq:5.7.2`、`def:5.5.1`、`thm:5.5.3`、`thm:5.6.1`。若 Lead 要求改用 `\ref`，可直接据此改名替换。

## 六、与规范的两处出入（须记录）

1. **块界**：`ch05a.txt` 止于 p.88 中段（「ch Λ = Σ dim Λ_{n,m} q^n u^m」），`ch05b.txt` 从同页「Recall that deg ψ_n=…」起；而 `ch05a.tex`（765 行）实测也只译到该定义句。为免成书在此断页，本块在 `\section{格顶点代数}` 之前**补译了 p.88 上半**：`ch Λ`、`ch V_Z`、Jacobi 三重积恒等式，以及 `\para{5.3.6}{其他有趣的情形}`（`V_{\sqrt2\Z}\cong L_1(\fsl_2)`、基本表示、`V_{\sqrt3\Z}` 与 `N=2` 超共形代数）。若 ch05a 日后补入同一内容，删去 `ch05b.tex` 中 `\section{格顶点代数}` 之前的全部文字即可（头注释已写明）。
2. **tsv 列格式**：`00_开工必读.md` 给 6 列，`STYLE_GUIDE.md` 给 4 列。按 00 必读取 6 列（与 intro_a 一致）。

## 七、遗留与交接

- 块界问题见第六节第 1 条，须由 Lead 决定 p.88 上半归谁；本块的补译文已编译通过，删改成本很低。
- `ch05b.tex` 顶部有 `\setcounter{chapter}{5}` 与 `\setcounter{section}{3}`：前者供单块编译对齐（检查脚本只设 `chapter`=章号−1，本块无 `\chapter`，否则节标题印成「4.4」）；在 `main.tex` 中 ch05a 的 `\chapter` 已把计数器置 5，重设无副作用。
- 未触碰 `preamble.tex`、`main.tex`、其他 chunk、任何既有 `\label`；未做 git 操作；未把底本 PDF/页面图复制入库；正文未写本机路径。
- 页面图 p-110（p.98）为空白，本块末页即 §5.8 结束，无缺文。
