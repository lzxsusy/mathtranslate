# ch02a 块交付报告

## 1. 范围与产物

- 底本范围：原书 pp.25–37（PDF 37–49），第 2 章章首 + §2.1–§2.3。
- 产物：`源码/chunks/ch02a.tex`（含 `\chapter{与李代数相伴的顶点代数}\label{ch:2}`、
  §2.1、§2.2、§2.3 全部 2.1.1–2.3.12 编号段落与四条编号断言）。
- 覆盖核查：逐段对照 `ch_blocks/ch02a.txt` 857 行，§2.1 三段、§2.2 六段、
  §2.3 十二段（含 Dong 引理与重构定理）无缺段；断言（定义/引理/注/定理/证明）
  一条未略。

## 2. 编译自检

在 `源码/` 下运行 `tools/check_chunk.py ch02a`：

```
error 0 | undefined 0 | missing char 0 | Overfull 0
```

- 实际页数 **12**（`_build/ch02a/check_ch02a.log`：`Output written on ...check_ch02a.pdf
  (12 pages)`）。脚本打印「页数 ?」是因为它的正则要求 `Output written ... (N pages)`
  在同一行，而本书路径过长使该行被 TeX 折成两行，非编译失败。
- Overfull 0；两幅图、五条脚注、十六条编号公式均已随 PDF 逐页目视检查。

## 3. 公式核对（逐条对页面图 p-037…p-049）

编号公式 16 条：

| 编号 | 原书页 | 核对要点 |
|---|---|---|
| (2.1.1) | 25 | 正合列两端为 0，中间 a → ĝ → g |
| (2.1.2) | 26 | 0 → C1 → ℋ → C((t)) → 0 |
| (2.1.3) | 26 | c(f,g) = −Res_{t=0} f dg（负号在 Res 前） |
| (2.1.4) | 27 | [b_n,b_m] = nδ_{n,−m}1，[1,b_n] = 0 |
| (2.1.5) | 27 | b_nb_{−n} − b_{−n}b_n = n（无 1） |
| (2.2.1) | 29 | ∑_{k+l=10} b_kb_l |
| (2.2.2) | 30 | ∑_{k+l=0} b_kb_l |
| (2.2.3) | 32 | 系数 1/((−j_1−1)!…(−j_k−1)!), 微分幂 −j_i−1 |
| (2.3.1) | 33 | ∑_{m>0} m z^{−m−1}w^{m−1} |
| (2.3.2) | 33 | b(z)b(w) = 1/(z−w)² + :b(z)b(w): |
| (2.3.3) | 33 | ∑_{m>0} m w^{−m−1}z^{m−1} |
| (2.3.4) | 34 | b(w)b(z) = 1/(z−w)² + :b(w)b(z): |
| (2.3.5) | 34 | R(b(z)b(w)) := :b(z)b(w): + 1/(z−w)² |
| (2.3.6) | 35 | 两行，左右各含 δ(z−w)_−A(z)B(w)+δ(z−w)_+B(w)A(z) |
| (2.3.7) | 36 | lim_{z→0} Y(A,z)|0⟩ = A |
| (2.3.8) | 37 | 两行，系数与 (2.2.3) 同型 |

无编号但需精确的显示公式：c(t^n,t^m) 三行（p.27）、U(ℋ′) 两条关系（p.27）、
π 的诱导表示与 π ≅ ℋ̃₋ = C[b₋₁,b₋₂,…]（p.28）、b(z)、∂_z b(z)、Y(b₋_k,z)、
b(z)²（p.29）、对易子展开 [b(z),b(w)] = ∂_wδ(z−w)（p.34）、(w−u)^{3r} 的二项式
展开（p.35）、2.3.8 中 :∂_z^{k−1}b(z)Y(A,z): 的双重求和（p.36）——均已逐字核对，
下标 (m−n)、幂次 −k−m−1、符号与原文一致。

## 4. 图

原书两幅无编号示意图用 TikZ 重画，均不设 `\caption`（原书无图号，加 caption 会
凭空造出「图 2.1」），图下以小字标 `\srcpage`：

- 原书 p.29：π 的前几个齐次分量（三角形，PBW 单项式按次数分层）；
- 原书 p.30：k–ℓ 平面，对角线 k+ℓ=10 与两条截断线 k=10、ℓ=10。

## 5. 译注（5 条，均为 ≤4 行，带来源）

1. p.28 福克表示：π 即 b₋₁,b₋₂,… 的多项式环，「ℋ̃₊ 作用置零」＝「湮灭算子杀死真空」。
2. p.31 引理 2.2.3(1)：V → V̄ 的【原文如此】。
3. p.31 引理 2.2.3(2)：第二个 Δ_B 的【原文如此】。
4. p.33 式 (2.3.2)：奇点部分只有 1/(z−w)²，为第 3 章 OPE 的雏形。
5. p.35 证明：为何取 N=3r（消 δ 与换序各留 r 个因子）。

## 6. 原文笔误

四条，均登记于 `ch02a-formula-fixes.tsv`；前两条在正文加【原文如此】脚注，
第三条按原文保留、只在 TSV 备查，第四条译文不可见（拼写）。

## 7. 术语

本块新增 15 条，已追加到 `工程文件/work/glossary.tsv` 末尾（只追加，未改动原有
行）：central extension、two-cocycle、coboundary、Lie algebra cohomology、
Heisenberg Lie algebra、topological Lie algebra、discrete topology、
creation operator、annihilation operator、translation operator、
graded vertex algebra、matrix element、mutually local、specialization、
reconstruction theorem。

另记：`Weyl algebra 外尔代数` 原表「首现」记为 ch12，实际本书首次出现在 §2.1.2
（ch02a）；本次未改原行，留待统稿时修正。

## 8. 与模板的偏差及理由

- **Dong 引理（2.3.4）与重构定理（2.3.11）用 `\para` 而非 `\statement`**：
  这两处原书的标题自带名称（"Dong's Lemma"、"Reconstruction Theorem
  (preliminary version)"），编号与名称同为标题；用 `\statement{引理}{2.3.4}{}`
  会得到「引理 2.3.4. 若…」，丢掉 "Dong" 这一专名。其余定义/引理/注/定理/证明
  均用 `\statement`。
- **跨章引用写纯文本编号**（定义 1.2.3、定义 1.3.1、命题 1.2.5、命题 1.2.9、
  推论 3.3.5、定理 4.4.1、公式 (1.1.5)、§16.4 等）：`\ref` 到未纳入本次编译的
  块会触发 undefined，违反交稿门槛；待全书合编时可统一替换为 `\ref`。
- 本节内部的引用一律用 `\eqref`。

## 9. 遗留

- 无未译内容；无 TODO。
- 建议统稿时：把跨章纯文本编号换成 `\ref`/`\eqref`；修正 glossary 中外尔代数的
  首现块号。
